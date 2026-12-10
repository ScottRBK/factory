#!/usr/bin/env python3
"""Standalone fake `hc` CLI and Unix-socket daemon for testing HerdrClient."""

from __future__ import annotations

import asyncio
import contextlib
import fcntl
import hashlib
import inspect
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

_OSC_7501_RE = re.compile(r'\x1b\]7501;([^\x1b\x07]*)(?:\x1b\\|\x07)')
_KEY_MAP = {
    'enter': b'\n',
    'return': b'\n',
    'tab': b'\t',
    'esc': b'\x1b',
    'escape': b'\x1b',
    'space': b' ',
    'up': b'\x1b[A',
    'down': b'\x1b[B',
    'right': b'\x1b[C',
    'left': b'\x1b[D',
}


def _now_ms() -> int:
    return int(time.time() * 1000)


def _session_name(args: list[str]) -> str:
    for index, token in enumerate(args):
        if token == '--session' and index + 1 < len(args):
            return args[index + 1]
        if token.startswith('--session='):
            return token.split('=', 1)[1]
    return os.environ.get('HC_SESSION') or 'default'


def socket_path_for(session: str, runtime_dir: str | Path | None = None) -> Path:
    base = Path(runtime_dir or os.environ.get('XDG_RUNTIME_DIR') or tempfile.gettempdir())
    digest = hashlib.sha256(session.encode('utf-8')).hexdigest()[:12]
    return base / f'fhc-{digest}.sock'


def _rpc_result(req_id: Any, result: Any) -> bytes:
    return (json.dumps({'jsonrpc': '2.0', 'id': req_id, 'result': result}) + '\n').encode('utf-8')


def _rpc_error(
    req_id: Any,
    code: int,
    kind: str,
    message: str,
    *,
    hint: str | None = None,
) -> bytes:
    data: dict[str, Any] = {'kind': kind}
    if hint is not None:
        data['hint'] = hint
    payload = {'jsonrpc': '2.0', 'id': req_id, 'error': {'code': code, 'message': message,
                                                         'data': data}}
    return (json.dumps(payload) + '\n').encode('utf-8')


def _notification(method: str, params: dict[str, Any]) -> bytes:
    return (json.dumps({'jsonrpc': '2.0', 'method': method, 'params': params}) + '\n').encode(
        'utf-8'
    )


def _parse_osc_7501(payload: str) -> dict[str, Any]:
    parsed: dict[str, Any] = {}
    for item in payload.split(':'):
        if '=' not in item:
            continue
        key, value = item.split('=', 1)
        if key in ('state', 'app', 'kind', 'title', 'msg'):
            parsed[key] = value
    return parsed


@dataclass
class _TerminalRecord:
    address: str
    argv: list[str]
    cwd: str
    created_ms: int
    pid: int | None
    labels: dict[str, str]
    name: str | None
    parent: str | None
    notify: bool
    process: asyncio.subprocess.Process | None = None
    state: str = 'live'
    exit_code: int | None = None
    signal: int | None = None
    finished_ms: int | None = None
    reason: str | None = None
    kill_reason: str | None = None
    status: dict[str, Any] | None = None
    status_ms: int | None = None
    reported: bool = False
    turn: int = 0
    output_lines: list[str] = field(default_factory=list)
    partial_line: str = ''
    sent_texts: list[str] = field(default_factory=list)
    sent_keys: list[list[str]] = field(default_factory=list)
    reader_task: asyncio.Task[None] | None = None
    wait_task: asyncio.Task[None] | None = None

    def to_payload(self) -> dict[str, Any]:
        return {
            'address': self.address,
            'argv': list(self.argv),
            'cols': 200,
            'created_ms': self.created_ms,
            'cwd': self.cwd,
            'die_with_parent': False,
            'exit_code': self.exit_code,
            'finished_ms': self.finished_ms,
            'foreground': None if self.state != 'live' else {
                'pid': self.pid,
                'name': Path(self.argv[0]).name if self.argv else 'sh',
                'argv': list(self.argv),
                'cwd': self.cwd,
            },
            'identity': 'ghostty 1.3.2-dev',
            'keep': False,
            'labels': dict(self.labels),
            'name': self.name,
            'notify': self.notify,
            'parent': self.parent,
            'pid': self.pid,
            'reason': self.reason,
            'records': {},
            'reported': self.reported,
            'rm': False,
            'rows': 120,
            'screen': 'exact',
            'signal': self.signal,
            'state': self.state,
            'status': dict(self.status) if self.status is not None else None,
            'status_ms': self.status_ms,
            'template': None,
            'title': '',
            'turn': self.turn,
        }


@dataclass(eq=False)
class _Subscriber:
    writer: asyncio.StreamWriter
    terminal: str | None = None
    children_of: str | None = None
    labels: dict[str, str] = field(default_factory=dict)

    def matches(self, term: _TerminalRecord) -> bool:
        if (
            self.terminal is not None
            and term.address != self.terminal
            and term.name != self.terminal
        ):
            return False
        if self.children_of is not None and term.parent != self.children_of:
            return False
        for key, value in self.labels.items():
            if term.labels.get(key) != value:
                return False
        return True


class _FakeHcDaemon:
    def __init__(self, socket_path: Path) -> None:
        self.socket_path = socket_path
        self.core_id = uuid.uuid4().hex
        self.server_pid = os.getpid()
        self.started_monotonic = time.monotonic()
        self.next_tid = 1
        self.next_seq = 0
        self.terminals: dict[str, _TerminalRecord] = {}
        self.subscribers: set[_Subscriber] = set()
        self.writers: set[asyncio.StreamWriter] = set()
        self.requests: list[dict[str, Any]] = []
        self.send_errors: dict[str, dict[str, Any]] = {}
        self.raw_replies: list[bytes] = []
        self.stop_event = asyncio.Event()

    def _resolve(self, ref: str) -> _TerminalRecord | None:
        if ref in self.terminals:
            return self.terminals[ref]
        for term in self.terminals.values():
            if term.name == ref:
                return term
        return None

    def _emit_event(self, event_type: str, term: _TerminalRecord, data: dict[str, Any]) -> None:
        self.next_seq += 1
        frame = _notification(
            'event',
            {
                'type': event_type,
                'terminal': term.address,
                'seq': self.next_seq,
                'data': data,
            },
        )
        dead: list[_Subscriber] = []
        for sub in self.subscribers:
            if not sub.matches(term):
                continue
            try:
                sub.writer.write(frame)
            except OSError:
                dead.append(sub)
        for sub in dead:
            self.subscribers.discard(sub)

    async def _pump_output(self, term: _TerminalRecord) -> None:
        proc = term.process
        if proc is None or proc.stdout is None:
            return
        while chunk := await proc.stdout.read(4096):
            text = chunk.decode('utf-8', errors='replace')
            for match in _OSC_7501_RE.finditer(text):
                parsed = _parse_osc_7501(match.group(1))
                if 'state' in parsed:
                    term.status = parsed
                    term.status_ms = _now_ms()
                    term.reported = True
                    self._emit_event(
                        'status',
                        term,
                        {'records': {}, 'reported': True, 'status': dict(parsed),
                         'status_ms': term.status_ms},
                    )
            cleaned = _OSC_7501_RE.sub('', text)
            combined = term.partial_line + cleaned
            lines = combined.splitlines(keepends=True)
            term.partial_line = ''
            for line in lines:
                if line.endswith(('\n', '\r')):
                    term.output_lines.append(line.rstrip('\r\n'))
                else:
                    term.partial_line = line

    async def _reap_child(self, term: _TerminalRecord) -> None:
        proc = term.process
        if proc is None:
            return
        code = await proc.wait()
        if term.reader_task is not None:
            with contextlib.suppress(Exception):
                await term.reader_task
        if term.partial_line:
            term.output_lines.append(term.partial_line)
            term.partial_line = ''
        if term.state == 'finished':
            return
        term.state = 'finished'
        term.finished_ms = _now_ms()
        if code < 0:
            term.exit_code = None
            term.signal = -code
            term.reason = term.kill_reason or 'killed'
        else:
            term.exit_code = code
            term.signal = None
            term.reason = term.kill_reason or 'exited'
        term.status = None
        self._emit_event(
            'finished',
            term,
            {
                'exit_code': term.exit_code,
                'finished_ms': term.finished_ms,
                'reason': term.reason,
                'signal': term.signal,
            },
        )

    async def handle_client(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
    ) -> None:
        self.writers.add(writer)
        sub: _Subscriber | None = None
        try:
            while raw := await reader.readline():
                if sub is not None:
                    continue
                try:
                    request = json.loads(raw.decode('utf-8'))
                except (UnicodeDecodeError, ValueError):
                    writer.write(_rpc_error(None, -32700, 'parse_error', 'invalid JSON'))
                    await writer.drain()
                    continue
                req_id = request.get('id')
                method = request.get('method')
                params = request.get('params') or {}
                if not isinstance(method, str) or not isinstance(params, dict):
                    writer.write(_rpc_error(req_id, -32600, 'invalid_request', 'invalid request'))
                    await writer.drain()
                    continue
                if not method.startswith('_test.'):
                    self.requests.append({'method': method, 'params': params})
                    if self.raw_replies:
                        writer.write(self.raw_replies.pop(0))
                        await writer.drain()
                        continue
                response, new_sub, close_all = await self._dispatch(
                    req_id, method, params, writer
                )
                if new_sub is not None:
                    sub = new_sub
                    self.subscribers.add(sub)
                if response is not None:
                    writer.write(response)
                    await writer.drain()
                if close_all:
                    for other in list(self.writers):
                        other.close()
                    break
        except (OSError, asyncio.CancelledError):
            pass
        finally:
            self.writers.discard(writer)
            if sub is not None:
                self.subscribers.discard(sub)
            writer.close()

    async def _dispatch(
        self,
        req_id: Any,
        method: str,
        params: dict[str, Any],
        writer: asyncio.StreamWriter,
    ) -> tuple[bytes | None, _Subscriber | None, bool]:
        if method == 'server.status':
            live = sum(1 for t in self.terminals.values() if t.state == 'live')
            finished = len(self.terminals) - live
            return (
                _rpc_result(
                    req_id,
                    {
                        'core': {'id': self.core_id, 'name': 'fake-host'},
                        'version': '0.1.23-fake',
                        'pid': self.server_pid,
                        'uptime_ms': int((time.monotonic() - self.started_monotonic) * 1000),
                        'holder': {'pid': self.server_pid, 'instance': 'fake', 'current': True,
                                   'terminals': live},
                        'holders': [{'pid': self.server_pid, 'instance': 'fake', 'current': True,
                                     'terminals': live}],
                        'live': live,
                        'finished': finished,
                    },
                ),
                None,
                False,
            )
        if method == 'terminal.run':
            return await self._run_terminal(req_id, params), None, False
        if method == 'terminal.get':
            term = self._resolve(str(params.get('terminal', '')))
            if term is None:
                return _rpc_error(req_id, -32000, 'not_found',
                                  f'no terminal "{params.get("terminal")}"'), None, False
            return _rpc_result(req_id, term.to_payload()), None, False
        if method == 'terminal.send':
            return await self._send_terminal(req_id, params), None, False
        if method == 'terminal.keys':
            return await self._keys_terminal(req_id, params), None, False
        if method == 'terminal.read':
            return self._read_terminal(req_id, params), None, False
        if method == 'terminal.kill':
            return await self._kill_terminal(req_id, params), None, False
        if method == 'terminal.rm':
            return self._rm_terminal(req_id, params), None, False
        if method == 'events.subscribe':
            return self._subscribe(req_id, params, writer)
        return self._dispatch_test_hook(req_id, method, params)

    async def _run_terminal(self, req_id: Any, params: dict[str, Any]) -> bytes:
        argv = params.get('argv')
        if not isinstance(argv, list) or any(not isinstance(item, str) for item in argv):
            return _rpc_error(req_id, -32602, 'invalid_params', 'invalid argv')
        if not argv:
            argv = [os.environ.get('SHELL', '/bin/sh')]
        name = params.get('name')
        if name is not None:
            if any(t.state == 'live' and t.name == name for t in self.terminals.values()):
                return _rpc_error(req_id, -32000, 'name_taken', f'name "{name}" taken')
        address = f't{self.next_tid}'
        self.next_tid += 1
        cwd = params.get('cwd') or os.getcwd()
        child_env = dict(os.environ)
        if isinstance(params.get('env'), dict):
            child_env.update({str(k): str(v) for k, v in params['env'].items()})
        child_env['HC_TERMINAL_ID'] = address
        try:
            proc = await asyncio.create_subprocess_exec(
                *argv,
                cwd=cwd,
                env=child_env,
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                start_new_session=True,
            )
        except OSError as error:
            return _rpc_error(req_id, -32000, 'spawn_failed', str(error))
        parent = None if params.get('no_parent') else params.get('parent')
        notify = not bool(params.get('no_notify'))
        term = _TerminalRecord(
            address=address,
            argv=list(argv),
            cwd=str(cwd),
            created_ms=_now_ms(),
            pid=proc.pid,
            labels=dict(params.get('labels') or {}),
            name=name,
            parent=parent,
            notify=notify,
            process=proc,
        )
        self.terminals[address] = term
        term.reader_task = asyncio.create_task(self._pump_output(term))
        term.wait_task = asyncio.create_task(self._reap_child(term))
        payload = term.to_payload()
        self._emit_event('created', term, payload)
        return _rpc_result(req_id, payload)

    async def _send_terminal(self, req_id: Any, params: dict[str, Any]) -> bytes:
        ref = str(params.get('terminal', ''))
        term = self._resolve(ref)
        if term is None:
            return _rpc_error(req_id, -32000, 'not_found', f'no terminal "{ref}"')
        if term.state != 'live':
            return _rpc_error(req_id, -32000, 'finished', f'{term.address} has exited')
        armed = self.send_errors.get(term.address)
        if armed is not None:
            if armed.get('once', True):
                self.send_errors.pop(term.address, None)
            return _rpc_error(
                req_id, -32000, armed['kind'], armed['message'], hint=armed.get('hint')
            )
        if term.status and term.status.get('state') == 'blocked' and not params.get('force'):
            return _rpc_error(
                req_id, -32000, 'blocked', f'{term.address} is blocked (waiting)',
                hint=f'read first (hc read {term.address}), or --force',
            )
        expected_status = params.get('if')
        status_word = term.status.get('state') if term.status else None
        if expected_status is not None and status_word != expected_status:
            return _rpc_error(
                req_id, -32000, 'status_mismatch',
                f'{term.address} status is {status_word!r}, expected {expected_status!r}',
            )
        text = params.get('text')
        if not isinstance(text, str):
            return _rpc_error(req_id, -32602, 'invalid_params', 'text must be a string')
        term.sent_texts.append(text)
        if term.process and term.process.stdin and not term.process.stdin.is_closing():
            with contextlib.suppress(BrokenPipeError, ConnectionResetError, OSError):
                term.process.stdin.write((text + '\n').encode('utf-8'))
                await term.process.stdin.drain()
        return _rpc_result(req_id, {'started': None, 'status': status_word, 'turn': term.turn})

    async def _keys_terminal(self, req_id: Any, params: dict[str, Any]) -> bytes:
        ref = str(params.get('terminal', ''))
        term = self._resolve(ref)
        if term is None:
            return _rpc_error(req_id, -32000, 'not_found', f'no terminal "{ref}"')
        if term.state != 'live':
            return _rpc_error(req_id, -32000, 'finished', f'{term.address} has exited')
        keys = params.get('keys')
        if not isinstance(keys, list) or not keys or any(not isinstance(k, str) for k in keys):
            return _rpc_error(req_id, -32602, 'invalid_params', 'invalid keys')
        term.sent_keys.append(list(keys))
        for key in keys:
            lowered = key.lower()
            if lowered == 'ctrl+c' and term.process and term.process.returncode is None:
                with contextlib.suppress(ProcessLookupError):
                    term.process.send_signal(signal.SIGINT)
                continue
            raw = _KEY_MAP.get(lowered)
            if raw is None and len(key) == 1:
                raw = key.encode('utf-8')
            if raw and term.process and term.process.stdin and not term.process.stdin.is_closing():
                with contextlib.suppress(BrokenPipeError, ConnectionResetError, OSError):
                    term.process.stdin.write(raw)
                    await term.process.stdin.drain()
        status_word = term.status.get('state') if term.status else None
        return _rpc_result(req_id, {'status': status_word, 'turn': term.turn})

    def _read_terminal(self, req_id: Any, params: dict[str, Any]) -> bytes:
        ref = str(params.get('terminal', ''))
        term = self._resolve(ref)
        if term is None:
            return _rpc_error(req_id, -32000, 'not_found', f'no terminal "{ref}"')
        lines = params.get('lines', 0)
        if type(lines) is not int or lines < 0:
            return _rpc_error(req_id, -32602, 'invalid_params', 'invalid lines')
        collected = list(term.output_lines)
        if term.partial_line:
            collected.append(term.partial_line)
        if lines > 0:
            collected = collected[-lines:]
        else:
            collected = collected[-24:]
        return _rpc_result(
            req_id,
            {'complete': True, 'how': 'history', 'text': '\n'.join(collected)},
        )

    async def _kill_terminal(self, req_id: Any, params: dict[str, Any]) -> bytes:
        ref = str(params.get('terminal', ''))
        term = self._resolve(ref)
        if term is None:
            return _rpc_error(req_id, -32000, 'not_found', f'no terminal "{ref}"')
        if term.state == 'live' and term.process is not None and term.process.returncode is None:
            term.kill_reason = 'killed'
            with contextlib.suppress(ProcessLookupError):
                os.killpg(term.process.pid, signal.SIGTERM)
            try:
                await asyncio.wait_for(term.wait_task, timeout=2.0)
            except TimeoutError:
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(term.process.pid, signal.SIGKILL)
                if term.wait_task is not None:
                    await term.wait_task
        return _rpc_result(req_id, term.to_payload())

    def _rm_terminal(self, req_id: Any, params: dict[str, Any]) -> bytes:
        ref = str(params.get('terminal', ''))
        term = self._resolve(ref)
        if term is None:
            return _rpc_error(req_id, -32000, 'not_found', f'no terminal "{ref}"')
        if term.state == 'live':
            return _rpc_error(
                req_id, -32000, 'live', f'{term.address} is still running',
                hint=f'kill it first: hc kill {term.address}',
            )
        del self.terminals[term.address]
        self._emit_event('removed', term, {})
        return _rpc_result(req_id, {'removed': term.address})

    def _subscribe(
        self,
        req_id: Any,
        params: dict[str, Any],
        writer: asyncio.StreamWriter,
    ) -> tuple[bytes, _Subscriber | None, bool]:
        terminal = params.get('terminal')
        if terminal is not None and self._resolve(str(terminal)) is None:
            return (
                _rpc_error(req_id, -32000, 'not_found', f'no terminal "{terminal}"'),
                None,
                False,
            )
        sub = _Subscriber(
            writer=writer,
            terminal=terminal,
            children_of=params.get('children_of'),
            labels=dict(params.get('labels') or {}),
        )
        matching = [term.to_payload() for term in self.terminals.values() if sub.matches(term)]
        return (
            _rpc_result(req_id, {'channel': None, 'seq': self.next_seq, 'terminals': matching}),
            sub,
            False,
        )

    def _dispatch_test_hook(
        self,
        req_id: Any,
        method: str,
        params: dict[str, Any],
    ) -> tuple[bytes, _Subscriber | None, bool]:
        if method == '_test.restart_server':
            self.server_pid += 1000
            return _rpc_result(req_id, {'server_pid': self.server_pid}), None, True
        if method == '_test.stop_server':
            self.stop_event.set()
            return _rpc_result(req_id, {'stopped': True}), None, True
        if method == '_test.set_send_error':
            tid = str(params['terminal'])
            self.send_errors[tid] = {
                'kind': str(params['kind']),
                'message': str(params.get('message') or params['kind']),
                'hint': params.get('hint'),
                'once': bool(params.get('once', True)),
            }
            return _rpc_result(req_id, {'ok': True}), None, False
        if method == '_test.set_status':
            term = self._resolve(str(params['terminal']))
            if term is None:
                return _rpc_error(req_id, -32000, 'not_found', 'missing'), None, False
            term.status = {'state': str(params['state']), 'app': str(params.get('app', 'test'))}
            term.status_ms = _now_ms()
            term.reported = True
            self._emit_event(
                'status', term,
                {'records': {}, 'reported': True, 'status': dict(term.status),
                 'status_ms': term.status_ms},
            )
            return _rpc_result(req_id, {'ok': True}), None, False
        if method == '_test.recycle_terminal':
            term = self._resolve(str(params['terminal']))
            if term is None:
                return _rpc_error(req_id, -32000, 'not_found', 'missing'), None, False
            if 'pid' in params:
                term.pid = params['pid']
            if 'created_ms' in params:
                term.created_ms = params['created_ms']
            if 'core_id' in params:
                self.core_id = str(params['core_id'])
            return _rpc_result(req_id, {'ok': True}), None, False
        if method == '_test.emit_heartbeat':
            frame = _notification('heartbeat', {'seq': self.next_seq})
            for sub in list(self.subscribers):
                with contextlib.suppress(OSError):
                    sub.writer.write(frame)
            return _rpc_result(req_id, {'ok': True}), None, False
        if method == '_test.emit_missed':
            self.next_seq += 5
            for sub in list(self.subscribers):
                matching = [t.to_payload() for t in self.terminals.values() if sub.matches(t)]
                frame = _notification('missed', {'seq': self.next_seq, 'terminals': matching})
                with contextlib.suppress(OSError):
                    sub.writer.write(frame)
            return _rpc_result(req_id, {'ok': True}), None, False
        if method == '_test.requests':
            return _rpc_result(req_id, {'requests': list(self.requests)}), None, False
        if method == '_test.clear_requests':
            self.requests.clear()
            return _rpc_result(req_id, {'ok': True}), None, False
        if method == '_test.enqueue_raw_reply':
            kind = params.get('kind')
            if kind == 'oversized':
                size = int(params.get('size', 4 * 1024 * 1024 + 256))
                raw = b'{"jsonrpc":"2.0","id":1,"result":"' + (b'x' * size) + b'"}\n'
            else:
                raw = str(params['line']).encode('utf-8')
            self.raw_replies.append(raw)
            return _rpc_result(req_id, {'ok': True}), None, False
        return (
            _rpc_error(req_id, -32601, 'method_not_found', f'unknown method {method}'),
            None,
            False,
        )

    async def shutdown(self) -> None:
        for term in list(self.terminals.values()):
            if term.process is not None and term.process.returncode is None:
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(term.process.pid, signal.SIGKILL)
                with contextlib.suppress(Exception):
                    await term.wait_task


async def _serve(socket_path: Path) -> None:
    socket_path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with contextlib.suppress(FileNotFoundError):
        socket_path.unlink()
    daemon = _FakeHcDaemon(socket_path)
    server = await asyncio.start_unix_server(daemon.handle_client, path=str(socket_path))
    socket_path.chmod(0o600)
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(sig, daemon.stop_event.set)
    try:
        await daemon.stop_event.wait()
    finally:
        server.close()
        await server.wait_closed()
        await daemon.shutdown()
        with contextlib.suppress(FileNotFoundError):
            socket_path.unlink()


def _script_path() -> str:
    return str(Path(inspect.getsourcefile(_serve)).resolve())


def _connect_socket(socket_path: Path, *, spawn: bool = True) -> socket.socket:
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        sock.connect(str(socket_path))
        return sock
    except OSError:
        sock.close()
        if not spawn:
            raise
    socket_path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    lock_path = socket_path.with_suffix('.lock')
    with lock_path.open('a') as lock_file:
        fcntl.flock(lock_file, fcntl.LOCK_EX)
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            sock.connect(str(socket_path))
            return sock
        except OSError:
            sock.close()
        subprocess.Popen(
            [sys.executable, '-u', _script_path(), '_serve', '--socket', str(socket_path)],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            try:
                sock.connect(str(socket_path))
                return sock
            except OSError:
                sock.close()
                time.sleep(0.01)
    raise RuntimeError(f'Fake hc daemon did not start at {socket_path}')


def _bridge_stdio(socket_path: Path) -> int:
    sock = _connect_socket(socket_path, spawn=True)
    closed = threading.Event()

    def pump_in() -> None:
        try:
            while chunk := os.read(sys.stdin.fileno(), 65536):
                sock.sendall(chunk)
        except OSError:
            pass
        finally:
            with contextlib.suppress(OSError):
                sock.shutdown(socket.SHUT_WR)

    def pump_out() -> None:
        try:
            while chunk := sock.recv(65536):
                view = memoryview(chunk)
                while view:
                    written = os.write(sys.stdout.fileno(), view)
                    view = view[written:]
        except OSError:
            pass
        finally:
            closed.set()

    reader = threading.Thread(target=pump_in, daemon=True)
    writer = threading.Thread(target=pump_out, daemon=True)
    reader.start()
    writer.start()
    closed.wait()
    sock.close()
    return 0


class FakeHcControl:
    """In-process control client for tests driving `fake_hc.py` test hooks."""

    def __init__(self, session: str, runtime_dir: str | Path) -> None:
        self.socket_path = socket_path_for(session, runtime_dir)
        self._next_id = 1

    def call(self, method: str, **params: Any) -> dict[str, Any]:
        sock = _connect_socket(self.socket_path, spawn=True)
        try:
            req_id = self._next_id
            self._next_id += 1
            sock.sendall((json.dumps(
                {'jsonrpc': '2.0', 'id': req_id, 'method': method, 'params': params}
            ) + '\n').encode('utf-8'))
            with sock.makefile('rb') as stream:
                line = stream.readline()
            reply = json.loads(line.decode('utf-8'))
            if 'error' in reply:
                raise RuntimeError(reply['error'])
            return reply['result']
        finally:
            sock.close()

    def restart_server(self) -> int:
        return int(self.call('_test.restart_server')['server_pid'])

    def stop_server(self) -> None:
        try:
            sock = _connect_socket(self.socket_path, spawn=False)
        except OSError:
            return
        try:
            sock.sendall((json.dumps(
                {'jsonrpc': '2.0', 'id': 1, 'method': '_test.stop_server', 'params': {}}
            ) + '\n').encode('utf-8'))
            with sock.makefile('rb') as stream:
                stream.readline()
        except OSError:
            pass
        finally:
            sock.close()

    def set_send_error(
        self,
        terminal_id: str,
        kind: str,
        *,
        message: str | None = None,
        hint: str | None = None,
        once: bool = True,
    ) -> None:
        self.call('_test.set_send_error', terminal=terminal_id, kind=kind,
                  message=message, hint=hint, once=once)

    def set_status(self, terminal_id: str, state: str, *, app: str = 'test') -> None:
        self.call('_test.set_status', terminal=terminal_id, state=state, app=app)

    def recycle_terminal(self, terminal_id: str, **fields: Any) -> None:
        self.call('_test.recycle_terminal', terminal=terminal_id, **fields)

    def emit_heartbeat(self) -> None:
        self.call('_test.emit_heartbeat')

    def emit_missed(self) -> None:
        self.call('_test.emit_missed')

    def requests(self) -> list[dict[str, Any]]:
        return list(self.call('_test.requests')['requests'])

    def clear_requests(self) -> None:
        self.call('_test.clear_requests')

    def enqueue_raw_reply(
        self,
        *,
        line: str | None = None,
        kind: str | None = None,
        size: int | None = None,
    ) -> None:
        params: dict[str, Any] = {}
        if line is not None:
            params['line'] = line
        if kind is not None:
            params['kind'] = kind
        if size is not None:
            params['size'] = size
        self.call('_test.enqueue_raw_reply', **params)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        return 2
    if args[0] == '_serve':
        socket_arg = args[args.index('--socket') + 1]
        asyncio.run(_serve(Path(socket_arg)))
        return 0
    session = _session_name(args[1:])
    sock_path = socket_path_for(session)
    if args[0] == 'connect':
        return _bridge_stdio(sock_path)
    if args[:2] == ['server', 'stop']:
        FakeHcControl(session, sock_path.parent).stop_server()
        return 0
    if args[:2] == ['server', 'restart']:
        FakeHcControl(session, sock_path.parent).restart_server()
        return 0
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
