"""Antigravity (`agy`) transcript token tracking, idle `/compact` signaling, and PTY state."""
from __future__ import annotations

import contextlib
import json
import os
import re
import stat
import time
import uuid
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

ENV_AUTO_COMPACT_TOKENS = 'FACTORY_AUTO_COMPACT_TOKENS'
ENV_COMPACT_SIGNAL = 'FACTORY_HERDR_COMPACT_SIGNAL'
ENV_COMPACT_STATE = 'FACTORY_HERDR_COMPACT_STATE'
ENV_COMPACT_META = 'FACTORY_HERDR_COMPACT_META'
ENV_COMPACT_DEADLINE = 'FACTORY_HERDR_COMPACT_DEADLINE'

_QUIET_SECONDS = 0.25
_SETTLE_SECONDS = 0.15
_DEFAULT_COMPACT_DEADLINE = 120.0
_TRANSCRIPT_SCAN_CHUNK = 65536
_TRANSCRIPT_SCAN_MAX_BYTES = 4 * 1024 * 1024
_ANSI_OUTPUT_RE = re.compile(r'\x1b(?:\[[0-9;?]*[ -/]*[@-~]|\][^\x07\x1b]*(?:\x07|\x1b\\))')
_DONE_MARKERS = (
    'Conversation compacted',
    'Nothing to compact yet.',
    'Compaction cancelled.',
)
_CSI_FINAL_MIN = 0x40
_CSI_FINAL_MAX = 0x7E
_OSC_MAX_BUF = 512
_CSI_MAX_BUF = 64


@dataclass
class AgyPtyCompactionState:
    """Mutable PTY state for tracking `/compact` submission and OSC 7501 idle recovery."""

    osc_target: str | None
    compact_signal: Path | None = None
    compact_meta: Path | None = None
    compact_deadline_seconds: float = _DEFAULT_COMPACT_DEADLINE
    compacting: bool = False
    compact_started_at: float = 0.0
    compact_tail: str = ''
    input_line: str = ''
    input_overflow: bool = False
    esc_buf: str = ''
    last_stdin_at: float = 0.0
    last_submit_wall: float = 0.0
    signal_seen_at: float | None = None
    compact_transcript: Path | None = None
    transcript_offset: int = 0
    transcript_remainder: bytes = b''
    last_checkpoint_poll: float = 0.0


def _read_private_json_nofollow(path: Path | None) -> dict | None:
    if path is None:
        return None
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0)
    try:
        fd = os.open(path, flags)
    except OSError:
        return None
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid():
            os.close(fd)
            return None
        with os.fdopen(fd, 'r', encoding='utf-8') as stream:
            loaded = json.load(stream)
            return loaded if isinstance(loaded, dict) else None
    except (OSError, UnicodeError, ValueError):
        return None


def write_private_json_atomic(path: Path, payload: dict) -> bool:
    """Atomically write a private `0600` JSON file using `O_CREAT | O_EXCL | O_NOFOLLOW`."""
    tmp = path.with_name(f'.{path.name}.{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp')
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, 'O_NOFOLLOW', 0)
    try:
        fd = os.open(tmp, flags, 0o600)
        try:
            os.fchmod(fd, 0o600)
            os.write(fd, json.dumps(payload).encode('utf-8'))
        finally:
            os.close(fd)
        os.replace(tmp, path)
        return True
    except OSError:
        with contextlib.suppress(OSError):
            tmp.unlink()
        return False


def _parse_transcript_usage(raw: str, fallback_index: int) -> tuple[str, tuple[int, int] | None]:
    stripped = raw.strip()
    if not stripped:
        return 'skip', None
    try:
        entry = json.loads(stripped)
    except ValueError:
        return 'skip', None
    if not isinstance(entry, dict):
        return 'skip', None
    entry_type = entry.get('type')
    if entry_type == 'CHECKPOINT':
        return 'checkpoint', None
    if entry_type != 'PLANNER_RESPONSE':
        return 'skip', None
    in_tok = entry.get('input_tokens')
    cache_tok = entry.get('cache_read_tokens')
    if type(in_tok) is not int and type(cache_tok) is not int:
        return 'skip', None
    active = (in_tok if type(in_tok) is int else 0) + (
        cache_tok if type(cache_tok) is int else 0
    )
    raw_step = entry.get('step_index')
    step_index = raw_step if type(raw_step) is int else fallback_index
    return 'usage', (active, step_index)


def _iter_lines_reversed_bounded(path: Path) -> list[str]:
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0)
    try:
        fd = os.open(path, flags)
    except OSError:
        return []
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            return []
        remaining = min(info.st_size, _TRANSCRIPT_SCAN_MAX_BYTES)
        pos = info.st_size
        chunks: list[bytes] = []
        while remaining > 0 and pos > 0:
            step = min(_TRANSCRIPT_SCAN_CHUNK, remaining, pos)
            pos -= step
            remaining -= step
            os.lseek(fd, pos, os.SEEK_SET)
            chunks.append(os.read(fd, step))
    except OSError:
        return []
    finally:
        os.close(fd)
    data = b''.join(reversed(chunks))
    if pos > 0:
        newline = data.find(b'\n')
        data = data[newline + 1:] if newline >= 0 else b''
    return data.decode('utf-8', errors='replace').splitlines()


def read_active_context_tokens(transcript_path: object) -> tuple[int, int] | None:
    """Return `(active_tokens, step_index)` from the latest `PLANNER_RESPONSE` if uncompacted."""
    if not isinstance(transcript_path, str) or not transcript_path:
        return None
    lines = _iter_lines_reversed_bounded(Path(transcript_path))
    for offset, raw in enumerate(reversed(lines)):
        kind, result = _parse_transcript_usage(raw, len(lines) - 1 - offset)
        if kind == 'checkpoint':
            return None
        if kind == 'usage':
            return result
    return None


def _parse_positive_int_env(name: str) -> int | None:
    raw = os.environ.get(name, '').strip()
    if not raw:
        return None
    try:
        value = int(raw)
    except ValueError:
        return None
    return value if value > 0 else None


def parse_compact_deadline_env() -> float:
    raw = os.environ.get(ENV_COMPACT_DEADLINE, '').strip()
    if not raw:
        return _DEFAULT_COMPACT_DEADLINE
    try:
        value = float(raw)
    except ValueError:
        return _DEFAULT_COMPACT_DEADLINE
    return value if value > 0 else _DEFAULT_COMPACT_DEADLINE


def record_stop_transcript(transcript_path: object) -> None:
    """Persist the active transcript path on every `Stop` hook for manual `/compact` recovery."""
    if not isinstance(transcript_path, str) or not transcript_path:
        return
    raw_meta = os.environ.get(ENV_COMPACT_META) or ''
    if raw_meta:
        write_private_json_atomic(Path(raw_meta), {'transcript_path': transcript_path})


def _already_requested(state_path: Path | None, conv_id: object, step_index: int) -> bool:
    saved = _read_private_json_nofollow(state_path)
    if saved is None:
        return False
    return (
        saved.get('conversation_id') == (str(conv_id) if conv_id else None)
        and saved.get('step_index') == step_index
    )


def _publish_compaction_signal(
    record: dict,
    events_file: str | None,
    append_event: Callable[[str | None, dict], None],
) -> bool:
    if events_file:
        append_event(events_file, {
            'kind': 'compact_needed',
            'tokens': record['tokens'],
            'limit': record['limit'],
            'step_index': record['step_index'],
        })
        return True
    raw_signal = os.environ.get(ENV_COMPACT_SIGNAL) or ''
    return write_private_json_atomic(Path(raw_signal), record) if raw_signal else False


def maybe_signal_compaction(
    payload: dict,
    conv_id: object,
    events_file: str | None,
    append_event: Callable[[str | None, dict], None],
) -> None:
    """Check `Stop` hook transcript usage and publish a compaction signal when over threshold."""
    transcript_path = payload.get('transcriptPath')
    record_stop_transcript(transcript_path)
    limit = _parse_positive_int_env(ENV_AUTO_COMPACT_TOKENS)
    if (limit is None or payload.get('fullyIdle') is False
            or payload.get('terminationReason') in ('USER_CANCELED', 'ERROR')):
        return
    measured = read_active_context_tokens(transcript_path)
    if measured is None or measured[0] < limit:
        return
    active_tokens, step_index = measured
    raw_state = os.environ.get(ENV_COMPACT_STATE) or ''
    state_path = Path(raw_state) if raw_state else None
    if _already_requested(state_path, conv_id, step_index):
        return
    record = {
        'conversation_id': str(conv_id) if conv_id else None,
        'step_index': step_index,
        'tokens': active_tokens,
        'limit': limit,
        'transcript_path': transcript_path if isinstance(transcript_path, str) else None,
        'created_at': time.time(),
    }
    if _publish_compaction_signal(record, events_file, append_event) and state_path is not None:
        write_private_json_atomic(state_path, record)


def _stat_file_size_nofollow(path: Path | None) -> int:
    if path is None:
        return 0
    try:
        info = path.lstat()
        return info.st_size if stat.S_ISREG(info.st_mode) else 0
    except OSError:
        return 0


def _transcript_from_meta(meta_path: Path | None) -> Path | None:
    data = _read_private_json_nofollow(meta_path)
    raw = data.get('transcript_path') if isinstance(data, dict) else None
    return Path(raw) if isinstance(raw, str) and raw else None


def start_compacting(
    state: AgyPtyCompactionState,
    emit_working: Callable[[str | None], None],
    transcript_path: Path | None = None,
) -> None:
    """Enter compaction tracking mode and snapshot the current transcript byte offset."""
    resolved = transcript_path or _transcript_from_meta(state.compact_meta)
    state.compacting = True
    state.compact_started_at = time.monotonic()
    state.compact_tail = ''
    state.compact_transcript = resolved
    state.transcript_offset = _stat_file_size_nofollow(resolved)
    state.transcript_remainder = b''
    state.last_checkpoint_poll = state.compact_started_at
    emit_working('compact')


def finish_compacting(
    state: AgyPtyCompactionState,
    emit_idle: Callable[[], None],
) -> None:
    """Exit compaction tracking mode and restore OSC 7501 `idle`."""
    state.compacting = False
    state.compact_started_at = 0.0
    state.compact_tail = ''
    state.compact_transcript = None
    state.transcript_offset = 0
    state.transcript_remainder = b''
    emit_idle()


def check_compact_output(
    data: bytes,
    state: AgyPtyCompactionState,
    emit_idle: Callable[[], None],
) -> None:
    """Inspect full newly-read PTY output for Antigravity `/compact` completion markers."""
    if not state.compacting:
        return
    cleaned = _ANSI_OUTPUT_RE.sub('', data.decode('utf-8', errors='ignore'))
    cleaned = re.sub(r'\s+', ' ', cleaned)
    combined = state.compact_tail + cleaned
    if any(marker in combined for marker in _DONE_MARKERS):
        finish_compacting(state, emit_idle)
        return
    state.compact_tail = combined[-2048:]


def _read_appended_bytes(path: Path, offset: int) -> tuple[bytes, int]:
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0)
    try:
        fd = os.open(path, flags)
    except OSError:
        return b'', offset
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            return b'', offset
        start = 0 if info.st_size < offset else offset
        if info.st_size <= start:
            return b'', start
        os.lseek(fd, start, os.SEEK_SET)
        chunk = os.read(fd, min(info.st_size - start, 262144))
        return chunk, start + len(chunk)
    except OSError:
        return b'', offset
    finally:
        os.close(fd)


def _bytes_have_checkpoint(data: bytes) -> bool:
    for line in data.decode('utf-8', errors='replace').splitlines():
        if '"CHECKPOINT"' not in line:
            continue
        with contextlib.suppress(ValueError):
            entry = json.loads(line)
            if isinstance(entry, dict) and entry.get('type') == 'CHECKPOINT':
                return True
    return False


def poll_compact_completion(
    state: AgyPtyCompactionState,
    emit_idle: Callable[[], None],
) -> None:
    """Check compaction timeout and incrementally inspect newly appended transcript bytes."""
    if not state.compacting:
        return
    now = time.monotonic()
    if now - state.compact_started_at >= state.compact_deadline_seconds:
        finish_compacting(state, emit_idle)
        return
    if state.compact_transcript is None or now - state.last_checkpoint_poll < 0.25:
        return
    state.last_checkpoint_poll = now
    chunk, new_offset = _read_appended_bytes(state.compact_transcript, state.transcript_offset)
    state.transcript_offset = new_offset
    if not chunk:
        return
    combined = state.transcript_remainder + chunk
    last_nl = combined.rfind(b'\n')
    if last_nl < 0:
        state.transcript_remainder = combined[-65536:]
        return
    complete = combined[:last_nl + 1]
    state.transcript_remainder = combined[last_nl + 1:]
    if _bytes_have_checkpoint(complete):
        finish_compacting(state, emit_idle)


def _is_escape_complete(buf: str, ch: str) -> bool:
    if buf[1] == '[':
        return _CSI_FINAL_MIN <= ord(ch) <= _CSI_FINAL_MAX or len(buf) >= _CSI_MAX_BUF
    return ch == '\x07' or buf.endswith('\x1b\\') or len(buf) >= _OSC_MAX_BUF


def _advance_escape_state(state: AgyPtyCompactionState, ch: str) -> str | None:
    """Filter ANSI CSI/OSC escape sequences across read boundaries; return plain char or None."""
    if not state.esc_buf:
        if ch == '\x1b':
            state.esc_buf = ch
            return None
        return ch
    buf = state.esc_buf + ch
    if len(buf) == 2:
        if ch in ('[', ']'):
            state.esc_buf = buf
            return None
        state.esc_buf = ''
        return ch if ch in ('\r', '\n') else None
    state.esc_buf = '' if _is_escape_complete(buf, ch) else buf
    return None


def _apply_plain_char(state: AgyPtyCompactionState, ch: str) -> None:
    if ch in ('\x03', '\x15'):
        state.input_line = ''
        state.input_overflow = False
    elif ch in ('\x7f', '\x08'):
        if not state.input_overflow:
            state.input_line = state.input_line[:-1]
    elif ord(ch) >= 32:
        if len(state.input_line) < 64:
            state.input_line += ch
        else:
            state.input_overflow = True


def consume_stdin_for_compact(data: bytes, state: AgyPtyCompactionState) -> tuple[bool, bool]:
    """Update stateful stdin line tracking; return `(submitted_any, submitted_bare_compact)`."""
    if b'\r' not in data and b'\n' not in data and state.input_overflow and not state.esc_buf:
        return False, False
    text = data.decode('utf-8', errors='ignore')
    submitted_any = False
    submitted_compact = False
    for ch in text:
        plain = _advance_escape_state(state, ch)
        if plain is None:
            continue
        if plain in ('\r', '\n'):
            submitted_any = True
            submitted_compact = not state.input_overflow and state.input_line.strip() == '/compact'
            state.input_line = ''
            state.input_overflow = False
        else:
            _apply_plain_char(state, plain)
    return submitted_any, submitted_compact


def _validate_child_signal(
    data: dict | None,
    state: AgyPtyCompactionState,
) -> tuple[bool, Path | None]:
    if not isinstance(data, dict):
        return False, None
    if type(data.get('step_index')) is not int or type(data.get('tokens')) is not int:
        return False, None
    created_at = data.get('created_at')
    if isinstance(created_at, (int, float)) and created_at < state.last_submit_wall:
        return False, None
    raw_path = data.get('transcript_path')
    transcript = Path(raw_path) if isinstance(raw_path, str) and raw_path else None
    return True, transcript


def maybe_trigger_child_compact(
    pending_to_master: bytearray,
    state: AgyPtyCompactionState,
    emit_working: Callable[[str | None], None],
) -> None:
    """Inject `/compact\\r` for child Antigravity roles only when prompt is empty and settled."""
    if state.compact_signal is None or state.compacting or pending_to_master:
        return
    if not state.compact_signal.is_file():
        state.signal_seen_at = None
        return
    if state.input_line or state.input_overflow or state.esc_buf:
        return
    now = time.monotonic()
    if state.signal_seen_at is None:
        state.signal_seen_at = now
        return
    if now - state.signal_seen_at < _SETTLE_SECONDS:
        return
    if state.last_stdin_at > 0.0 and now - state.last_stdin_at < _QUIET_SECONDS:
        return
    data = _read_private_json_nofollow(state.compact_signal)
    with contextlib.suppress(OSError):
        state.compact_signal.unlink()
    state.signal_seen_at = None
    valid, transcript_path = _validate_child_signal(data, state)
    if not valid:
        return
    start_compacting(state, emit_working, transcript_path)
    pending_to_master.extend(b'/compact\r')
