"""Shared supervision helpers for Herdr Foreman terminal and persistent owner."""
from __future__ import annotations

import asyncio
import contextlib
import ctypes
import json
import os
import select
import shutil
import stat
import uuid
from collections.abc import Mapping
from pathlib import Path

from forgetful_factory.agents.adapters.herdr.client import (
    HerdrClient,
    HerdrError,
    HerdrTarget,
)
from forgetful_factory.agents.adapters.herdr.launcher import (
    _runtime_directory,
    herdr_role_launcher,
)
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resource_files import check_real_path

_HERDR_DRAFT_GRACE_SECONDS = 60.0


def send_rpc_timeout(controller_send: float) -> float:
    """Include `hc` 60s human-draft grace on production deadlines; keep short test timeouts fast."""
    return (
        controller_send + _HERDR_DRAFT_GRACE_SECONDS
        if controller_send >= 10.0
        else controller_send
    )


def open_pidfd(pid: int) -> int:
    """Open a Linux pidfd for `pid` via stdlib or libc fallback."""
    if hasattr(os, 'pidfd_open'):
        return os.pidfd_open(pid, 0)
    function = ctypes.CDLL(None, use_errno=True).pidfd_open
    function.argtypes = [ctypes.c_int, ctypes.c_uint]
    function.restype = ctypes.c_int
    descriptor = function(pid, 0)
    if descriptor < 0:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error))
    return descriptor


def pidfd_exited(pidfd: int | None) -> bool:
    """Return True when a pinned pidfd is immediately readable (process exited)."""
    return pidfd is not None and bool(select.select([pidfd], [], [], 0)[0])


def close_pidfd(pidfd: int | None) -> None:
    """Close `pidfd` if open."""
    if pidfd is not None:
        with contextlib.suppress(OSError):
            os.close(pidfd)


async def pin_herdr_pidfd(
    client: HerdrClient,
    target: HerdrTarget,
) -> tuple[int | None, str | None]:
    """Pin `target.terminal_pid` and revalidate `target`, returning `(pidfd, warning)`."""
    try:
        descriptor = open_pidfd(target.terminal_pid)
    except (OSError, AttributeError) as error:
        try:
            await client.verify_target(target)
        except HerdrError as verify_error:
            raise FactoryError(
                f'Foreman terminal exited or changed during startup: {verify_error}'
            ) from verify_error
        return None, f'Native worker lifetime unavailable; exit remains uncertain: {error}'
    try:
        await client.verify_target(target)
        if pidfd_exited(descriptor):
            raise FactoryError('Foreman terminal exited before startup readiness.')
        return descriptor, None
    except HerdrError as verify_error:
        close_pidfd(descriptor)
        raise FactoryError(
            f'Foreman terminal exited or changed during startup: {verify_error}'
        ) from verify_error
    except BaseException:
        close_pidfd(descriptor)
        raise


class EventLogTailer:
    """Incremental non-blocking reader over a private `events.jsonl` descriptor."""

    def __init__(self, verified_fd: int) -> None:
        self._fd: int | None = verified_fd
        self._buffer = b''

    def poll(self) -> list[dict]:
        """Read and parse any newly completed JSONL event objects."""
        if self._fd is None:
            return []
        while True:
            chunk = os.read(self._fd, 65536)
            if not chunk:
                break
            self._buffer += chunk
        events: list[dict] = []
        while b'\n' in self._buffer:
            line, self._buffer = self._buffer.split(b'\n', 1)
            stripped = line.strip()
            if not stripped:
                continue
            try:
                parsed = json.loads(stripped.decode('utf-8'))
            except (UnicodeDecodeError, ValueError):
                continue
            if isinstance(parsed, dict):
                events.append(parsed)
        return events

    def is_drained(self) -> bool:
        """Return True when all file bytes up to current EOF have been consumed."""
        if self._fd is None or self._buffer:
            return False
        try:
            offset = os.lseek(self._fd, 0, os.SEEK_CUR)
            size = os.fstat(self._fd).st_size
            return offset >= size
        except OSError:
            return False

    def truncate(self) -> None:
        """Truncate `events.jsonl` in place via the verified open descriptor and rewind."""
        if self._fd is not None:
            with contextlib.suppress(OSError):
                os.ftruncate(self._fd, 0)
                os.lseek(self._fd, 0, os.SEEK_SET)
            self._buffer = b''

    def reset(self) -> None:
        """Seek reader back to offset 0 after underlying file truncation."""
        if self._fd is not None:
            with contextlib.suppress(OSError):
                os.lseek(self._fd, 0, os.SEEK_SET)
            self._buffer = b''

    def close(self) -> None:
        """Close the open file descriptor."""
        fd, self._fd = self._fd, None
        if fd is not None:
            with contextlib.suppress(OSError):
                os.close(fd)


def create_events_log(workspace: Path, prefix: str) -> tuple[Path, Path, EventLogTailer]:
    """Create a private `0o700` runtime events directory and `0o600` `events.jsonl`."""
    runtime_dir = _runtime_directory(workspace, create=True)
    events_dir = runtime_dir / f'{prefix}-{uuid.uuid4().hex[:12]}'
    check_real_path(events_dir)
    events_dir.mkdir(mode=0o700)
    events_path = events_dir / 'events.jsonl'
    descriptor = os.open(
        events_path, os.O_RDWR | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600,
    )
    try:
        info = os.fstat(descriptor)
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid():
            raise FactoryError(f'Events log must be a private owned regular file: {events_path}')
        os.fchmod(descriptor, 0o600)
    except BaseException:
        with contextlib.suppress(OSError):
            os.close(descriptor)
        raise
    return events_dir, events_path, EventLogTailer(descriptor)


def drain_and_truncate_log(tailer: EventLogTailer | None) -> None:
    """Drain unread events and truncate `events.jsonl` via its verified fd."""
    if tailer is None:
        return
    tailer.poll()
    tailer.truncate()


def remove_events_dir(events_dir: Path | None, tailer: EventLogTailer | None) -> None:
    """Close `tailer` and remove `events_dir` if present."""
    if tailer is not None:
        tailer.close()
    if events_dir is not None:
        shutil.rmtree(events_dir, ignore_errors=True)


def foreman_role_arg(workspace: Path, environment: Mapping[str, str] | None) -> str:
    """Select `'foreman'` or an explicit non-default Foreman agent definition path."""
    default_foreman = str((workspace / '.factory/agents/foreman/agent.json').absolute())
    configured = (environment or {}).get('FACTORY_FOREMAN_AGENT_FILE', '').strip()
    return configured if configured and configured != default_foreman else 'foreman'


def foreman_argv(
    workspace: Path,
    python: str,
    environment: Mapping[str, str] | None,
    events_path: Path,
    *,
    cwd: str | None = None,
    prompt: str | None = None,
) -> list[str]:
    """Build the `launch-role` argv for root Foreman."""
    launcher = herdr_role_launcher(workspace, python)
    role_arg = foreman_role_arg(workspace, environment)
    argv = [
        str(launcher), role_arg, '--workspace', str(workspace),
        '--root', '--events-file', str(events_path),
    ]
    if cwd:
        argv.extend(['--cwd', cwd])
    if prompt is not None:
        argv.extend(['--prompt', prompt])
    return argv


def _verify_owned_info(info: dict, target: HerdrTarget) -> None:
    pid_ok = info.get('state') == 'finished' or info.get('pid') == target.terminal_pid
    if (info.get('address') != target.terminal_id
            or info.get('created_ms') != target.created_ms
            or not pid_ok):
        raise FactoryError(
            f'Terminal {target.terminal_id} identity changed; '
            'refusing to kill foreign terminal.'
        )


async def _kill_and_remove_terminal(
    client: HerdrClient,
    terminal_id: str,
    *,
    kill_first: bool,
) -> None:
    if kill_first:
        try:
            await client.kill_terminal(terminal_id)
        except HerdrError as error:
            if error.kind not in ('not_found', 'finished'):
                raise
    try:
        await client.remove_terminal(terminal_id)
    except HerdrError as error:
        if error.kind != 'not_found':
            raise


async def cleanup_owned_target(
    client: HerdrClient,
    target: HerdrTarget,
    budget: float,
) -> None:
    """Verify `target` still identifies our terminal before killing and removing it."""
    try:
        async with asyncio.timeout(budget):
            status = await client.server_status()
            core = status.get('core')
            if not isinstance(core, dict) or core.get('id') != target.core_id:
                raise FactoryError(
                    f'Herdr core identity changed for {target.terminal_id}; '
                    'preserved unverified terminal.'
                )
            try:
                info = await client.get_terminal(target.terminal_id)
            except HerdrError as error:
                if error.kind == 'not_found':
                    return
                raise
            _verify_owned_info(info, target)
            await _kill_and_remove_terminal(
                client,
                target.terminal_id,
                kill_first=info.get('state') == 'live',
            )
    except (HerdrError, TimeoutError) as error:
        raise FactoryError(
            f'Foreman cleanup failed or timed out; check terminal {target.terminal_id}: {error}'
        ) from error


async def cleanup_terminal(client: HerdrClient, terminal_id: str, budget: float) -> None:
    """Terminate and remove an owned `hc` terminal within `budget`."""
    try:
        async with asyncio.timeout(budget):
            await _kill_and_remove_terminal(client, terminal_id, kill_first=True)
    except (HerdrError, TimeoutError) as error:
        raise FactoryError(
            f'Foreman cleanup failed or timed out; check terminal {terminal_id}: {error}'
        ) from error
