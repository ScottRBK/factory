"""Run by the selected AgentShell interpreter using this installed file's absolute path."""
import asyncio
import contextlib
import importlib.machinery
import importlib.util
import json
import math
import os
import signal
import sys
import threading
from dataclasses import asdict, dataclass
from pathlib import Path

# Host kind -> the file beside this one with that host's checks. AgentShell supports interactive
# sessions on tmux only, so the controller knows only tmux.
HOST_FILES = {'tmux': 'tmux_host.py'}
_HOSTS: dict = {}


async def ready(session) -> None:
    async with contextlib.aclosing(session.events()) as events:
        async for event in events:
            if event.type == 'system' and event.session_id:
                return
    raise RuntimeError('Pi exited before its session-ready event.')


async def forward_replies(session, reply) -> None:
    """Send each text block the Foreman writes, as it comes, and say when a turn fails.

    Text between tool calls is sent too: a chat message that arrives during a turn is answered
    there, and more tool calls can follow the answer.
    """
    try:
        async with contextlib.aclosing(session.events()) as events:
            async for event in events:
                if event.type == 'text' and event.content:
                    reply({'kind': 'reply', 'text': event.content})
                elif event.type == 'result' and event.content == 'error':
                    reply({'kind': 'reply', 'text': '',
                           'error': getattr(event, 'error', None) or 'The turn failed.'})
    except Exception as error:
        # Replies are extra; a broken event reader must not stop the Foreman or its sends.
        reply({'kind': 'reply', 'text': '', 'error': 'Foreman replies stopped: '
               f'{str(error) or type(error).__name__}'})


async def interact(session, reader, reply, name, deadlines, *, persistent=False,
                   startup_warning=None, replies=False) -> None:
    await become_ready(session, name, deadlines)
    reply({'kind': 'ready', **({'warning': startup_warning} if startup_warning else {})})
    # Only a launch that asks gets replies: the persistent Foreman's owner rejects unknown kinds.
    forwarding = asyncio.create_task(forward_replies(session, reply)) if replies else None
    try:
        while line := await reader.readline():
            if await send_line(session, line, reply, deadlines, persistent=persistent):
                reply({'kind': 'sent'})
    finally:
        if forwarding is not None:
            await cancel_tasks([forwarding])


async def become_ready(session, name, deadlines) -> None:
    try:
        async with asyncio.timeout(deadlines['controller_ready']):
            await ready(session)
    except TimeoutError as error:
        raise RuntimeError('Pi did not become ready within '
                           f'{deadlines["controller_ready"]:g} seconds ({name}). '
                           'Watcher is stopping. Check any cleanup errors before retrying. '
                           'Restart watch, then promptly use the new tmux attach-session '
                           'command shown at startup to resolve any trust dialog.') from error


async def send_line(session, line, reply, deadlines, *, persistent) -> bool:
    """Send one request to Pi. False when a persistent Foreman was told that the send failed."""
    try:
        request = json.loads(line)
        if not isinstance(request, dict) or not isinstance(request.get('text'), str):
            raise ValueError('Invalid Foreman send request; expected text in an object.')
        async with asyncio.timeout(deadlines['controller_send']):
            await session.terminal.send_text(request['text'], submit=True)
    except Exception as error:
        if persistent:
            reply({'kind': 'send_error', 'message':
                   'Foreman send failed; delivery uncertain: '
                   f'{str(error) or type(error).__name__}'})
            return False
        if not isinstance(error, TimeoutError):
            raise
        raise RuntimeError('Pi send timed out after '
                           f'{deadlines["controller_send"]:g} seconds; '
                           'submission is uncertain. Watcher stopped.') from error
    return True


async def worker_exited(descriptor) -> None:
    loop = asyncio.get_running_loop()
    exited = loop.create_future()

    def observed():
        if not exited.done():
            exited.set_result(None)

    loop.add_reader(descriptor, observed)
    try:
        await exited
    finally:
        loop.remove_reader(descriptor)


async def resume_exit_observation(session) -> int:
    # A transient tmux error must not end ownership or lose a later actual SDK exit result.
    await asyncio.sleep(1)
    return await session.terminal.wait()


def runtime():
    try:
        from agent_shell.models.agent import AgentType as agent_type
        from agent_shell.models.resources import SessionResources as session_resources
        from agent_shell.shell import AgentShell as agent_shell
        from agent_shell.tmux import TmuxExecutionHost as tmux_execution_host
        from agent_shell.tmux import TmuxPlacement as tmux_placement
    except ImportError as error:
        raise RuntimeError('Select --agentshell-python pointing to an installed interpreter '
                           'with AgentShell 0.5 SessionResources and interactive tmux support: '
                           f'{error}') from error
    if not callable(getattr(agent_shell, 'open_interactive', None)):
        raise RuntimeError('AgentShell lacks open_interactive. Select --agentshell-python '
                           'pointing to an already installed compatible interpreter.')
    return agent_type, session_resources, agent_shell, tmux_execution_host, tmux_placement


class _UncachedLoader(importlib.machinery.SourceFileLoader):
    """Loads a host file like the controller script itself: no bytecode cache beside it."""

    def set_data(self, path, data, *, _mode=0o666):
        """Write nothing; the host file's own imports still cache as usual."""


def load_host(kind: str):
    """Load the host's checks from the file beside this one; refuse a kind it does not know."""
    if kind not in HOST_FILES:
        raise ValueError(f'Unsupported Foreman host {kind!r}; AgentShell supports interactive '
                         'sessions on tmux only.')
    if kind not in _HOSTS:
        name = f'factory_{kind}_host'
        path = str(Path(__file__).resolve().with_name(HOST_FILES[kind]))
        spec = importlib.util.spec_from_file_location(name, path,
                                                      loader=_UncachedLoader(name, path))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _HOSTS[kind] = module
    return _HOSTS[kind]


@dataclass
class SessionState:
    host: object
    session: object | None = None
    worker: int | None = None
    worker_error: str | None = None
    cleanup_known: bool = True


def validate_launch_config(config) -> None:
    deadline_names = {
        'controller_ready', 'controller_send', 'controller_close', 'parent_ready',
        'owner_watcher_start', 'owner_watcher_stop', 'owner_ready',
        'owner_controller_close', 'owner_pre_adoption_cleanup',
    }
    deadlines = config.get('deadlines') if isinstance(config, dict) else None
    if (not isinstance(config, dict)
            or any(not isinstance(config.get(key), str)
                   for key in ('cwd', 'model', 'effort', 'session_name'))
            or not isinstance(config.get('resources'), dict)
            or not isinstance(config.get('prompt'), (str, type(None)))
            or not isinstance(config.get('host'), dict)
            or not isinstance(config['host'].get('kind'), str)
            or not isinstance(deadlines, dict) or set(deadlines) != deadline_names
            or any(type(value) not in (int, float) or not math.isfinite(value) or value <= 0
                   for value in deadlines.values())):
        raise ValueError('Invalid Foreman launch configuration.')


def build_shell(config):
    agent_type, session_resources, agent_shell, execution_host, placement = runtime()
    shell = agent_shell(agent_type=agent_type.PI, execution_host=execution_host(
        placement.new_session(config['session_name'])))
    return shell, session_resources


async def open_session(state, shell, resources_type, config, reply, opened) -> None:
    try:
        async with asyncio.timeout(config['deadlines']['controller_ready']):
            resources = resources_type(**config['resources'])
            state.session = await shell.open_interactive(
                config['cwd'], model=config['model'], effort=config['effort'],
                resources=resources, prompt=config['prompt'],
            )
            if config.get('report_target'):
                await capture_worker(state, reply)
            opened.set()
    except TimeoutError as error:
        raise RuntimeError('AgentShell launch timed out after '
                           f'{config["deadlines"]["controller_ready"]:g} seconds; '
                           'check Pi and tmux installations.') from error


async def capture_worker(state, reply) -> None:
    try:
        state.worker = await state.host.pin_worker(state.session.terminal.target)
    except Exception as error:
        state.worker_error = ('Native worker lifetime unavailable; exit remains '
                              f'uncertain: {str(error) or type(error).__name__}')
        print(state.worker_error, file=sys.stderr, flush=True)
    reply({'kind': 'launched', 'target': asdict(state.session.terminal.target)})


def replace_failed_exit_task(state, exit_task, session, config, reply, failed):
    error = exit_task.exception()
    if error is None:
        if config.get('report_target'):
            reply({'kind': 'exited', 'code': exit_task.result()})
        raise RuntimeError(f'Pi exited with status {exit_task.result()}; watcher stopped.')
    state.cleanup_known = False
    if not config.get('report_target'):
        raise error
    if not failed:
        suffix = f'. {state.worker_error}' if state.worker_error else ''
        reply({'kind': 'uncertain', 'message':
               'Foreman exit observation failed; terminal state uncertain: '
               f'{error}{suffix}'})
    return asyncio.create_task(resume_exit_observation(session)), True


async def cancel_tasks(tasks) -> None:
    for task in tasks:
        task.cancel()
    for task in tasks:
        with contextlib.suppress(asyncio.CancelledError, Exception):
            await task


async def supervise_session(state, reader, config, reply) -> None:
    session = state.session
    tasks = []
    try:
        conversation = asyncio.create_task(interact(
            session, reader, reply, config['session_name'], config['deadlines'],
            persistent=config.get('report_target', False),
            startup_warning=state.worker_error, replies=config.get('replies') is True))
        tasks.append(conversation)
        exit_task = asyncio.create_task(session.terminal.wait())
        tasks.append(exit_task)
        identity_task = None
        if config.get('report_target'):
            identity_task = asyncio.create_task(state.host.retain_identity(session, reply))
            tasks.append(identity_task)
        lost_worker = None
        if state.worker is not None:
            lost_worker = asyncio.create_task(worker_exited(state.worker))
            tasks.append(lost_worker)
        pending = set(tasks)
        exit_failed = False
        while pending:
            done, pending = await asyncio.wait(pending, return_when=asyncio.FIRST_COMPLETED)
            if exit_task in done:
                tasks.remove(exit_task)
                exit_task, exit_failed = replace_failed_exit_task(
                    state, exit_task, session, config, reply, exit_failed)
                tasks.append(exit_task)
                pending.add(exit_task)
            if lost_worker in done:
                lost_worker.result()
                state.cleanup_known = False
                reply({'kind': 'uncertain', 'message':
                       'Original pane worker exited; SDK Pi exit remains unconfirmed.'})
                break  # Original worker exit permits release, never a confirmed Pi stop.
            if identity_task in done:
                state.cleanup_known = False
                identity_task.result()  # Mismatch is fatal; unavailable stays uncertain.
                if state.worker_error:
                    reply({'kind': 'uncertain', 'message': state.worker_error})
            if conversation in done:
                conversation.result()
                break
    finally:
        await cancel_tasks(tasks)


async def close_session(state, config, reply) -> None:
    if state.worker is not None:
        os.close(state.worker)
    if state.session is None:
        return
    try:
        async with asyncio.timeout(config['deadlines']['controller_close']):
            await state.session.close()
        if config.get('report_target') and state.cleanup_known:
            reply({'kind': 'stopped'})
    except Exception as error:
        raise RuntimeError('Pi cleanup failed or timed out; '
                           f'check session {config["session_name"]}: '
                           f'{str(error) or type(error).__name__}') from error


async def serve(reader, config, reply, opened) -> None:
    validate_launch_config(config)
    host = load_host(config['host']['kind'])
    shell, resources_type = build_shell(config)
    state = SessionState(host)
    try:
        await open_session(state, shell, resources_type, config, reply, opened)
        await supervise_session(state, reader, config, reply)
    finally:
        await close_session(state, config, reply)


async def control(reply) -> None:
    reader = asyncio.StreamReader()
    disconnected = asyncio.Event()

    class InputProtocol(asyncio.StreamReaderProtocol):
        def eof_received(self):
            result = super().eof_received()
            disconnected.set()
            return result

    protocol = InputProtocol(reader)
    transport, _ = await asyncio.get_running_loop().connect_read_pipe(lambda: protocol, sys.stdin)
    tasks = []
    try:
        line = await reader.readline()
        if not line:
            return
        config = json.loads(line)
        opened = asyncio.Event()
        serving = asyncio.create_task(serve(reader, config, reply, opened))
        eof = asyncio.create_task(disconnected.wait())
        tasks = [serving, eof]
        done, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        if serving in done:
            await serving
        elif isinstance(config, dict) and config.get('report_target'):
            # EOF during native open is not proof that nothing launched. Give the bounded open
            # a chance to return its owned handle so cancellation can report confirmed cleanup.
            known_start = asyncio.create_task(opened.wait())
            tasks.append(known_start)
            finished, _ = await asyncio.wait(
                (serving, known_start), timeout=config['deadlines']['controller_close'],
                return_when=asyncio.FIRST_COMPLETED)
            if serving in finished:
                await serving
    finally:
        for task in tasks:
            task.cancel()
        for task in tasks:
            with contextlib.suppress(asyncio.CancelledError):
                await task
        transport.close()


async def main(reply) -> int:
    task = asyncio.create_task(control(reply))
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, task.cancel)
    try:
        await task
    except asyncio.CancelledError:
        reply({'kind': 'closed'})
        raise
    except Exception as error:
        reply({'kind': 'error', 'message': str(error) or type(error).__name__})
        return 1
    else:
        reply({'kind': 'closed'})
    finally:
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.remove_signal_handler(sig)
    return 0


class CopiedStderr:
    """Python writes to stderr also go to the watch, which keeps them in its log.

    The copy never blocks or stops this process: when the watch is busy a piece of the copy is
    lost, and when the watch has gone the copy stops. Writes by native code and by child
    processes go to stderr only.
    """

    def __init__(self, stream, descriptor: int):
        self.stream = stream
        self.copy: int | None = descriptor
        # Two threads must not both close the copy: the second close could close another file.
        self.lock = threading.Lock()
        os.set_blocking(descriptor, False)

    def write(self, text: str) -> int:
        written = self.stream.write(text)
        with self.lock:
            if self.copy is not None:
                try:
                    os.write(self.copy, text.encode('utf-8', 'replace'))
                except BlockingIOError:
                    pass
                except OSError:
                    os.close(self.copy)
                    self.copy = None
        return written

    def flush(self) -> None:
        self.stream.flush()

    def __getattr__(self, name):
        return getattr(self.stream, name)


if __name__ == '__main__':
    # Load the host checks first, outside any error reply: they need modules (such as ctypes)
    # that some interpreters lack, and the controller stopped at start before they moved.
    for host_kind in HOST_FILES:
        load_host(host_kind)
    if sys.argv[1:] == ['--check']:
        try:
            runtime()
        except Exception as error:
            print(str(error), file=sys.stderr)
            sys.exit(1)
        print('Factory AgentShell ready')
        sys.exit(0)
    if sys.argv[1:2] == ['--copy-diagnostics']:
        sys.stderr = CopiedStderr(sys.stderr, int(sys.argv[2]))
    # Redirect the actual stdout descriptor too: library/native prints cannot corrupt JSON lines.
    with os.fdopen(os.dup(sys.stdout.fileno()), 'w', buffering=1) as output:
        os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
        sys.stdout = sys.stderr

        def reply(value):
            with contextlib.suppress(BrokenPipeError):
                output.write(json.dumps(value) + '\n')

        try:
            status = asyncio.run(main(reply))
        except asyncio.CancelledError:
            # Process boundary: signal-driven cancellation already completed owned cleanup.
            status = 0
        sys.exit(status)
