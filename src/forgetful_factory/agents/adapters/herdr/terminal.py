"""Foreground `ForemanTerminal` adapter backed natively by `hc` (zero AgentShell)."""
from __future__ import annotations

import asyncio
import contextlib
import select
import sys
import time
import uuid
from collections.abc import Callable
from pathlib import Path
from typing import NoReturn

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
    pidfd_exited,
    pin_herdr_pidfd,
    remove_events_dir,
    send_rpc_timeout,
)
from forgetful_factory.agents.model import AgentShellLifecycleDeadlines, ForemanReply
from forgetful_factory.channels.ports import Channel
from forgetful_factory.runtime.ports import SessionHost
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.watch_stop import check_watch_stop

_EXITED_STOPPED_MSG = 'Foreman terminal exited; watcher stopped.'
_COMPACT_SEND_TIMEOUT = 2.0


class HerdrForemanTerminal:
    """Manage a plain foreground `watch` Foreman terminal via `hc connect`."""

    def __init__(
        self,
        workspace: Path,
        python: str,
        environment: dict[str, str] | None = None,
        prompt: str | None = None,
        cwd: str | None = None,
        deadlines: AgentShellLifecycleDeadlines = AgentShellLifecycleDeadlines(),
        *,
        host: SessionHost,
        channel: Channel,
        replies: bool = False,
        output: Callable[[str], None] | None = None,
        **_unused_launch: object,
    ) -> None:
        self.workspace = workspace
        self.python = python
        self.environment = environment
        self.prompt = prompt
        self.cwd = cwd
        self.deadlines = deadlines
        self.host = host
        self.channel = channel
        self.replies = replies
        self.output = output
        self.session_name = f'factory-foreman-{uuid.uuid4().hex[:12]}'
        self.target: HerdrTarget | None = None
        self.pidfd: int | None = None
        self.events_dir: Path | None = None
        self.events_path: Path | None = None
        self._tailer: EventLogTailer | None = None
        self._received: list[ForemanReply] = []
        self._pending_compact = False
        self._startup_cleanup_error: FactoryError | None = None
        self._identity_uncertain = False

    def startup_hint(self) -> str:
        return (
            'Watcher owns Foreman and closes it on stop. Attach during startup: '
            + self.channel.how_to_reach(self.session_name)
        )

    def _client(self, *, request_timeout: float = 30.0) -> HerdrClient:
        spec = self.host.spec()
        return HerdrClient(
            self.workspace,
            session=spec.get('session'),
            env=self.environment,
            request_timeout=request_timeout,
        )

    def _warn(self, message: str) -> None:
        if self.output is not None:
            self.output(message)
        else:
            print(f'Warning: {message}', file=sys.stderr, flush=True)

    def _consume_event(self, record: dict) -> None:
        kind = record.get('kind')
        if kind == 'compact_needed':
            self._pending_compact = True
            return
        if not self.replies:
            return
        if kind == 'text':
            text = record.get('text')
            if isinstance(text, str) and text:
                self._received.append(ForemanReply(text, None))
        elif kind == 'turn_error':
            err = record.get('error')
            message = err if isinstance(err, str) and err else 'The turn failed.'
            self._received.append(ForemanReply('', message))

    def _maybe_send_compact(self) -> None:
        if not self._pending_compact or self.target is None or pidfd_exited(self.pidfd):
            return
        self._pending_compact = False
        timeout = min(_COMPACT_SEND_TIMEOUT, self.deadlines.controller_send)
        with contextlib.suppress(HerdrError, FactoryError, OSError):
            self._client(request_timeout=timeout).send_text_sync(
                self.target, '/compact', if_status='idle',
            )

    def _poll_until_ready(self) -> bool:
        if self._tailer is None:
            return False
        ready = False
        for record in self._tailer.poll():
            if not ready and record.get('kind') == 'ready':
                ready = True
                continue
            if ready:
                self._consume_event(record)
        return ready

    def _poll_replies(self) -> None:
        if self._tailer is None:
            return
        for record in self._tailer.poll():
            self._consume_event(record)
        self._maybe_send_compact()

    def _cleanup_after_failed_start(self) -> str | None:
        target, self.target = self.target, None
        uncertain, self._identity_uncertain = self._identity_uncertain, False
        self._pending_compact = False
        pidfd, self.pidfd = self.pidfd, None
        events_dir, self.events_dir = self.events_dir, None
        self.events_path = None
        tailer, self._tailer = self._tailer, None
        close_pidfd(pidfd)
        cleanup_error: str | None = None
        try:
            if uncertain and target is not None:
                raise FactoryError(
                    f'Foreman terminal {target.terminal_id} identity is uncertain; '
                    'preserved without killing.'
                )

            async def _close() -> None:
                async with self._client(
                    request_timeout=self.deadlines.controller_close,
                ) as client:
                    if target is not None:
                        await cleanup_owned_target(
                            client, target, self.deadlines.controller_close,
                        )
                    else:
                        await cleanup_terminal(
                            client, self.session_name, self.deadlines.controller_close,
                        )

            asyncio.run(_close())
        except FactoryError as error:
            self._startup_cleanup_error = error
            cleanup_error = str(error)
        finally:
            remove_events_dir(events_dir, tailer)
        return cleanup_error

    def _sleep_or_watch_pidfd(self, duration: float) -> bool:
        if duration <= 0:
            return pidfd_exited(self.pidfd)
        if self.pidfd is not None:
            return bool(select.select([self.pidfd], [], [], duration)[0])
        time.sleep(duration)
        return False

    def _launch_terminal(self, events_path: Path, labels: dict[str, str]) -> None:
        argv = foreman_argv(
            self.workspace,
            self.python,
            self.environment,
            events_path,
            cwd=self.cwd,
            prompt=self.prompt,
        )

        async def _launch() -> tuple[HerdrTarget, int | None, str | None]:
            async with self._client(
                request_timeout=self.deadlines.controller_ready,
            ) as client:
                target = await client.run_terminal(
                    argv,
                    self.cwd or str(self.workspace),
                    env=self.environment,
                    name=self.session_name,
                    labels=labels,
                    no_parent=True,
                    no_notify=True,
                )
                pidfd, warning = await pin_herdr_pidfd(client, target)
                return target, pidfd, warning

        self.target, self.pidfd, warning = asyncio.run(_launch())
        if warning is not None:
            self._warn(warning)

    def _raise_startup_exited(self) -> NoReturn:
        assert self.target is not None
        raise FactoryError(
            'Foreman exited before startup readiness '
            f'({self.target.terminal_id}). Attach guidance: '
            f'{self.channel.how_to_reach(self.target.terminal_id)}'
        )

    def _raise_startup_timeout(self) -> NoReturn:
        assert self.target is not None
        target_id = self.target.terminal_id
        cleanup_note = self._cleanup_after_failed_start()
        suffix = f' Cleanup warning: {cleanup_note}.' if cleanup_note else ''
        raise FactoryError(
            'Foreman did not become ready before the startup deadline '
            f'({target_id}). Watcher is stopping. '
            'Check any cleanup errors before retrying. Restart watch, then '
            f'promptly use `{self.channel.how_to_reach(target_id)}` '
            f'to resolve any startup or trust dialog.{suffix}'
        )

    def _maybe_verify_startup(self, last_verify: float) -> float:
        assert self.target is not None
        now = time.monotonic()
        if self.pidfd is None and now - last_verify >= 0.25:
            self._client(
                request_timeout=self.deadlines.controller_send,
            ).verify_target_sync(self.target)
            return now
        return last_verify

    def _await_startup_ready(self) -> None:
        deadline = time.monotonic() + self.deadlines.parent_ready
        last_verify = time.monotonic()
        while True:
            if self._poll_until_ready():
                return
            check_watch_stop()
            if pidfd_exited(self.pidfd):
                self._raise_startup_exited()
            last_verify = self._maybe_verify_startup(last_verify)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                self._raise_startup_timeout()
            if self._sleep_or_watch_pidfd(min(remaining, 0.05)):
                if self._poll_until_ready():
                    return
                self._raise_startup_exited()

    def start(self) -> None:
        check_watch_stop()
        self._startup_cleanup_error = None
        self._identity_uncertain = False
        self._pending_compact = False
        events_dir, events_path, tailer = create_events_log(self.workspace, 'watch')
        self.events_dir = events_dir
        self.events_path = events_path
        self._tailer = tailer
        spec = self.host.spec()
        labels = foreman_labels(
            self.workspace,
            space=spec.get('space'),
            tab=spec.get('tab'),
            ui_labels=spec.get('ui_labels', True),
        )
        try:
            self._launch_terminal(events_path, labels)
        except BaseException:
            self._cleanup_after_failed_start()
            raise

        try:
            self._await_startup_ready()
        except BaseException:
            if self.target is not None:
                self._cleanup_after_failed_start()
            raise

    def send(self, message: str) -> None:
        check_watch_stop()
        if self.target is None:
            raise FactoryError('Foreman terminal is not started.')
        if pidfd_exited(self.pidfd):
            raise FactoryError('Foreman terminal exited; delivery failed.')
        try:
            self._client(
                request_timeout=send_rpc_timeout(self.deadlines.controller_send),
            ).send_text_sync(self.target, message)
        except HerdrError as error:
            if error.kind == 'invalid_input':
                raise FactoryError(
                    f'Foreman input rejected before send (not delivered): {error}'
                ) from error
            if error.kind in ('blocked', 'draft_wait'):
                raise FactoryError(
                    f'Foreman terminal is {error.kind}; delivery blocked: {error}. '
                    f'Inspect with `{self.channel.how_to_reach(self.target.terminal_id)}`.'
                ) from error
            if error.kind in ('finished', 'not_found'):
                raise FactoryError(
                    f'Foreman terminal exited before send; delivery failed: {error}'
                ) from error
            raise FactoryError(
                f'Foreman send failed; submission is uncertain: {error}'
            ) from error

    def _maybe_verify_during_wait(self, last_verify: float) -> float:
        now = time.monotonic()
        if self.pidfd is None and now - last_verify >= 1.0:
            self._verify_target_or_raise()
            return now
        return last_verify

    def wait(self, interval: float) -> list[ForemanReply]:
        check_watch_stop()
        if self.target is None:
            raise FactoryError('Foreman terminal is not started.')
        deadline = time.monotonic() + interval
        last_verify = time.monotonic()
        while True:
            self._poll_replies()
            if pidfd_exited(self.pidfd):
                raise FactoryError(_EXITED_STOPPED_MSG)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            check_watch_stop()
            step = min(remaining, 0.1 if self.replies else 0.5)
            if self._sleep_or_watch_pidfd(step):
                self._poll_replies()
                raise FactoryError(_EXITED_STOPPED_MSG)
            last_verify = self._maybe_verify_during_wait(last_verify)
        self._poll_replies()
        if self._tailer is not None and self._tailer.is_drained():
            self._tailer.truncate()
        self._verify_target_or_raise()
        received, self._received = self._received, []
        return received

    def _verify_target_or_raise(self) -> None:
        assert self.target is not None
        client = self._client(request_timeout=self.deadlines.controller_send)
        try:
            client.verify_target_sync(self.target)
        except HerdrError as error:
            if self._is_confirmed_own_exit(client, self.target):
                raise FactoryError(_EXITED_STOPPED_MSG) from error
            self._identity_uncertain = True
            raise FactoryError(
                f'Foreman terminal exited or identity changed; watcher stopped: {error}'
            ) from error

    @staticmethod
    def _is_confirmed_own_exit(client: HerdrClient, target: HerdrTarget) -> bool:
        try:
            status = client.server_status_sync()
            core = status.get('core')
            if not isinstance(core, dict) or core.get('id') != target.core_id:
                return False
            info = client.get_terminal_sync(target.terminal_id)
        except HerdrError:
            return False
        return (
            info.get('address') == target.terminal_id
            and info.get('created_ms') == target.created_ms
            and info.get('pid') == target.terminal_pid
            and info.get('state') == 'finished'
        )

    def close(self) -> None:
        startup_error, self._startup_cleanup_error = self._startup_cleanup_error, None
        target, self.target = self.target, None
        uncertain, self._identity_uncertain = self._identity_uncertain, False
        self._pending_compact = False
        pidfd, self.pidfd = self.pidfd, None
        events_dir, self.events_dir = self.events_dir, None
        self.events_path = None
        tailer, self._tailer = self._tailer, None
        close_pidfd(pidfd)
        try:
            if target is not None:
                if uncertain:
                    raise FactoryError(
                        f'Foreman terminal {target.terminal_id} identity is uncertain; '
                        'preserved without killing.'
                    )

                async def _close() -> None:
                    async with self._client(
                        request_timeout=self.deadlines.controller_close,
                    ) as client:
                        await cleanup_owned_target(
                            client, target, self.deadlines.controller_close,
                        )

                asyncio.run(_close())
            elif startup_error is not None:
                raise startup_error
        finally:
            remove_events_dir(events_dir, tailer)
