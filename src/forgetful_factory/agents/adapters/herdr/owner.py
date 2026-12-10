"""Detached `PersistentForeman` owner and `hc`-backed lifecycle daemon (zero AgentShell)."""
from __future__ import annotations

import asyncio
import contextlib
import json
import math
import os
import shlex
import signal
import socket
import stat
import sys
import uuid
from dataclasses import asdict
from pathlib import Path

from forgetful_factory.agents.adapters.agentshell.foreman_runtime import runtime_directory
from forgetful_factory.agents.adapters.agentshell.owner_client import (
    _reply,
    read_state,
    report_owner_status,
    request,
)
from forgetful_factory.agents.adapters.herdr.client import (
    HerdrClient,
    HerdrError,
    HerdrTarget,
    foreman_labels,
)
from forgetful_factory.agents.adapters.herdr.supervision import (
    EventLogTailer,
    cleanup_owned_target,
    cleanup_terminal,
    close_pidfd,
    create_events_log,
    foreman_argv,
    pin_herdr_pidfd,
    remove_events_dir,
    send_rpc_timeout,
)
from forgetful_factory.agents.model import AgentShellLifecycleDeadlines
from forgetful_factory.runtime.ports import SessionHost
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resource_files import replace_generated_json

_OWNER_MODULE = 'forgetful_factory.agents.adapters.herdr.owner'
_PIDFD_CONFIRM_GRACE = 1.5
_COMPACT_SEND_TIMEOUT = 2.0


def start_herdr_owner(
    workspace: Path,
    python: str,
    environment: dict[str, str],
    launch: dict,
    deadlines: AgentShellLifecycleDeadlines = AgentShellLifecycleDeadlines(),
    *,
    host: SessionHost,
) -> dict:
    """Preflight `hc`, spawn the detached Herdr owner daemon, and complete handover."""
    HerdrClient(
        workspace, session=host.spec().get('session'), env=environment,
    )._resolve_executable()
    directory = runtime_directory(workspace, create=True)
    log_path = directory / 'owner.log'
    descriptor = os.open(
        log_path, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o600,
    )
    info = os.fstat(descriptor)
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
            or info.st_nlink != 1 or stat.S_IMODE(info.st_mode) & 0o077):
        os.close(descriptor)
        raise FactoryError('Foreman log must be private with no additional hard links.')

    parent, child = socket.socketpair()
    process = None
    adopted = False
    try:
        with os.fdopen(descriptor, 'ab', buffering=0) as log:
            process = subprocess_popen_owner(
                workspace, python, child.fileno(), log, environment,
            )
        child.close()
        parent.settimeout(max(40.0, deadlines.owner_ready + 5.0))
        payload = {**launch, 'host': host.spec(), 'deadlines': asdict(deadlines)}
        parent.sendall((json.dumps(payload) + '\n').encode('utf-8'))
        with parent.makefile('rb') as stream:
            result = _reply(stream)
            if 'error' in result:
                raise FactoryError(result['error'])
            parent.sendall(b'adopt\n')
            if stream.readline(100) != b'adopted\n':
                raise FactoryError('Foreman handover failed; check its private owner log.')
            adopted = True
        return result
    except (OSError, ValueError) as error:
        raise FactoryError(
            'Foreman startup failed; inspect .factory/runtime/foreman/owner.log.'
        ) from error
    finally:
        parent.close()
        child.close()
        if process is not None and not adopted:
            _reap_unadopted(process, deadlines.owner_pre_adoption_cleanup)


def subprocess_popen_owner(
    workspace: Path,
    python: str,
    child_fd: int,
    log,
    environment: dict[str, str],
):
    import subprocess

    return subprocess.Popen(
        [sys.executable, '-P', '-m', _OWNER_MODULE, str(workspace), python, str(child_fd)],
        pass_fds=(child_fd,),
        stdin=subprocess.DEVNULL,
        stdout=log,
        stderr=log,
        start_new_session=True,
        env=environment,
    )


def _reap_unadopted(process, timeout: float) -> None:
    import subprocess

    try:
        process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            raise FactoryError(
                'Foreman cleanup is uncertain; inspect owner.log. No replacement was started.'
            ) from None


class HerdrForemanOwner:
    """The persistent Herdr owner process, reached through its private control socket."""

    def __init__(
        self,
        workspace: Path,
        python: str,
        deadlines: AgentShellLifecycleDeadlines = AgentShellLifecycleDeadlines(),
        *,
        host: SessionHost,
    ) -> None:
        self.workspace = workspace
        self.python = python
        self.deadlines = deadlines
        self.host = host

    def saved(self) -> dict | None:
        return read_state(self.workspace)

    def status(self) -> dict:
        return request(self.workspace, 'status')

    def start(self, environment: dict[str, str], launch: dict) -> dict:
        return start_herdr_owner(
            self.workspace,
            self.python,
            environment,
            launch,
            self.deadlines,
            host=self.host,
        )

    def report(self) -> dict | None:
        return report_owner_status(self.workspace, recovery_target='terminal')


class HerdrOwnerDaemon:
    """Detached owner supervising one root Herdr Foreman and an optional managed watcher."""

    def __init__(self, workspace: Path, python: str, directory: Path) -> None:
        self.workspace = workspace
        self.python = python
        self.directory = directory
        self.state: dict = {
            'workspace': str(workspace),
            'run_id': uuid.uuid4().hex,
            'foreman': 'starting',
            'target': None,
            'watcher': 'stopped',
        }
        self.deadlines = AgentShellLifecycleDeadlines()
        self.ready = asyncio.get_running_loop().create_future()
        self.stopped = asyncio.Event()
        self.watcher = None
        self.watcher_done = None
        self.watcher_ready = None
        self.channel = None
        self.delivery = asyncio.Lock()
        self.delivery_error: str | None = None
        self.spawned = None
        self._sending = False
        self._pending_compact = False
        self._compact_task: asyncio.Task[None] | None = None

        self.client: HerdrClient | None = None
        self.send_client: HerdrClient | None = None
        self._session: str | None = None
        self.target: HerdrTarget | None = None
        self._pending_session_name: str | None = None
        self.pidfd: int | None = None
        self.startup_warning: str | None = None
        self.events_dir: Path | None = None
        self.events_path: Path | None = None
        self._tailer: EventLogTailer | None = None
        self.adopted = False
        self._finalizing = False
        self._terminal_confirmed_stopped = False
        self._terminal_uncertain = False
        self._finished_confirmed = asyncio.Event()
        self._supervision_tasks: list[asyncio.Task[None]] = []

    def save(self) -> None:
        replace_generated_json(self.directory / 'owner.json', self.state)

    async def _check_confirmed_finished(self, target: HerdrTarget) -> bool:
        if self.client is None:
            return False
        try:
            status = await self.client.server_status()
            core = status.get('core')
            if not isinstance(core, dict) or core.get('id') != target.core_id:
                return False
            info = await self.client.get_terminal(target.terminal_id)
        except HerdrError:
            return False
        return (
            info.get('address') == target.terminal_id
            and info.get('created_ms') == target.created_ms
            and info.get('pid') == target.terminal_pid
            and info.get('state') == 'finished'
        )

    async def _confirm_foreman_stopped(self) -> None:
        if self._finalizing:
            return
        self._finalizing = True
        self._terminal_confirmed_stopped = True
        self.state['foreman'] = 'stopped'
        if not self.ready.done():
            self.ready.set_exception(FactoryError('Foreman exited before startup readiness.'))
        await self.stop_watcher()
        if self.target is not None and self.client is not None:
            with contextlib.suppress(HerdrError, TimeoutError):
                async with asyncio.timeout(self.deadlines.owner_controller_close):
                    await self.client.remove_terminal(self.target.terminal_id)
        self.save()
        self.stopped.set()

    async def _latch_unknown(self, message: str) -> None:
        if self._finalizing:
            return
        self._finalizing = True
        self._terminal_uncertain = True
        print(message, file=sys.stderr, flush=True)
        self.state['foreman'] = 'unknown'
        self.state['warning'] = message
        if not self.ready.done():
            self.ready.set_exception(FactoryError(message))
        await self.stop_watcher()
        self.save()
        self.stopped.set()

    async def _recheck_after_stream_drop(
        self,
        target: HerdrTarget,
        error: HerdrError | None = None,
    ) -> bool:
        await asyncio.sleep(0.15)
        if self.stopped.is_set() or self.client is None:
            return False
        try:
            await self.client.verify_target(target)
            return True
        except HerdrError as verify_error:
            if await self._check_confirmed_finished(target):
                self._finished_confirmed.set()
                await self._confirm_foreman_stopped()
                return False
            detail = str(verify_error or error or 'unreachable hc')
            await self._latch_unknown(
                f'Foreman supervision lost or terminal identity uncertain: {detail}'
            )
            return False

    async def _consume_subscribe_stream(self, target: HerdrTarget) -> bool:
        assert self.client is not None
        async with contextlib.aclosing(
            self.client.subscribe_events(terminal_id=target.terminal_id)
        ) as stream:
            async for event in stream:
                if event.get('type') != 'finished':
                    continue
                if await self._check_confirmed_finished(target):
                    self._finished_confirmed.set()
                    await self._confirm_foreman_stopped()
                    return True
                if not await self._recheck_after_stream_drop(target):
                    return True
                return False
        return False

    async def _subscribe_loop(self, target: HerdrTarget) -> None:
        while not self.stopped.is_set() and self.client is not None:
            try:
                if await self._consume_subscribe_stream(target):
                    return
                if not await self._recheck_after_stream_drop(target):
                    return
            except HerdrError as error:
                if self.stopped.is_set():
                    return
                if not await self._recheck_after_stream_drop(target, error):
                    return

    async def _await_exit_confirmation(self, target: HerdrTarget, deadline: float) -> bool:
        loop = asyncio.get_running_loop()
        while not self.stopped.is_set():
            if self._finished_confirmed.is_set() or await self._check_confirmed_finished(target):
                self._finished_confirmed.set()
                await self._confirm_foreman_stopped()
                return True
            remaining = deadline - loop.time()
            if remaining <= 0:
                return False
            try:
                await asyncio.wait_for(self._finished_confirmed.wait(), timeout=min(0.1, remaining))
                await self._confirm_foreman_stopped()
                return True
            except TimeoutError:
                continue
        return True

    async def _watch_pidfd(self, target: HerdrTarget, descriptor: int) -> None:
        loop = asyncio.get_running_loop()
        exited = loop.create_future()

        def _on_readable() -> None:
            if not exited.done():
                exited.set_result(None)

        loop.add_reader(descriptor, _on_readable)
        try:
            await exited
        finally:
            loop.remove_reader(descriptor)
        if self.stopped.is_set():
            return
        deadline = loop.time() + _PIDFD_CONFIRM_GRACE
        if await self._await_exit_confirmation(target, deadline):
            return
        await self._latch_unknown(
            'Original Foreman process exited; hc exit confirmation unavailable or uncertain.'
        )

    async def _handle_verify_failure(self, target: HerdrTarget, error: HerdrError) -> None:
        if await self._check_confirmed_finished(target):
            self._finished_confirmed.set()
            await self._confirm_foreman_stopped()
            return
        await self._latch_unknown(f'Foreman identity or hc state uncertain: {error}')

    def _consume_owner_events(self) -> None:
        if self._tailer is None:
            return
        for record in self._tailer.poll():
            if record.get('kind') == 'compact_needed':
                self._pending_compact = True
        if self._tailer.is_drained():
            self._tailer.truncate()

    async def _run_compact_send(self) -> None:
        timeout = min(_COMPACT_SEND_TIMEOUT, self.deadlines.controller_send)
        async with self.delivery:
            if (self.state['foreman'] != 'ready' or self.delivery_error
                    or self.target is None):
                return
            with contextlib.suppress(HerdrError, TimeoutError, OSError):
                async with asyncio.timeout(timeout):
                    async with HerdrClient(
                        self.workspace,
                        session=self._session,
                        env=dict(os.environ),
                        request_timeout=timeout,
                    ) as compact_client:
                        await compact_client.send_text(
                            self.target, '/compact', if_status='idle',
                        )

    def _schedule_compact(self) -> None:
        if (not self._pending_compact or self.state['foreman'] != 'ready'
                or self.delivery_error or self.target is None or self.delivery.locked()):
            return
        if self._compact_task is not None and not self._compact_task.done():
            return
        self._pending_compact = False
        self._compact_task = asyncio.create_task(self._run_compact_send())

    async def _verify_loop(self, target: HerdrTarget) -> None:
        while not self.stopped.is_set() and self.client is not None:
            await asyncio.sleep(1.0)
            if self.stopped.is_set():
                return
            if self.ready.done():
                self._consume_owner_events()
                self._schedule_compact()
            try:
                await self.client.verify_target(target)
            except HerdrError as error:
                if not self.stopped.is_set():
                    await self._handle_verify_failure(target, error)
                return

    def _start_supervision(self, target: HerdrTarget) -> None:
        self._supervision_tasks.append(asyncio.create_task(self._subscribe_loop(target)))
        if self.pidfd is not None:
            self._supervision_tasks.append(
                asyncio.create_task(self._watch_pidfd(target, self.pidfd)),
            )
        self._supervision_tasks.append(asyncio.create_task(self._verify_loop(target)))

    async def _relay_request(self, value: dict) -> None:
        if self.state['foreman'] != 'ready':
            raise FactoryError('Foreman is not ready.')
        if value['operation'] == 'ready':
            if self.watcher_ready is not None and not self.watcher_ready.done():
                self.watcher_ready.set_result(None)
            self.state['watcher'] = 'running'
            self.save()
            return
        if self._compact_task is not None and not self._compact_task.done():
            self._compact_task.cancel()
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await self._compact_task
        async with self.delivery:
            if self.state['foreman'] != 'ready' or self.delivery_error or self.target is None:
                raise FactoryError(self.delivery_error or 'Foreman is not ready.')
            assert self.send_client is not None
            self._sending = True
            try:
                async with asyncio.timeout(send_rpc_timeout(self.deadlines.controller_send)):
                    await self.send_client.send_text(self.target, value['text'])
            except (HerdrError, TimeoutError, OSError) as error:
                if (isinstance(error, HerdrError)
                        and error.kind in ('invalid_input', 'blocked', 'draft_wait')):
                    raise FactoryError(
                        f'Foreman input rejected before send ({error.kind}): {error}'
                    ) from error
                detail = str(error) or type(error).__name__
                self.delivery_error = (
                    f'Foreman send failed; delivery uncertain: {detail}. '
                    'Inspect Foreman for the possible message, then deliberately exit Foreman '
                    f'and relaunch with foreman --workspace {shlex.quote(str(self.workspace))}. '
                    'This failed send cannot be acknowledged or retried in this session.'
                )
                print(self.delivery_error, file=sys.stderr, flush=True)
                self.state['warning'] = self.delivery_error
                self.save()
                raise FactoryError(self.delivery_error) from error
            finally:
                self._sending = False
        self._pending_compact = False
        self._compact_task: asyncio.Task[None] | None = None

    async def relay(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        from forgetful_factory.agents.adapters.agentshell.owner import _watcher_request

        try:
            while line := await reader.readline():
                await self._relay_request(_watcher_request(line))
                writer.write(b'{"kind":"ok"}\n')
                await writer.drain()
        except (OSError, ValueError, FactoryError, TimeoutError):
            with contextlib.suppress(Exception):
                writer.write(b'{"kind":"error"}\n')
                await writer.drain()
        finally:
            writer.close()

    async def reap_watcher(self, child, relay: asyncio.Task[None]) -> None:
        code = await child.wait()
        relay.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await relay
        if self.watcher_ready is not None and not self.watcher_ready.done():
            self.watcher_ready.set_exception(FactoryError(
                'Watcher startup failed; setup may be incomplete or the workspace lease busy. '
                'Inspect .factory/runtime/foreman/owner.log; retry after correction.'
            ))
        self.state['watcher'] = 'stopped' if code in (0, 130) else 'failed'
        self.save()

    async def start_watcher(self, value: dict) -> None:
        if self.state['foreman'] != 'ready':
            raise FactoryError('Foreman is not ready; no watcher started.')
        if self.delivery_error:
            raise FactoryError(self.delivery_error)
        if self._sending:
            raise FactoryError(
                'Previous delivery is still unacknowledged. Inspect Foreman '
                'and retry after it resolves; no new watcher started.'
            )
        if self.state['watcher'] in ('starting', 'running', 'stopping'):
            raise FactoryError('Watcher already starting or running; existing process preserved.')
        interval = value.get('interval')
        if (type(interval) not in (int, float) or not math.isfinite(interval) or interval <= 0
                or type(value.get('existing')) is not bool):
            raise FactoryError('Invalid watcher startup options.')
        self.state['watcher'] = 'starting'
        self.spawned = asyncio.get_running_loop().create_future()
        self.watcher_ready = asyncio.get_running_loop().create_future()
        parent, child = socket.socketpair()
        try:
            self.watcher = await asyncio.create_subprocess_exec(
                sys.executable, '-P', '-m', 'forgetful_factory', 'watch',
                '--workspace', str(self.workspace), '--owner-fd', str(child.fileno()),
                '--existing' if value['existing'] else '--new-only', '--interval', str(interval),
                pass_fds=(child.fileno(),), stdin=asyncio.subprocess.DEVNULL,
                start_new_session=True,
            )
            reader, writer = await asyncio.open_connection(sock=parent)
            self.channel = writer
            relay = asyncio.create_task(self.relay(reader, writer))
            self.watcher_done = asyncio.create_task(self.reap_watcher(self.watcher, relay))
        except BaseException:
            parent.close()
            self.state['watcher'] = 'failed'
            raise
        finally:
            child.close()
            self.spawned.set_result(None)
        try:
            async with asyncio.timeout(self.deadlines.owner_watcher_start):
                await asyncio.shield(self.watcher_ready)
        except TimeoutError as error:
            await self.stop_watcher()
            raise FactoryError(
                'Watcher startup timed out and was stopped; external checks '
                'may be uncertain. Complete native sign-in in an attended terminal, '
                'then retry watch --start. Use init --finalize for incomplete first setup.'
            ) from error

    async def stop_watcher(self) -> None:
        if self.spawned and not self.spawned.done():
            async with asyncio.timeout(self.deadlines.owner_watcher_stop):
                await asyncio.shield(self.spawned)
        if self.watcher is None or (self.watcher_done and self.watcher_done.done()):
            if self.state['watcher'] != 'failed':
                self.state['watcher'] = 'stopped'
            return
        self.state['watcher'] = 'stopping'
        if self.watcher.returncode is None:
            self.watcher.terminate()
        try:
            async with asyncio.timeout(self.deadlines.owner_watcher_stop):
                await asyncio.shield(self.watcher_done)
        except TimeoutError:
            if self.watcher.returncode is None:
                self.watcher.kill()
            async with asyncio.timeout(self.deadlines.owner_watcher_stop):
                await asyncio.shield(self.watcher_done)
            self.state['warning'] = (
                'Watcher forced to stop; delivery/external work uncertain. '
                'External helpers may need inspection; no PID scanning.'
            )
        self.state['watcher'] = 'stopped'
        if self._sending:
            self.state['warning'] = (
                'Watcher stopped; its last delivery is still in progress. '
                'Foreman was preserved; do not assume receipt.'
            )

    async def control(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
    ) -> None:
        try:
            async with asyncio.timeout(5):
                value = json.loads(await reader.readline())
            if (not isinstance(value, dict)
                    or value.get('operation') not in ('start', 'stop', 'status')):
                raise FactoryError('Invalid Foreman control request; expected a command object.')
            if (value.get('run_id') != self.state['run_id']
                    or value.get('workspace') != str(self.workspace)):
                raise FactoryError('Foreman identity mismatch; no action performed.')
            if value.get('operation') == 'start':
                await self.start_watcher(value)
            elif value.get('operation') == 'stop':
                await self.stop_watcher()
            elif value.get('operation') != 'status':
                raise FactoryError('Unsupported Foreman operation.')
            response = {**self.state, 'owner_pid': os.getpid()}
        except (FactoryError, ValueError, TimeoutError, OSError) as error:
            response = {'run_id': self.state['run_id'], 'error': str(error)}
        try:
            writer.write((json.dumps(response) + '\n').encode('utf-8'))
            await writer.drain()
        finally:
            writer.close()
            await writer.wait_closed()

    def _prepare_launch_resources(
        self,
        launch: dict,
    ) -> tuple[dict[str, str], str, str, list[str]]:
        host_spec = launch.get('host') or {}
        if not isinstance(host_spec, dict):
            raise FactoryError('Invalid Herdr host specification.')
        session = host_spec.get('session')
        self._session = session if isinstance(session, str) else None
        self.client = HerdrClient(
            self.workspace, session=session, env=dict(os.environ),
            request_timeout=self.deadlines.owner_ready,
        )
        self.send_client = HerdrClient(
            self.workspace, session=session, env=dict(os.environ),
            request_timeout=send_rpc_timeout(self.deadlines.controller_send),
        )
        self.events_dir, self.events_path, self._tailer = create_events_log(
            self.workspace, 'owner',
        )
        labels = foreman_labels(
            self.workspace,
            space=host_spec.get('space'),
            tab=host_spec.get('tab'),
            ui_labels=host_spec.get('ui_labels', True),
        )
        launch_cwd = launch.get('cwd') or str(self.workspace)
        session_name = launch.get('session_name') or f'factory-foreman-{uuid.uuid4().hex[:12]}'
        self._pending_session_name = session_name
        argv = foreman_argv(
            self.workspace,
            self.python,
            os.environ,
            self.events_path,
            cwd=launch.get('cwd'),
            prompt=launch.get('prompt'),
        )
        return labels, launch_cwd, session_name, argv

    async def _spawn_foreman_target(
        self,
        argv: list[str],
        launch_cwd: str,
        session_name: str,
        labels: dict[str, str],
        disconnected: asyncio.Task[bytes],
    ) -> HerdrTarget:
        assert self.client is not None
        run_task = asyncio.create_task(self.client.run_terminal(
            argv,
            launch_cwd,
            env=dict(os.environ),
            name=session_name,
            labels=labels,
            no_parent=True,
            no_notify=True,
        ))
        try:
            done, _ = await asyncio.wait(
                (run_task, disconnected), return_when=asyncio.FIRST_COMPLETED,
            )
            if disconnected in done and not run_task.done():
                run_task.cancel()
                with contextlib.suppress(asyncio.CancelledError, Exception):
                    await run_task
                raise FactoryError('Init disconnected before Foreman handover.')
            return await run_task
        except BaseException:
            if not run_task.done():
                run_task.cancel()
                with contextlib.suppress(asyncio.CancelledError, Exception):
                    await run_task
            elif not run_task.cancelled() and run_task.exception() is None:
                self.target = run_task.result()
                self._pending_session_name = None
                self.state['target'] = self.target.to_dict()
                self.save()
            raise

    def _poll_owner_ready_event(self) -> bool:
        if self._tailer is None:
            return False
        became_ready = False
        for record in self._tailer.poll():
            kind = record.get('kind')
            if kind == 'ready' and not became_ready and not self.ready.done():
                self.state['foreman'] = 'unknown' if self.startup_warning else 'ready'
                if self.startup_warning:
                    self.state['warning'] = self.startup_warning
                self.save()
                self.ready.set_result(None)
                became_ready = True
            elif kind == 'compact_needed':
                self._pending_compact = True
        return became_ready

    async def _wait_for_owner_ready(self, disconnected: asyncio.Task[bytes]) -> None:
        while not self.ready.done():
            if self._poll_owner_ready_event():
                break
            if disconnected.done():
                raise FactoryError('Init disconnected before Foreman handover.')
            if self.stopped.is_set():
                raise FactoryError('Foreman exited before startup readiness.')
            await asyncio.sleep(0.03)
        await self.ready

    async def _launch_foreman(
        self,
        launch: dict,
        disconnected: asyncio.Task[bytes],
    ) -> None:
        labels, launch_cwd, session_name, argv = self._prepare_launch_resources(launch)
        assert self.client is not None
        async with asyncio.timeout(self.deadlines.owner_ready):
            target = await self._spawn_foreman_target(
                argv, launch_cwd, session_name, labels, disconnected,
            )
            self.target = target
            self._pending_session_name = None
            self.state['target'] = target.to_dict()
            self.save()
            self.pidfd, self.startup_warning = await pin_herdr_pidfd(self.client, target)
            if self.startup_warning is not None:
                print(self.startup_warning, file=sys.stderr, flush=True)
            self._start_supervision(target)
            await self._wait_for_owner_ready(disconnected)
            self._consume_owner_events()

    async def _complete_handover(
        self,
        writer: asyncio.StreamWriter,
        disconnected: asyncio.Task[bytes],
    ) -> None:
        writer.write((json.dumps(self.state) + '\n').encode('utf-8'))
        await writer.drain()
        async with asyncio.timeout(5):
            if await disconnected != b'adopt\n':
                raise FactoryError('Init did not accept Foreman handover.')
        self.adopted = True
        writer.write(b'adopted\n')
        await writer.drain()
        writer.close()

    @staticmethod
    def _remove_control_socket(server, endpoint: Path, socket_identity) -> None:
        if not server:
            return
        with contextlib.suppress(FileNotFoundError):
            info = endpoint.lstat()
            if stat.S_ISSOCK(info.st_mode) and (info.st_dev, info.st_ino) == socket_identity:
                endpoint.unlink()

    async def _terminate_owned_foreman(self) -> None:
        if (self.target is not None and self.client is not None
                and not self._terminal_confirmed_stopped
                and not self._terminal_uncertain):
            try:
                await cleanup_owned_target(
                    self.client,
                    self.target,
                    self.deadlines.owner_controller_close,
                )
                self.state['foreman'] = 'stopped'
            except FactoryError as error:
                self.state['foreman'] = 'unknown'
                self.state['warning'] = str(error)
            return
        if (self.target is None and self._pending_session_name is not None
                and self.client is not None):
            pending_name, self._pending_session_name = self._pending_session_name, None
            try:
                await cleanup_terminal(
                    self.client,
                    pending_name,
                    self.deadlines.owner_controller_close,
                )
                self.state['foreman'] = 'stopped'
            except FactoryError as error:
                self.state['foreman'] = 'unknown'
                self.state['warning'] = (
                    f'Unadopted Foreman {pending_name} cleanup uncertain: {error}'
                )
            return
        if self.state['foreman'] == 'starting':
            self.state['foreman'] = 'stopped'

    async def _close_clients(self) -> None:
        close_pidfd(self.pidfd)
        self.pidfd = None
        if self.client is not None:
            with contextlib.suppress(Exception):
                await self.client.close()
        if self.send_client is not None:
            with contextlib.suppress(Exception):
                await self.send_client.close()

    async def _cleanup(
        self,
        server,
        endpoint: Path,
        socket_identity,
        disconnected: asyncio.Task[bytes] | None,
    ) -> None:
        if server:
            server.close()
            await server.wait_closed()
        if self.state['foreman'] == 'ready':
            self.state['foreman'] = 'stopping'
        await self.stop_watcher()
        if disconnected:
            disconnected.cancel()
        if self._compact_task is not None:
            self._compact_task.cancel()
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await self._compact_task
        for task in self._supervision_tasks:
            task.cancel()
        if self._compact_task is not None:
            self._compact_task.cancel()
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await self._compact_task
        for task in self._supervision_tasks:
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await task
        await self._terminate_owned_foreman()
        await self._close_clients()
        self.save()
        self._remove_control_socket(server, endpoint, socket_identity)
        remove_events_dir(self.events_dir, self._tailer)

    async def run(self, handover: socket.socket, endpoint: Path) -> None:
        reader, writer = await asyncio.open_connection(sock=handover)
        server = disconnected = None
        socket_identity = None
        try:
            self.save()
            server = await asyncio.start_unix_server(self.control, path=str(endpoint))
            endpoint.chmod(0o600)
            info = endpoint.lstat()
            socket_identity = (info.st_dev, info.st_ino)
            async with asyncio.timeout(5):
                launch = json.loads(await reader.readline())
            if not isinstance(launch, dict):
                raise FactoryError('Invalid Foreman launch configuration.')
            self.deadlines = AgentShellLifecycleDeadlines(**launch.get('deadlines', {}))
            disconnected = asyncio.create_task(reader.readline())
            await self._launch_foreman(launch, disconnected)
            await self._complete_handover(writer, disconnected)
            await self.stopped.wait()
        except (Exception, asyncio.CancelledError) as error:
            with contextlib.suppress(Exception):
                writer.write((json.dumps(
                    {'error': str(error) or 'Foreman startup cancelled'}
                ) + '\n').encode('utf-8'))
                await writer.drain()
            if isinstance(error, asyncio.CancelledError):
                raise
        finally:
            await self._cleanup(server, endpoint, socket_identity, disconnected)
            writer.close()


async def main(workspace: Path, python: str, directory: Path, endpoint: Path,
               handover: socket.socket) -> None:
    owner = HerdrOwnerDaemon(workspace, python, directory)
    task = asyncio.create_task(owner.run(handover, endpoint))
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(sig, task.cancel)
    with contextlib.suppress(asyncio.CancelledError):
        await task


def _report_startup_error(handover: socket.socket, error: BaseException) -> None:
    with handover, contextlib.suppress(OSError):
        message = str(error) or 'Foreman startup cancelled'
        handover.sendall((json.dumps({'error': message}) + '\n').encode('utf-8'))


def entrypoint() -> None:
    from forgetful_factory.agents.adapters.agentshell.owner import _prepare_owner_startup

    workspace = Path(sys.argv[1])
    handover = socket.socket(fileno=int(sys.argv[3]))
    try:
        directory, endpoint, descriptor = _prepare_owner_startup(workspace)
    except Exception as error:
        _report_startup_error(handover, error)
        return
    try:
        asyncio.run(main(workspace, sys.argv[2], directory, endpoint, handover))
    finally:
        os.close(descriptor)


__all__ = [
    'HerdrForemanOwner',
    'HerdrOwnerDaemon',
    'entrypoint',
    'start_herdr_owner',
]

if __name__ == '__main__':
    entrypoint()
