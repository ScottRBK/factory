"""Direct async JSON-RPC 2.0 client over `hc connect` and target identity helpers."""

from __future__ import annotations

import asyncio
import collections
import contextlib
import json
import os
import re
import shutil
from collections.abc import AsyncIterator, Callable, Coroutine, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Self

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.executables import executable_path

_TARGET_KEYS = frozenset({
    'session',
    'core_id',
    'server_pid',
    'terminal_id',
    'created_ms',
    'terminal_pid',
})
_STREAM_LIMIT = 4 * 1024 * 1024


class HerdrError(FactoryError):
    """Failure in `hc` transport, JSON-RPC replies, input validation, or terminal identity."""

    def __init__(
        self,
        message: str,
        *,
        code: int | None = None,
        kind: str | None = None,
        hint: str | None = None,
        data: Any = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.kind = kind
        self.hint = hint
        self.data = data


def _require_nonempty_str(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip() or '\x00' in value:
        raise HerdrError(f'HerdrTarget.{field} must be a non-empty string.')
    return value


def _require_positive_int(value: object, field: str) -> int:
    if type(value) is not int or value <= 0:
        raise HerdrError(f'HerdrTarget.{field} must be a positive integer.')
    return value


@dataclass(frozen=True, slots=True)
class HerdrTarget:
    """Captured identity of a live `hc` terminal, surviving `server_pid` restarts."""

    session: str
    core_id: str
    server_pid: int
    terminal_id: str
    created_ms: int
    terminal_pid: int

    def __post_init__(self) -> None:
        _require_nonempty_str(self.session, 'session')
        _require_nonempty_str(self.core_id, 'core_id')
        _require_positive_int(self.server_pid, 'server_pid')
        _require_nonempty_str(self.terminal_id, 'terminal_id')
        _require_positive_int(self.created_ms, 'created_ms')
        _require_positive_int(self.terminal_pid, 'terminal_pid')

    def to_dict(self) -> dict[str, str | int]:
        """Serialize target identity as a plain JSON-safe dictionary."""
        return {
            'session': self.session,
            'core_id': self.core_id,
            'server_pid': self.server_pid,
            'terminal_id': self.terminal_id,
            'created_ms': self.created_ms,
            'terminal_pid': self.terminal_pid,
        }


def validate_herdr_target(value: object) -> HerdrTarget:
    """Strictly validate an untrusted target dictionary into a `HerdrTarget`."""
    if not isinstance(value, dict) or set(value) != _TARGET_KEYS:
        raise HerdrError('HerdrTarget payload must be a dict with exact target identity keys.')
    return HerdrTarget(
        session=value['session'],
        core_id=value['core_id'],
        server_pid=value['server_pid'],
        terminal_id=value['terminal_id'],
        created_ms=value['created_ms'],
        terminal_pid=value['terminal_pid'],
    )


def _sanitize_workspace_name(workspace: Path) -> str:
    cleaned = re.sub(r'[^A-Za-z0-9._-]+', '-', workspace.name).strip('-')
    return cleaned or 'factory'


def foreman_labels(
    workspace: Path,
    *,
    space: str | None = None,
    tab: str | None = None,
    ui_labels: bool = True,
) -> dict[str, str]:
    """Build labels for the root Foreman `hc` terminal."""
    if space is not None and not isinstance(space, str):
        raise HerdrError('Herdr space label must be a string.')
    if tab is not None and not isinstance(tab, str):
        raise HerdrError('Herdr tab label must be a string.')
    labels: dict[str, str] = {
        'factory.workspace': str(workspace),
        'factory.role': 'foreman',
    }
    if ui_labels:
        labels['herdr.space'] = (
            space if (space is not None and space.strip())
            else _sanitize_workspace_name(workspace)
        )
        labels['herdr.tab'] = tab if (tab is not None and tab.strip()) else 'foreman'
    return labels


def _validate_send_text(text: str) -> str:
    if not isinstance(text, str):
        raise HerdrError('Terminal input text must be a string.', kind='invalid_input')
    for char in text:
        code = ord(char)
        if (code < 32 and char not in ('\n', '\t')) or code == 0x7F or 0x80 <= code <= 0x9F:
            raise HerdrError(
                'Terminal input must not contain terminal control characters.',
                kind='invalid_input',
            )
    try:
        text.encode('utf-8')
    except UnicodeError as error:
        raise HerdrError(
            'Terminal input must contain valid Unicode text.', kind='invalid_input',
        ) from error
    return text


def _rpc_error_from_payload(error: object) -> HerdrError:
    if not isinstance(error, dict):
        return HerdrError('Invalid JSON-RPC error payload from hc.')
    code = error.get('code') if type(error.get('code')) is int else None
    raw_message = error.get('message')
    message = raw_message if isinstance(raw_message, str) and raw_message else 'hc RPC error'
    data = error.get('data')
    kind = None
    hint = None
    if isinstance(data, dict):
        if isinstance(data.get('kind'), str):
            kind = data['kind']
        if isinstance(data.get('hint'), str):
            hint = data['hint']
    if hint and hint not in message:
        message = f'{message} ({hint})'
    return HerdrError(message, code=code, kind=kind, hint=hint, data=data)


def _synthetic_finished_events(
    terminals: object,
    seq: int,
    finished_seen: set[str],
) -> list[dict[str, Any]]:
    if not isinstance(terminals, list):
        return []
    events: list[dict[str, Any]] = []
    for term in terminals:
        if not isinstance(term, dict) or term.get('state') != 'finished':
            continue
        address = term.get('address')
        if not isinstance(address, str) or address in finished_seen:
            continue
        finished_seen.add(address)
        events.append({
            'type': 'finished',
            'terminal': address,
            'seq': seq,
            'data': {
                'exit_code': term.get('exit_code'),
                'finished_ms': term.get('finished_ms'),
                'reason': term.get('reason'),
                'signal': term.get('signal'),
            },
        })
    return events


@dataclass
class _ConnectProcess:
    process: asyncio.subprocess.Process
    loop: asyncio.AbstractEventLoop
    stderr_lines: collections.deque[str]
    stderr_task: asyncio.Task[None]

    def is_usable(self, current_loop: asyncio.AbstractEventLoop) -> bool:
        stdout = self.process.stdout
        return (
            self.loop is current_loop
            and self.process.returncode is None
            and stdout is not None
            and not stdout.at_eof()
        )


class HerdrClient:
    """Async JSON-RPC 2.0 client over `hc connect --json`, with sync wrappers."""

    def __init__(
        self,
        workspace: Path | str | None = None,
        *,
        session: str | None = None,
        hc_executable: str | Path | None = None,
        env: Mapping[str, str] | None = None,
        request_timeout: float = 30.0,
    ) -> None:
        self.workspace = Path(workspace) if workspace is not None else None
        if session is not None:
            _require_nonempty_str(session, 'session')
        self.session = session
        self.hc_executable = str(hc_executable) if hc_executable is not None else None
        self.env = dict(env) if env is not None else None
        self.request_timeout = request_timeout
        self._conn: _ConnectProcess | None = None
        self._rpc_lock: asyncio.Lock | None = None
        self._rpc_lock_loop: asyncio.AbstractEventLoop | None = None
        self._next_id = 1

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    def _lock(self) -> asyncio.Lock:
        loop = asyncio.get_running_loop()
        if self._rpc_lock is None or self._rpc_lock_loop is not loop:
            self._rpc_lock = asyncio.Lock()
            self._rpc_lock_loop = loop
        return self._rpc_lock

    def _resolved_session(self) -> str:
        if self.session is not None:
            return self.session
        env_map = self.env if self.env is not None else os.environ
        env_session = env_map.get('HC_SESSION', '')
        return env_session if env_session.strip() else 'default'

    def _resolve_executable(self) -> str:
        if self.hc_executable is not None:
            return self.hc_executable
        if self.workspace is not None:
            if self.env is not None and 'PATH' in self.env:
                runtime = self.workspace / '.factory/runtime'
                search_path = os.pathsep.join((
                    str(runtime / 'pi/node_modules/.bin'),
                    str(runtime / 'forgetful/bin'),
                    self.env['PATH'],
                ))
            else:
                search_path = executable_path(self.workspace)
        else:
            search_path = (
                self.env.get('PATH', '') if self.env is not None
                else os.environ.get('PATH', '')
            )
        found = shutil.which('hc', path=search_path)
        if found is None:
            raise HerdrError('hc is missing; install herdr-core and add hc to PATH.')
        return found

    def _connect_command(self) -> list[str]:
        command = [self._resolve_executable(), 'connect', '--json']
        if self.session is not None:
            command.extend(['--session', self.session])
        return command

    @staticmethod
    async def _drain_stderr(
        stream: asyncio.StreamReader | None,
        lines: collections.deque[str],
    ) -> None:
        if stream is None:
            return
        with contextlib.suppress(Exception):
            while raw := await stream.readline():
                lines.append(raw.decode('utf-8', errors='replace').rstrip('\r\n'))

    async def _open_connection(self) -> _ConnectProcess:
        command = self._connect_command()
        try:
            process = await asyncio.create_subprocess_exec(
                *command,
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                env=self.env,
                limit=_STREAM_LIMIT,
            )
        except OSError as error:
            raise HerdrError(f'Failed to start `{command[0]} connect`: {error}') from error
        lines: collections.deque[str] = collections.deque(maxlen=32)
        stderr_task = asyncio.create_task(self._drain_stderr(process.stderr, lines))
        return _ConnectProcess(
            process=process,
            loop=asyncio.get_running_loop(),
            stderr_lines=lines,
            stderr_task=stderr_task,
        )

    @staticmethod
    async def _close_connection(conn: _ConnectProcess | None) -> None:
        if conn is None:
            return
        process = conn.process
        if process.stdin is not None and not process.stdin.is_closing():
            with contextlib.suppress(OSError):
                process.stdin.close()
        if process.returncode is None:
            try:
                await asyncio.wait_for(process.wait(), timeout=2.0)
            except TimeoutError:
                with contextlib.suppress(ProcessLookupError):
                    process.terminate()
                try:
                    await asyncio.wait_for(process.wait(), timeout=2.0)
                except TimeoutError:
                    with contextlib.suppress(ProcessLookupError):
                        process.kill()
                    with contextlib.suppress(Exception):
                        await process.wait()
        conn.stderr_task.cancel()
        with contextlib.suppress(asyncio.CancelledError, Exception):
            await conn.stderr_task

    async def close(self) -> None:
        """Close the persistent `hc connect` subprocess, if open."""
        conn, self._conn = self._conn, None
        await self._close_connection(conn)

    async def _drop_connection(self) -> None:
        conn, self._conn = self._conn, None
        await self._close_connection(conn)

    async def _ensure_connection(self) -> _ConnectProcess:
        loop = asyncio.get_running_loop()
        if self._conn is not None and self._conn.is_usable(loop):
            return self._conn
        await self._drop_connection()
        self._conn = await self._open_connection()
        return self._conn

    @staticmethod
    async def _eof_error(conn: _ConnectProcess, context: str) -> HerdrError:
        with contextlib.suppress(TimeoutError, asyncio.CancelledError, Exception):
            await asyncio.wait_for(conn.stderr_task, timeout=0.2)
        detail = '; '.join(conn.stderr_lines).strip()
        suffix = f': {detail}' if detail else ''
        return HerdrError(f'{context}{suffix}')

    @staticmethod
    def _decode_json_line(raw: bytes, context: str) -> dict[str, Any]:
        try:
            payload = json.loads(raw.decode('utf-8'))
        except (UnicodeDecodeError, ValueError) as error:
            raise HerdrError(f'Invalid JSON-RPC payload from {context}: {error}') from error
        if not isinstance(payload, dict):
            raise HerdrError(f'Expected JSON-RPC object from {context}.')
        return payload

    @staticmethod
    def _match_rpc_reply(
        message: dict[str, Any],
        req_id: int,
        method: str,
    ) -> tuple[bool, Any]:
        if 'error' in message and message.get('id') in (req_id, None):
            raise _RpcReplyError(_rpc_error_from_payload(message['error']))
        if message.get('id') != req_id:
            return False, None
        if 'result' not in message:
            raise HerdrError(f'Missing JSON-RPC result for {method}.')
        return True, message['result']

    async def _send_and_await(
        self,
        conn: _ConnectProcess,
        method: str,
        params: dict[str, Any] | None,
        budget: float,
    ) -> Any:
        req_id = self._next_id
        self._next_id += 1
        request: dict[str, Any] = {'jsonrpc': '2.0', 'id': req_id, 'method': method}
        if params is not None:
            request['params'] = params
        stdin = conn.process.stdin
        stdout = conn.process.stdout
        if stdin is None or stdout is None:
            raise HerdrError('hc connect pipes are unavailable.')
        try:
            async with asyncio.timeout(budget):
                stdin.write((json.dumps(request) + '\n').encode('utf-8'))
                await stdin.drain()
                while True:
                    raw = await stdout.readline()
                    if not raw:
                        err = await self._eof_error(conn, 'hc connect closed stream')
                        raise _UnexpectedEof(err)
                    message = self._decode_json_line(raw, method)
                    matched, result = self._match_rpc_reply(message, req_id, method)
                    if matched:
                        return result
        except (BrokenPipeError, ConnectionResetError) as error:
            err = await self._eof_error(conn, f'hc connect pipe broke ({error})')
            raise _UnexpectedEof(err)
        except TimeoutError as error:
            raise HerdrError(f'hc RPC `{method}` timed out after {budget:g}s.') from error
        except ValueError as error:
            raise HerdrError(f'hc RPC `{method}` failed reading response: {error}') from error

    async def _rpc_once(
        self,
        method: str,
        params: dict[str, Any] | None,
        budget: float,
    ) -> Any:
        conn = await self._ensure_connection()
        try:
            return await self._send_and_await(conn, method, params, budget)
        except _RpcReplyError as rpc_err:
            if conn.process.returncode is not None:
                await self._drop_connection()
            raise rpc_err.error from None
        except HerdrError:
            await self._drop_connection()
            raise

    async def _rpc(
        self,
        method: str,
        params: dict[str, Any] | None = None,
        *,
        idempotent: bool = False,
        budget: float | None = None,
    ) -> Any:
        effective_timeout = self.request_timeout if budget is None else budget
        async with self._lock():
            for attempt in range(2):
                try:
                    return await self._rpc_once(method, params, effective_timeout)
                except _UnexpectedEof as eof:
                    await self._drop_connection()
                    if not (idempotent and attempt == 0):
                        raise eof.error from None

    async def server_status(self) -> dict[str, Any]:
        """Return `server.status` core identity, PID, holders, and terminal counts."""
        result = await self._rpc('server.status', idempotent=True)
        if not isinstance(result, dict):
            raise HerdrError('Invalid server.status response from hc.')
        return result

    async def get_terminal(self, terminal_id: str) -> dict[str, Any]:
        """Return `terminal.get` facts for a terminal address or name."""
        _require_nonempty_str(terminal_id, 'terminal_id')
        result = await self._rpc('terminal.get', {'terminal': terminal_id}, idempotent=True)
        if not isinstance(result, dict):
            raise HerdrError('Invalid terminal.get response from hc.')
        return result

    @staticmethod
    def _extract_core_id(status: dict[str, Any]) -> str | None:
        core = status.get('core')
        if not isinstance(core, dict):
            return None
        core_id = core.get('id')
        return core_id if isinstance(core_id, str) else None

    async def inspect_terminal(self, terminal_id: str) -> dict[str, Any]:
        """Return `terminal.get` facts combined with active `session` and `core_id`."""
        _require_nonempty_str(terminal_id, 'terminal_id')
        status = await self.server_status()
        info = await self.get_terminal(terminal_id)
        return {
            'session': self._resolved_session(),
            'core_id': self._extract_core_id(status),
            'terminal': info,
        }

    def _validate_captured_target(
        self,
        terminal_id: str,
        status: dict[str, Any],
        info: dict[str, Any],
    ) -> HerdrTarget:
        if info.get('state') != 'live':
            raise HerdrError(
                f'Terminal {terminal_id} is not live (state={info.get("state")!r}).'
            )
        return validate_herdr_target({
            'session': self._resolved_session(),
            'core_id': self._extract_core_id(status),
            'server_pid': status.get('pid'),
            'terminal_id': info.get('address'),
            'created_ms': info.get('created_ms'),
            'terminal_pid': info.get('pid'),
        })

    async def capture_target(self, terminal_id: str) -> HerdrTarget:
        """Capture and validate a `HerdrTarget` for an existing live `hc` terminal."""
        _require_nonempty_str(terminal_id, 'terminal_id')
        status = await self.server_status()
        info = await self.get_terminal(terminal_id)
        return self._validate_captured_target(terminal_id, status, info)

    @staticmethod
    def _build_run_params(
        argv: Sequence[str],
        cwd: str | Path,
        *,
        env: dict[str, str] | None,
        name: str | None,
        labels: dict[str, str] | None,
        parent: str | None,
        no_parent: bool,
        no_notify: bool,
    ) -> dict[str, Any]:
        argv_list = list(argv)
        if any(not isinstance(item, str) for item in argv_list):
            raise HerdrError('terminal.run argv entries must be strings.')
        params: dict[str, Any] = {
            'argv': argv_list,
            'cwd': str(cwd),
            'no_parent': bool(no_parent),
            'no_notify': bool(no_notify),
            'wait': False,
        }
        if env is not None:
            params['env'] = {str(k): str(v) for k, v in env.items()}
        if name is not None:
            params['name'] = _require_nonempty_str(name, 'name')
        if labels is not None:
            params['labels'] = {str(k): str(v) for k, v in labels.items()}
        if parent is not None:
            params['parent'] = _require_nonempty_str(parent, 'parent')
        return params

    async def _cleanup_failed_run(self, address: str) -> None:
        with contextlib.suppress(Exception):
            await self.kill_terminal(address)
        with contextlib.suppress(Exception):
            await self.remove_terminal(address)

    async def run_terminal(
        self,
        argv: Sequence[str],
        cwd: str | Path,
        *,
        env: dict[str, str] | None = None,
        name: str | None = None,
        labels: dict[str, str] | None = None,
        parent: str | None = None,
        no_parent: bool = False,
        no_notify: bool = False,
    ) -> HerdrTarget:
        """Start a program via `terminal.run` (`wait=False`) and capture its `HerdrTarget`."""
        params = self._build_run_params(
            argv, cwd, env=env, name=name, labels=labels,
            parent=parent, no_parent=no_parent, no_notify=no_notify,
        )
        pre_core = self._extract_core_id(await self.server_status())
        result = await self._rpc('terminal.run', params)
        if not isinstance(result, dict) or not isinstance(result.get('address'), str):
            raise HerdrError('Invalid terminal.run response from hc.')
        address = result['address']
        info: dict[str, Any] | None = None
        core_ok = False
        try:
            status = await self.server_status()
            core_id = self._extract_core_id(status)
            if pre_core is not None and core_id != pre_core:
                raise HerdrError(
                    f'Herdr core identity changed during terminal.run: '
                    f'expected {pre_core!r}, got {core_id!r}.'
                )
            core_ok = True
            info = await self.get_terminal(address)
            if info.get('address') != address:
                raise HerdrError(
                    f'Terminal address mismatch: expected {address!r}, '
                    f'got {info.get("address")!r}.'
                )
            if (result.get('created_ms') is not None
                    and info.get('created_ms') != result.get('created_ms')):
                raise HerdrError(
                    f'Terminal {address!r} creation timestamp changed after launch.'
                )
            return self._validate_captured_target(address, status, info)
        except BaseException:
            if core_ok and isinstance(info, dict) and info.get('address') == address:
                await self._cleanup_failed_run(address)
            raise

    async def verify_target(self, target: HerdrTarget) -> dict[str, Any]:
        """Verify `core_id`, `terminal_id`, `created_ms`, `terminal_pid`, and `state == 'live'`."""
        if not isinstance(target, HerdrTarget):
            raise HerdrError('Target must be a HerdrTarget instance.')
        expected_session = self._resolved_session()
        if target.session != expected_session:
            raise HerdrError(
                f'Target session {target.session!r} does not match client session '
                f'{expected_session!r}.'
            )
        status = await self.server_status()
        core_id = self._extract_core_id(status)
        if core_id != target.core_id:
            raise HerdrError(
                f'Herdr core identity mismatch: expected {target.core_id!r}, got {core_id!r}.'
            )
        info = await self.get_terminal(target.terminal_id)
        if info.get('address') != target.terminal_id:
            raise HerdrError(
                f'Terminal address mismatch: expected {target.terminal_id!r}, '
                f'got {info.get("address")!r}.'
            )
        if info.get('created_ms') != target.created_ms:
            raise HerdrError(
                f'Terminal {target.terminal_id} creation timestamp mismatch '
                f'({info.get("created_ms")!r} != {target.created_ms!r}).'
            )
        if info.get('pid') != target.terminal_pid:
            raise HerdrError(
                f'Terminal {target.terminal_id} PID mismatch '
                f'({info.get("pid")!r} != {target.terminal_pid!r}).'
            )
        if info.get('state') != 'live':
            raise HerdrError(
                f'Terminal {target.terminal_id} is not live (state={info.get("state")!r}).'
            )
        return info

    async def send_text(
        self,
        target: HerdrTarget,
        text: str,
        *,
        force: bool = False,
        if_status: str | None = None,
        wait: bool = False,
        wait_timeout: float | None = None,
        caller: str | None = None,
    ) -> dict[str, Any]:
        """Reject unsafe control characters, verify `target` identity, then call `terminal.send`."""
        _validate_send_text(text)
        await self.verify_target(target)
        params: dict[str, Any] = {'terminal': target.terminal_id, 'text': text}
        if force:
            params['force'] = True
        if if_status is not None:
            params['if'] = if_status
        if wait:
            params['wait'] = True
        if wait_timeout is not None:
            params['timeout'] = wait_timeout
        if caller is not None:
            params['caller'] = caller
        rpc_timeout = (
            max(self.request_timeout, wait_timeout + 10.0) if wait_timeout is not None
            else self.request_timeout
        )
        result = await self._rpc('terminal.send', params, budget=rpc_timeout)
        if not isinstance(result, dict):
            raise HerdrError('Invalid terminal.send response from hc.')
        return result

    async def send_keys(
        self,
        target: HerdrTarget,
        keys: Sequence[str],
        *,
        caller: str | None = None,
    ) -> dict[str, Any]:
        """Verify `target` identity and send named keys via `terminal.keys`."""
        key_list = list(keys)
        if not key_list or any(not isinstance(key, str) or not key for key in key_list):
            raise HerdrError('keys must be a non-empty sequence of key names.')
        await self.verify_target(target)
        params: dict[str, Any] = {'terminal': target.terminal_id, 'keys': key_list}
        if caller is not None:
            params['caller'] = caller
        result = await self._rpc('terminal.keys', params)
        if not isinstance(result, dict):
            raise HerdrError('Invalid terminal.keys response from hc.')
        return result

    async def read_terminal(
        self,
        target: HerdrTarget,
        *,
        lines: int = 200,
        caller: str | None = None,
    ) -> str:
        """Verify `target` identity and read its screen and history via `terminal.read`."""
        if type(lines) is not int or lines < 0:
            raise HerdrError('lines must be a non-negative integer.')
        await self.verify_target(target)
        params: dict[str, Any] = {'terminal': target.terminal_id, 'lines': lines}
        if caller is not None:
            params['caller'] = caller
        result = await self._rpc('terminal.read', params, idempotent=True)
        if not isinstance(result, dict) or not isinstance(result.get('text'), str):
            raise HerdrError('Invalid terminal.read response from hc.')
        return result['text']

    async def kill_terminal(self, terminal_id: str, *, caller: str | None = None) -> None:
        """Terminate a terminal program via `terminal.kill`."""
        _require_nonempty_str(terminal_id, 'terminal_id')
        params: dict[str, Any] = {'terminal': terminal_id}
        if caller is not None:
            params['caller'] = caller
        await self._rpc('terminal.kill', params)

    async def remove_terminal(self, terminal_id: str, *, caller: str | None = None) -> None:
        """Remove a finished terminal entry via `terminal.rm`."""
        _require_nonempty_str(terminal_id, 'terminal_id')
        params: dict[str, Any] = {'terminal': terminal_id}
        if caller is not None:
            params['caller'] = caller
        await self._rpc('terminal.rm', params)

    @staticmethod
    def _process_notification(
        message: dict[str, Any],
        last_seq: int,
        finished_seen: set[str],
    ) -> tuple[int, list[dict[str, Any]]]:
        method = message.get('method')
        if method == 'heartbeat':
            return last_seq, []
        if method == 'missed':
            missed_params = message.get('params')
            if not isinstance(missed_params, dict):
                return last_seq, []
            if type(missed_params.get('seq')) is int:
                last_seq = max(last_seq, missed_params['seq'])
            events = _synthetic_finished_events(
                missed_params.get('terminals'), last_seq, finished_seen
            )
            return last_seq, events
        if method != 'event':
            return last_seq, []
        event_params = message.get('params')
        if not isinstance(event_params, dict):
            return last_seq, []
        event_seq = event_params.get('seq')
        if type(event_seq) is int:
            if event_seq <= last_seq:
                return last_seq, []
            last_seq = event_seq
        if (
            event_params.get('type') == 'finished'
            and isinstance(event_params.get('terminal'), str)
        ):
            finished_seen.add(event_params['terminal'])
        return last_seq, [event_params]

    @staticmethod
    def _subscribe_params(
        terminal_id: str | None,
        children_of: str | None,
        labels: dict[str, str] | None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {}
        if terminal_id is not None:
            params['terminal'] = _require_nonempty_str(terminal_id, 'terminal_id')
        if children_of is not None:
            params['children_of'] = _require_nonempty_str(children_of, 'children_of')
        if labels is not None:
            params['labels'] = {str(k): str(v) for k, v in labels.items()}
        return params

    async def _open_subscription(
        self,
        conn: _ConnectProcess,
        params: dict[str, Any],
    ) -> tuple[int, set[str], list[dict[str, Any]]]:
        try:
            result = await self._send_and_await(
                conn, 'events.subscribe', params, self.request_timeout,
            )
        except (_UnexpectedEof, _RpcReplyError) as wrapped:
            raise wrapped.error from None
        if not isinstance(result, dict):
            raise HerdrError('Invalid events.subscribe response from hc.')
        last_seq = result.get('seq') if type(result.get('seq')) is int else 0
        finished_seen: set[str] = set()
        initial = _synthetic_finished_events(
            result.get('terminals'), last_seq, finished_seen,
        )
        return last_seq, finished_seen, initial

    async def subscribe_events(
        self,
        *,
        terminal_id: str | None = None,
        children_of: str | None = None,
        labels: dict[str, str] | None = None,
    ) -> AsyncIterator[dict[str, Any]]:
        """Stream event notifications from `events.subscribe` on a dedicated `hc connect`."""
        params = self._subscribe_params(terminal_id, children_of, labels)
        conn = await self._open_connection()
        try:
            last_seq, finished_seen, initial = await self._open_subscription(conn, params)
            for synthetic in initial:
                yield synthetic
            stdout = conn.process.stdout
            if stdout is None:
                raise HerdrError('hc connect stdout is unavailable.')
            while True:
                try:
                    raw = await stdout.readline()
                except ValueError as error:
                    raise HerdrError(f'hc event stream frame error: {error}') from error
                if not raw:
                    raise await self._eof_error(conn, 'hc event stream closed unexpectedly')
                message = self._decode_json_line(raw, 'events.subscribe')
                last_seq, events = self._process_notification(message, last_seq, finished_seen)
                for event in events:
                    yield event
        finally:
            await self._close_connection(conn)

    def _run_sync[T](self, factory: Callable[[], Coroutine[Any, Any, T]]) -> T:
        async def runner() -> T:
            async with self:
                return await factory()

        return asyncio.run(runner())

    def server_status_sync(self) -> dict[str, Any]:
        """Synchronous convenience wrapper for `server_status`."""
        return self._run_sync(self.server_status)

    def get_terminal_sync(self, terminal_id: str) -> dict[str, Any]:
        """Synchronous convenience wrapper for `get_terminal`."""
        return self._run_sync(lambda: self.get_terminal(terminal_id))

    def inspect_terminal_sync(self, terminal_id: str) -> dict[str, Any]:
        """Synchronous convenience wrapper for `inspect_terminal`."""
        return self._run_sync(lambda: self.inspect_terminal(terminal_id))

    def capture_target_sync(self, terminal_id: str) -> HerdrTarget:
        """Synchronous convenience wrapper for `capture_target`."""
        return self._run_sync(lambda: self.capture_target(terminal_id))

    def run_terminal_sync(
        self,
        argv: Sequence[str],
        cwd: str | Path,
        *,
        env: dict[str, str] | None = None,
        name: str | None = None,
        labels: dict[str, str] | None = None,
        parent: str | None = None,
        no_parent: bool = False,
        no_notify: bool = False,
    ) -> HerdrTarget:
        """Synchronous convenience wrapper for `run_terminal`."""
        return self._run_sync(
            lambda: self.run_terminal(
                argv, cwd, env=env, name=name, labels=labels,
                parent=parent, no_parent=no_parent, no_notify=no_notify,
            )
        )

    def verify_target_sync(self, target: HerdrTarget) -> dict[str, Any]:
        """Synchronous convenience wrapper for `verify_target`."""
        return self._run_sync(lambda: self.verify_target(target))

    def send_text_sync(
        self,
        target: HerdrTarget,
        text: str,
        *,
        force: bool = False,
        if_status: str | None = None,
        wait: bool = False,
        timeout: float | None = None,
        caller: str | None = None,
    ) -> dict[str, Any]:
        """Synchronous convenience wrapper for `send_text`."""
        return self._run_sync(
            lambda: self.send_text(
                target, text, force=force, if_status=if_status,
                wait=wait, wait_timeout=timeout, caller=caller,
            )
        )

    def send_keys_sync(
        self,
        target: HerdrTarget,
        keys: Sequence[str],
        *,
        caller: str | None = None,
    ) -> dict[str, Any]:
        """Synchronous convenience wrapper for `send_keys`."""
        return self._run_sync(lambda: self.send_keys(target, keys, caller=caller))

    def read_terminal_sync(
        self,
        target: HerdrTarget,
        *,
        lines: int = 200,
        caller: str | None = None,
    ) -> str:
        """Synchronous convenience wrapper for `read_terminal`."""
        return self._run_sync(lambda: self.read_terminal(target, lines=lines, caller=caller))

    def kill_terminal_sync(self, terminal_id: str, *, caller: str | None = None) -> None:
        """Synchronous convenience wrapper for `kill_terminal`."""
        self._run_sync(lambda: self.kill_terminal(terminal_id, caller=caller))

    def remove_terminal_sync(self, terminal_id: str, *, caller: str | None = None) -> None:
        """Synchronous convenience wrapper for `remove_terminal`."""
        self._run_sync(lambda: self.remove_terminal(terminal_id, caller=caller))


class _UnexpectedEof(Exception):
    def __init__(self, error: HerdrError) -> None:
        super().__init__(str(error))
        self.error = error


class _RpcReplyError(Exception):
    def __init__(self, error: HerdrError) -> None:
        super().__init__(str(error))
        self.error = error
