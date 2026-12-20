"""Role discovery, scoped environment, OSC 7501 hooks, and Herdr launcher."""
import argparse
import base64
import contextlib
import json
import os
import re
import select
import shlex
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import tomllib
import uuid
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path

from forgetful_factory.agents.adapters.herdr.agy_compaction import (
    ENV_AUTO_COMPACT_TOKENS,
    ENV_COMPACT_META,
    ENV_COMPACT_SIGNAL,
    ENV_COMPACT_STATE,
    AgyPtyCompactionState,
    check_compact_output,
    consume_stdin_for_compact,
    finish_compacting,
    maybe_signal_compaction,
    maybe_trigger_child_compact,
    parse_compact_deadline_env,
    poll_compact_completion,
    start_compacting,
)
from forgetful_factory.agents.adapters.pi.native_home import saved_pi_home
from forgetful_factory.agents.adapters.pi.selected_skills import selected_skill_files
from forgetful_factory.agents.model import CompactionSettings, validate_compaction
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resource_files import check_real_path
from forgetful_factory.shared.validation import nonblank

_AGENTS_MD = 'AGENTS.md'
_AGENTS_REL_DIR = '.factory/agents'
_AGENT_JSON = 'agent.json'
_APPEND_SYSTEM_MD = 'APPEND_SYSTEM.md'
_ROOT_ENV_FILE = 'root-env.json'
_LAUNCHER_MODULE = 'forgetful_factory.agents.adapters.herdr.launcher'
_HARNESS_PI = 'pi'
_HARNESS_CLAUDE = 'claude_code'
_HARNESS_CODEX = 'codex'
_HARNESS_OPENCODE = 'opencode'
_HARNESS_ANTIGRAVITY = 'antigravity'
_STATE_IDLE = 'idle'
_STATE_WORKING = 'working'
_STATE_BLOCKED = 'blocked'
_ENV_AGENT_DEPTH = 'FACTORY_AGENT_DEPTH'
_ENV_CAN_DELEGATE = 'FACTORY_AGENT_CAN_DELEGATE'
_ENV_DEFAULT_HARNESS = 'FACTORY_DEFAULT_HARNESS'
_ENV_DEFAULT_MODEL = 'FACTORY_DEFAULT_MODEL'
_ENV_DEFAULT_EFFORT = 'FACTORY_DEFAULT_EFFORT'
_ENV_HC_TERMINAL_ID = 'HC_TERMINAL_ID'
_ENV_OPENCODE_CFG = 'OPENCODE_CONFIG_CONTENT'
_ENV_OPENCODE_BASE_CFG = 'FACTORY_OPENCODE_BASE_CONFIG'
_ENV_CLAUDE_COMPACT_WINDOW = 'CLAUDE_CODE_AUTO_COMPACT_WINDOW'
_ENV_CLAUDE_BASE_WINDOW = 'FACTORY_CLAUDE_BASE_COMPACT_WINDOW'
_CLAUDE_DISABLE_COMPACT_VARS = ('DISABLE_AUTO_COMPACT', 'DISABLE_COMPACT')
_RES_INCLUDE_INSTRUCTIONS = 'include_instruction_files'
_NATIVE_SESSION_KEY = 'native_session_id'
_HC_CORE_KEY = 'hc_core_id'
_CREATED_MS_KEY = 'created_ms'
_TERMINAL_KEY = 'terminal'
_ERR_CANNOT_DELEGATE = 'Current role has can_delegate=false and cannot launch subagents.'

_OSC_STATES = frozenset({_STATE_IDLE, _STATE_WORKING, 'done', _STATE_BLOCKED, 'error', 'clear'})
_OSC_KINDS = frozenset({'permission', 'question', 'auth'})
_APP_ALIASES = {_HARNESS_CLAUDE: 'claude', 'copilot_cli': 'copilot'}
_SUPPORTED_HARNESSES = frozenset({
    _HARNESS_PI, _HARNESS_CLAUDE, _HARNESS_CODEX, _HARNESS_OPENCODE, _HARNESS_ANTIGRAVITY,
})
_AGENT_KEYS = frozenset({
    'name', 'description', 'agent_type', 'model', 'effort', 'cwd',
    'resources', 'can_delegate', 'compaction',
})
_PATH_RESOURCES = ('skills', 'extensions', 'plugins')
_RESOURCE_FLAGS = (
    'inherit_personal_resources',
    'inherit_project_resources',
    _RES_INCLUDE_INSTRUCTIONS,
    'include_home_system_prompt',
)
_RESOURCE_KEYS = frozenset({*_PATH_RESOURCES, 'packages', 'mcp_servers', *_RESOURCE_FLAGS})
_LOCAL_PATH_PREFIX = re.compile(r'(?i)^(?:[a-z]+:|~)')
_SAFE_HC_TARGET = re.compile(r'^[A-Za-z0-9._:/-]+$')
_ENV_SPLIT = re.compile(r'[,:\s]+')
_ALWAYS_HIDDEN_ENV = ('DISCORD_BOT_TOKEN', 'FORGETFUL_TOKEN', 'UNDICI_USE_MILO')
_ROOT_ENV_KEYS = (
    'FACTORY_WORKSPACE',
    'FACTORY_ROLE_DIR',
    'FACTORY_COMMAND',
    'FACTORY_FOREMAN_AGENT_FILE',
    'FACTORY_HERDR_LAUNCH',
    'FACTORY_MAX_AGENT_DEPTH',
    _ENV_DEFAULT_HARNESS,
    _ENV_DEFAULT_MODEL,
    _ENV_DEFAULT_EFFORT,
    'FACTORY_FORGETFUL_METHOD',
    'FACTORY_FORGETFUL_INSTANCE',
    'FACTORY_FORGETFUL_EXECUTABLE',
    'FACTORY_FORGETFUL_DIR',
    'FACTORY_FORGETFUL_CONFIG_DIR',
    'FACTORY_FORGETFUL_PROJECT_ID',
    'FORGETFUL_SERVER',
    'DATABASE',
    'SQLITE_PATH',
    'SQLITE_MEMORY',
    'PLANNING_ENABLED',
    'PI_CODING_AGENT_DIR',
    'PI_OFFLINE',
    'HF_HUB_OFFLINE',
    'FACTORY_HIDDEN_ENV',
)

def _js_hook_preamble(app_name: str) -> str:
    return f'''import {{
  closeSync, constants, openSync, readFileSync, renameSync, unlinkSync, writeFileSync,
  writeSync
}} from "node:fs";

const EVENTS_FILE = process.env.FACTORY_HERDR_EVENTS_FILE || "";
const OSC_TARGET = process.env.FACTORY_HERDR_OSC_TARGET || "";
const SESSION_FILE = process.env.FACTORY_HERDR_SESSION_FILE || "";

function osc7501(state, opts = {{}}) {{
  const fields = [`state=${{state}}`];
  if (opts.kind) fields.push(`kind=${{opts.kind}}`);
  fields.push({json.dumps(f'app={app_name}')});
  if (opts.title) {{
    fields.push(`title=${{Buffer.from(String(opts.title), "utf8").toString("base64")}}`);
  }}
  if (opts.msg) {{
    fields.push(`msg=${{Buffer.from(String(opts.msg), "utf8").toString("base64")}}`);
  }}
  const seq = `\\x1b]7501;${{fields.join(":")}}\\x1b\\\\`;
  if (OSC_TARGET === "stdout") {{
    process.stdout.write(seq);
    return;
  }}
  if (OSC_TARGET && OSC_TARGET !== "tty") {{
    try {{
      const fd = openSync(OSC_TARGET, "w");
      try {{ writeSync(fd, seq); }} finally {{ closeSync(fd); }}
      return;
    }} catch {{}}
  }}
  if (process.stdout.isTTY) {{
    process.stdout.write(seq);
    return;
  }}
  try {{
    const fd = openSync("/dev/tty", "w");
    try {{ writeSync(fd, seq); }} finally {{ closeSync(fd); }}
  }} catch {{
    if (process.env.HC_TERMINAL_ID) process.stdout.write(seq);
  }}
}}

function emitEvent(record) {{
  if (!EVENTS_FILE) return;
  let fd;
  try {{
    const flags = constants.O_WRONLY | constants.O_CREAT | constants.O_APPEND
      | (constants.O_NOFOLLOW || 0);
    fd = openSync(EVENTS_FILE, flags, 0o600);
    writeSync(fd, JSON.stringify(record) + "\\n");
  }} catch {{}} finally {{
    if (fd !== undefined) {{
      try {{ closeSync(fd); }} catch {{}}
    }}
  }}
}}

function recordNativeSession(nativeId) {{
  if (!SESSION_FILE || !nativeId) return;
  const tmp = `${{SESSION_FILE}}.${{process.pid}}.tmp`;
  try {{
    const current = JSON.parse(readFileSync(SESSION_FILE, "utf8"));
    current.native_session_id = String(nativeId);
    writeFileSync(tmp, JSON.stringify(current), {{ mode: 0o600 }});
    renameSync(tmp, SESSION_FILE);
  }} catch {{
    try {{ unlinkSync(tmp); }} catch {{}}
  }}
}}
'''


def _pi_extension_source(child_reporting: str | None) -> str:
    return (
        _js_hook_preamble('pi')
        + f'\nconst CHILD_REPORTING = {json.dumps(child_reporting or "")};\n'
        + _PI_EXTENSION_BODY
    )


_PI_EXTENSION_BODY = '''
const AUTO_COMPACT_TOKENS = Number.parseInt(
  process.env.FACTORY_AUTO_COMPACT_TOKENS || "", 10
);

function shouldAutoCompact(ctx) {
  if (!Number.isFinite(AUTO_COMPACT_TOKENS) || AUTO_COMPACT_TOKENS <= 0) return false;
  if (typeof ctx?.getContextUsage !== "function" || typeof ctx?.compact !== "function") {
    return false;
  }
  const usage = ctx.getContextUsage();
  return typeof usage?.tokens === "number" && usage.tokens >= AUTO_COMPACT_TOKENS;
}

export default function (pi) {
  let turnFailed = false;
  let compacting = false;
  if (CHILD_REPORTING) {
    pi.on("before_agent_start", (event) => {
      const base = typeof event?.systemPrompt === "string" ? event.systemPrompt : "";
      if (base.includes(CHILD_REPORTING)) return;
      return { systemPrompt: base ? `${base}\\n\\n${CHILD_REPORTING}` : CHILD_REPORTING };
    });
  }
  pi.on("session_start", (event, ctx) => {
    turnFailed = false;
    compacting = false;
    const sid = ctx?.sessionManager?.getSessionId?.() ?? event?.session_id ?? null;
    recordNativeSession(sid);
    osc7501("idle");
    emitEvent({ kind: "ready", session_id: sid });
  });
  pi.on("agent_start", () => {
    turnFailed = false;
    osc7501("working");
  });
  pi.on("tool_execution_start", (event) => {
    const tool = typeof event?.toolName === "string" ? event.toolName : "";
    osc7501("working", tool ? { title: tool } : {});
  });
  pi.on("message_update", (event) => {
    const ame = event?.assistantMessageEvent || {};
    if (ame.type === "text_end" && ame.content) {
      emitEvent({ kind: "text", text: ame.content });
    }
  });
  pi.on("agent_end", (event, ctx) => {
    let lastAssistant = null;
    for (const message of event?.messages || []) {
      if (message?.role === "assistant") lastAssistant = message;
    }
    if (lastAssistant && (lastAssistant.stopReason === "error"
        || lastAssistant.stopReason === "aborted")) {
      turnFailed = true;
      const reason = String(
        lastAssistant.errorMessage || lastAssistant.stopReason || "Turn failed"
      );
      emitEvent({ kind: "turn_error", error: reason });
      osc7501("error", { msg: reason });
      return;
    }
    if (!shouldAutoCompact(ctx)) {
      osc7501("idle");
    }
  });
  pi.on("agent_settled", (event, ctx) => {
    if (turnFailed || compacting) return;
    if (event?.aborted) {
      osc7501("idle");
      return;
    }
    if (shouldAutoCompact(ctx)) {
      compacting = true;
      osc7501("working", { title: "compact" });
      const finish = () => {
        compacting = false;
        osc7501("idle");
      };
      try {
        ctx.compact({ onComplete: finish, onError: finish });
      } catch {
        finish();
      }
      return;
    }
    osc7501("idle");
  });
}
'''

_PI_EXTENSION_SOURCE = _pi_extension_source(None)

_OPENCODE_PLUGIN_SOURCE = _js_hook_preamble('opencode') + '''
export default async () => {
  let rootSessionId = null;
  const roles = {};
  const seen = new Set();
  const matchesRoot = (sid) => !sid || !rootSessionId || sid === rootSessionId;
  return {
    event: async ({ event }) => {
      const kind = event?.type || "";
      const data = event?.properties || {};
      const info = data.info || {};
      if (kind === "session.created") {
        if (info.parentID) {
          if (!rootSessionId) rootSessionId = String(info.parentID);
          return;
        }
        rootSessionId = info.id ? String(info.id) : null;
        recordNativeSession(rootSessionId);
        osc7501("idle");
        emitEvent({ kind: "ready", session_id: rootSessionId });
      } else if (kind === "message.updated" && info.id) {
        if (!matchesRoot(info.sessionID)) return;
        roles[info.id] = info.role || "";
      } else if (kind === "message.part.updated") {
        const part = data.part || {};
        if (!matchesRoot(part.sessionID || data.sessionID)) return;
        if (part.type === "tool") {
          osc7501("working", part.tool ? { title: part.tool } : {});
        } else {
          osc7501("working");
        }
        if (roles[part.messageID] === "assistant" && part.type === "text"
            && part.time?.end && !seen.has(part.id)) {
          seen.add(part.id);
          if (part.text) emitEvent({ kind: "text", text: part.text });
        }
      } else if (kind === "session.status" && data.status?.type === "busy") {
        if (!matchesRoot(data.sessionID || info.id)) return;
        osc7501("working");
      } else if (kind.startsWith("permission.")) {
        if (!matchesRoot(data.sessionID || info.sessionID)) return;
        if (kind === "permission.replied") {
          osc7501("working");
        } else {
          const msg = data.title || data.permission || "Permission required";
          osc7501("blocked", { kind: "permission", msg: String(msg) });
        }
      } else if (kind === "session.idle") {
        if (!matchesRoot(data.sessionID || info.id)) return;
        osc7501("idle");
      } else if (kind === "session.error") {
        if (!matchesRoot(data.sessionID || info.id)) return;
        const err = data.error;
        const msg = typeof err === "string"
          ? err
          : (err?.data?.message || err?.message || JSON.stringify(err || "Session error"));
        osc7501("error", { msg: String(msg) });
        emitEvent({ kind: "turn_error", error: String(msg) });
      }
    },
  };
};
'''


@dataclass(frozen=True)
class RoleDefinition:
    name: str
    description: str
    agent_type: str | None
    model: str | None
    effort: str | None
    directory: Path
    cwd: Path | None
    can_delegate: bool
    resources: dict
    skill_sources: tuple[str, ...]
    skill_files: tuple[Path, ...]
    agents_md: Path | None
    compaction: CompactionSettings = CompactionSettings()


def _encode_b64(text: str) -> str:
    return base64.b64encode(text.encode('utf-8')).decode('ascii')


def _normalize_app(app: str | None) -> str | None:
    if app is None or app == '':
        return None
    mapped = _APP_ALIASES.get(app, app)
    if any(char in ':;\x00\x1b\x07\r\n' for char in mapped):
        raise FactoryError(f'Invalid OSC 7501 app identifier: {app!r}')
    return mapped


def format_osc7501(
    state: str,
    *,
    app: str | None = None,
    title: str | None = None,
    msg: str | None = None,
    kind: str | None = None,
) -> str:
    """Encode a Herdr OSC 7501 status escape sequence."""
    if state not in _OSC_STATES:
        raise FactoryError(f'Invalid OSC 7501 state: {state!r}')
    fields = [f'state={state}']
    if kind is not None and kind != '':
        if kind not in _OSC_KINDS:
            raise FactoryError(f'Invalid OSC 7501 kind: {kind!r}')
        fields.append(f'kind={kind}')
    normalized_app = _normalize_app(app)
    if normalized_app:
        fields.append(f'app={normalized_app}')
    if title:
        fields.append(f'title={_encode_b64(title)}')
    if msg:
        fields.append(f'msg={_encode_b64(msg)}')
    return f'\x1b]7501;{":".join(fields)}\x1b\\'


def _runtime_directory(workspace: Path, *, create: bool = False) -> Path:
    directory = workspace / '.factory/runtime/herdr'
    check_real_path(directory)
    if create:
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    if directory.exists():
        info = directory.stat()
        if (not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid()
                or stat.S_IMODE(info.st_mode) & 0o077):
            raise FactoryError(f'Herdr runtime must be a private owned directory: {directory}')
    return directory


def herdr_role_launcher(workspace: Path, python: str) -> Path:
    """Write the private executable launcher wrapper at .factory/runtime/herdr/launch-role."""
    directory = _runtime_directory(workspace, create=True)
    launcher = directory / 'launch-role'
    pending = directory / f'.launch-role.{os.getpid()}.tmp'
    resolved_ws = shlex.quote(str(workspace.absolute()))
    script = (
        '#!/bin/sh\n'
        '# Written by Forgetful Factory for herdr role launches.\n'
        f'exec {shlex.quote(python)} -P -m {_LAUNCHER_MODULE} '
        f'--workspace {resolved_ws} "$@"\n'
    )
    try:
        pending.unlink(missing_ok=True)
        descriptor = os.open(
            pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o700,
        )
        with os.fdopen(descriptor, 'w', encoding='utf-8') as stream:
            os.fchmod(stream.fileno(), 0o700)
            stream.write(script)
        os.replace(pending, launcher)
    except OSError as error:
        raise FactoryError(f'Cannot write the Herdr role launcher {launcher}: {error}') from error
    return launcher.absolute()


def _resolve_osc_target(env: Mapping[str, str]) -> str | None:
    if sys.stdout.isatty():
        try:
            return os.ttyname(sys.stdout.fileno())
        except OSError:
            return 'tty'
    if env.get('HC_TERMINAL_ID'):
        return 'stdout'
    return None


def _emit_osc7501(sequence: str, target: str | None) -> None:
    if not target:
        return
    if target == 'stdout':
        sys.stdout.write(sequence)
        sys.stdout.flush()
        return
    if target == 'tty':
        if sys.stdout.isatty():
            sys.stdout.write(sequence)
            sys.stdout.flush()
            return
        device = '/dev/tty'
    else:
        if sys.stdout.isatty():
            with contextlib.suppress(OSError):
                if os.ttyname(sys.stdout.fileno()) == target:
                    sys.stdout.write(sequence)
                    sys.stdout.flush()
                    return
        device = target
    with contextlib.suppress(OSError):
        descriptor = os.open(device, os.O_WRONLY | os.O_NOCTTY)
        try:
            os.write(descriptor, sequence.encode('utf-8'))
        finally:
            os.close(descriptor)


def _append_event(events_file: str | None, record: dict) -> None:
    if not events_file:
        return
    path = Path(events_file)
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    payload = (json.dumps(record, separators=(',', ':')) + '\n').encode('utf-8')
    descriptor = os.open(
        path, os.O_WRONLY | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW, 0o600,
    )
    try:
        os.write(descriptor, payload)
    finally:
        os.close(descriptor)


def _local_path(directory: Path, value: str, field: str) -> Path:
    selected = nonblank(value, field)
    if _LOCAL_PATH_PREFIX.match(selected):
        raise FactoryError(f'{field} must select a local path: {value!r}')
    return Path(os.path.abspath(directory / selected))


def _agents_md_description(path: Path) -> str:
    if not path.is_file():
        return ''
    try:
        lines = path.read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeError) as error:
        raise FactoryError(f'Cannot read {path}: {error}') from error
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith('#') or stripped in ('---', '***', '___'):
            continue
        return stripped
    return ''


def _validate_resources(value: object) -> dict:
    if value is None:
        return {}
    if not isinstance(value, dict) or set(value) - _RESOURCE_KEYS:
        raise FactoryError('Invalid agent resources configuration.')
    for key in (*_PATH_RESOURCES, 'packages'):
        if key in value and not isinstance(value[key], list):
            raise FactoryError(f'Expected resource list for {key}.')
    if value.get('mcp_servers') is not None and value['mcp_servers'] != []:
        raise FactoryError('Resource mcp_servers supports only null or [].')
    for key in _RESOURCE_FLAGS:
        if key in value and type(value[key]) is not bool:
            raise FactoryError(f'Resource {key} must be a boolean.')
    return dict(value)


def _read_agent_json(path: Path) -> dict:
    try:
        document = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, UnicodeError, ValueError) as error:
        raise FactoryError(f'Invalid agent definition {path}: {error}') from error
    if not isinstance(document, dict):
        raise FactoryError(f'Agent definition must be a JSON object: {path}')
    if 'agent' in document or 'roster' in document:
        if (set(document) != {'agent', 'roster'}
                or not isinstance(document['agent'], dict)
                or not isinstance(document['roster'], dict)):
            raise FactoryError(f'Invalid agent/roster definition: {path}')
        raw = dict(document['agent'])
    else:
        raw = dict(document)
    unknown = set(raw) - _AGENT_KEYS
    if unknown:
        raise FactoryError(f'Unknown agent fields in {path}: {", ".join(sorted(unknown))}')
    return raw


def _resolve_role_skills(
    role_dir: Path, resources: dict,
) -> tuple[tuple[str, ...], tuple[Path, ...]]:
    if 'skills' in resources:
        sources = tuple(str(_local_path(role_dir, item, 'agent.resources.skills'))
                        for item in resources['skills'])
    else:
        conventional = role_dir / 'skills'
        sources = (str(conventional.absolute()),) if conventional.is_dir() else ()
    return sources, tuple(selected_skill_files(list(sources)))


def _validate_selector(value: str | None, field: str) -> str | None:
    if value is None:
        return None
    nonblank(value, field)
    if value.startswith('-') or any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise FactoryError(f'{field} must be a valid selector without control characters.')
    return value


def _resolve_agent_type(
    explicit_harness: object,
    default_harness: str | None,
    explicit_model: object,
    default_model: str | None,
) -> str | None:
    if explicit_harness is not None:
        return nonblank(explicit_harness, 'agent_type')
    if default_harness:
        return nonblank(default_harness, _ENV_DEFAULT_HARNESS)
    if explicit_model is not None or default_model:
        return _HARNESS_PI
    return None


def _resolve_model_and_effort(
    raw: dict,
    same_as_default: bool,
    default_model: str | None,
    default_effort: str | None,
) -> tuple[str | None, str | None]:
    explicit_model = raw.get('model')
    if explicit_model is not None:
        model = nonblank(explicit_model, 'model')
    elif default_model and same_as_default:
        model = nonblank(default_model, _ENV_DEFAULT_MODEL)
    else:
        model = None

    if 'effort' in raw:
        effort = None if raw['effort'] is None else nonblank(raw['effort'], 'effort')
    elif explicit_model is None and same_as_default and default_effort:
        effort = nonblank(default_effort, _ENV_DEFAULT_EFFORT)
    else:
        effort = None
    return model, effort


def _validate_loaded_role(
    name: str,
    agent_type: str | None,
    model: str | None,
    effort: str | None,
) -> None:
    if not model or not agent_type:
        raise FactoryError(
            f'Role {name!r} has no configured model in {_AGENT_JSON} and '
            f'{_ENV_DEFAULT_MODEL} is not set.'
        )
    if agent_type not in _SUPPORTED_HARNESSES:
        raise FactoryError(
            f'Unsupported agent_type {agent_type!r} for role {name!r}; '
            f'expected one of: {", ".join(sorted(_SUPPORTED_HARNESSES))}'
        )
    _validate_selector(model, 'model')
    if agent_type == _HARNESS_OPENCODE and effort is not None:
        raise FactoryError(f'Role {name!r} uses {_HARNESS_OPENCODE} and does not support effort.')
    _validate_selector(effort, 'effort')


def _role_name_and_description(raw: dict, role_dir: Path, agents_md: Path) -> tuple[str, str]:
    name = nonblank(raw['name'], 'name') if raw.get('name') is not None else role_dir.name
    raw_desc = raw.get('description')
    if isinstance(raw_desc, str) and raw_desc.strip():
        return name, nonblank(raw_desc, 'description')
    return name, _agents_md_description(agents_md)


def _load_role_dir(
    role_dir: Path,
    *,
    environment: Mapping[str, str],
    require_model: bool,
    agent_json_path: Path | None = None,
) -> RoleDefinition:
    agent_file = agent_json_path or (role_dir / _AGENT_JSON)
    agents_md = role_dir / _AGENTS_MD
    has_json = agent_file.is_file()
    has_md = agents_md.is_file()
    if not has_json and not has_md:
        raise FactoryError(
            f'Role directory must contain {_AGENTS_MD} or {_AGENT_JSON}: {role_dir}'
        )

    raw = _read_agent_json(agent_file) if has_json else {}
    name, description = _role_name_and_description(raw, role_dir, agents_md)
    can_delegate = raw.get('can_delegate', True)
    if type(can_delegate) is not bool:
        raise FactoryError('agent.can_delegate must be a boolean.')
    resources = _validate_resources(raw.get('resources'))
    try:
        compaction = (
            validate_compaction(raw['compaction'])
            if 'compaction' in raw else CompactionSettings()
        )
    except ValueError as error:
        raise FactoryError(f'Invalid agent definition {agent_file}: {error}') from error
    explicit_harness = raw.get('agent_type')
    default_harness = environment.get(_ENV_DEFAULT_HARNESS) or None
    default_model = environment.get(_ENV_DEFAULT_MODEL) or None
    default_effort = environment.get(_ENV_DEFAULT_EFFORT) or None

    agent_type = _resolve_agent_type(
        explicit_harness, default_harness, raw.get('model'), default_model,
    )
    same_as_default = explicit_harness is None or explicit_harness == default_harness
    model, effort = _resolve_model_and_effort(
        raw, same_as_default, default_model, default_effort,
    )
    if require_model:
        _validate_loaded_role(name, agent_type, model, effort)

    cwd = _local_path(role_dir, raw['cwd'], 'agent.cwd') if 'cwd' in raw else None
    skill_sources, skill_files = (
        _resolve_role_skills(role_dir, resources) if require_model else ((), ())
    )
    return RoleDefinition(
        name=name,
        description=description,
        agent_type=agent_type,
        model=model,
        effort=effort,
        directory=Path(os.path.abspath(role_dir)),
        cwd=cwd,
        can_delegate=can_delegate,
        resources=resources,
        skill_sources=skill_sources,
        skill_files=skill_files,
        agents_md=agents_md.absolute() if has_md else None,
        compaction=compaction,
    )


def discover_roles(
    workspace: Path, *, environment: Mapping[str, str] = os.environ,
) -> list[dict]:
    """List all .factory/agents/<name>/ roles containing AGENTS.md or agent.json."""
    agents_dir = workspace / _AGENTS_REL_DIR
    if not agents_dir.is_dir():
        return []
    roles: list[dict] = []
    for entry in sorted(agents_dir.iterdir()):
        if entry.name.startswith('.') or not entry.is_dir():
            continue
        if not (entry / _AGENTS_MD).is_file() and not (entry / _AGENT_JSON).is_file():
            continue
        role = _load_role_dir(entry, environment=environment, require_model=False)
        item: dict[str, object] = {
            'name': role.name,
            'description': role.description,
            'agent_type': role.agent_type,
            'model': role.model,
            'effort': role.effort,
            'directory': str(role.directory),
        }
        if role.compaction.max_tokens is not None:
            item['compaction'] = {'max_tokens': role.compaction.max_tokens}
        roles.append(item)
    return sorted(roles, key=lambda item: (item['name'], item['directory']))


def _find_path_role(
    candidate: Path,
    raw_ws: Path | None,
) -> tuple[Path | None, Path | None]:
    bases = [Path.cwd()]
    if raw_ws is not None:
        bases.extend([raw_ws, raw_ws / _AGENTS_REL_DIR])
    for base in bases:
        probe = Path(os.path.abspath(base / candidate))
        if probe.is_file():
            return probe.parent, probe
        if probe.is_dir():
            return probe, None
    return None, None


def _infer_workspace_from_role(resolved_dir: Path, raw_ws: Path | None) -> Path:
    if raw_ws is not None:
        return Path(os.path.abspath(raw_ws))
    if resolved_dir.parent.name == 'agents' and resolved_dir.parent.parent.name == '.factory':
        return Path(os.path.abspath(resolved_dir.parent.parent.parent))
    return Path(os.path.abspath(Path.cwd()))


def _find_named_role_dir(
    ws: Path,
    role_arg: str,
    environment: Mapping[str, str],
) -> Path | None:
    matches = [
        Path(item['directory'])
        for item in discover_roles(ws, environment=environment)
        if item['name'] == role_arg
    ]
    if len(matches) > 1:
        raise FactoryError(f'Ambiguous role name {role_arg!r}; pass its folder path instead.')
    return matches[0] if matches else None


def _resolve_role_target(
    role_arg: str,
    workspace: Path | None,
    environment: Mapping[str, str],
) -> tuple[Path, Path, Path | None]:
    raw_ws = workspace or (
        Path(environment['FACTORY_WORKSPACE']) if environment.get('FACTORY_WORKSPACE') else None
    )
    candidate = Path(role_arg)
    has_sep = '/' in role_arg or os.sep in role_arg or candidate.is_absolute()
    if has_sep:
        resolved_dir, agent_json = _find_path_role(candidate, raw_ws)
    else:
        if role_arg in ('', '.', '..'):
            raise FactoryError(f'Invalid role name: {role_arg!r}')
        ws = raw_ws or Path.cwd()
        probe = Path(os.path.abspath(ws / _AGENTS_REL_DIR / role_arg))
        found = probe if probe.is_dir() else _find_named_role_dir(ws, role_arg, environment)
        resolved_dir, agent_json = (found, None) if found is not None else (None, None)

    if resolved_dir is None:
        raise FactoryError(f'Role not found: {role_arg}')
    return _infer_workspace_from_role(resolved_dir, raw_ws), resolved_dir, agent_json


def _parse_depth(value: str, name: str) -> int:
    try:
        parsed = int(value)
    except ValueError as error:
        raise FactoryError(f'{name} must be a non-negative integer, got {value!r}.') from error
    if parsed < 0:
        raise FactoryError(f'{name} must be a non-negative integer, got {value!r}.')
    return parsed


def _workspace_secret_names(workspace: Path) -> set[str]:
    names = set(_ALWAYS_HIDDEN_ENV)
    config_path = workspace / '.factory/factory.toml'
    if not config_path.is_file():
        return names
    with contextlib.suppress(OSError, UnicodeError, tomllib.TOMLDecodeError):
        raw = tomllib.loads(config_path.read_text(encoding='utf-8'))
        discord = raw.get('discord') if isinstance(raw, dict) else None
        token_var = discord.get('token_variable') if isinstance(discord, dict) else None
        if isinstance(token_var, str) and token_var.strip():
            names.add(token_var.strip())
    return names


def _safe_child_record_path(directory: Path, record_id: str) -> Path:
    if not record_id or '/' in record_id or '\\' in record_id or record_id in ('.', '..'):
        raise FactoryError(f'Invalid identifier: {record_id!r}')
    return directory / f'{record_id}.json'


def _terminals_directory(workspace: Path, *, create: bool = False) -> Path:
    directory = _runtime_directory(workspace, create=create) / 'terminals'
    check_real_path(directory)
    if create:
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    return directory


def _read_private_json(path: Path) -> dict | None:
    try:
        check_real_path(path)
        descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    except (FactoryError, OSError):
        return None
    owns_fd = True
    try:
        info = os.fstat(descriptor)
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
                or stat.S_IMODE(info.st_mode) & 0o077):
            return None
        stream = os.fdopen(descriptor, 'r', encoding='utf-8')
        owns_fd = False
        with stream:
            loaded = json.load(stream)
            return loaded if isinstance(loaded, dict) else None
    except (OSError, UnicodeError, ValueError):
        return None
    finally:
        if owns_fd:
            with contextlib.suppress(OSError):
                os.close(descriptor)


def _probe_hc_terminal(
    workspace: Path,
    terminal_id: str,
    environment: Mapping[str, str],
    *,
    session: str | None = None,
) -> dict | None:
    if not terminal_id:
        return None
    try:
        from forgetful_factory.agents.adapters.herdr.client import HerdrClient

        return HerdrClient(
            workspace, session=session, env=environment, request_timeout=2.0,
        ).inspect_terminal_sync(terminal_id)
    except (FactoryError, OSError):
        return None


def _inspect_previous_terminal(
    workspace: Path,
    prev_tid: str,
    environment: Mapping[str, str],
    *,
    session: str | None = None,
) -> tuple[str, dict | None]:
    if not prev_tid:
        return 'unavailable', None
    try:
        from forgetful_factory.agents.adapters.herdr.client import HerdrClient, HerdrError

        client = HerdrClient(
            workspace, session=session, env=environment, request_timeout=2.0,
        )
        try:
            return 'ok', client.inspect_terminal_sync(prev_tid)
        except HerdrError as error:
            if error.kind != 'not_found':
                return 'unavailable', None
            status = client.server_status_sync()
            core = status.get('core')
            core_id = (
                core.get('id')
                if isinstance(core, dict) and isinstance(core.get('id'), str)
                else None
            )
            return 'not_found', {'core_id': core_id}
    except (FactoryError, OSError):
        return 'unavailable', None


def _save_root_env(
    workspace: Path,
    env: Mapping[str, str],
    *,
    hc_snapshot: dict | None = None,
) -> None:
    directory = _runtime_directory(workspace, create=True)
    hidden = _workspace_secret_names(workspace)
    if raw_hidden := env.get('FACTORY_HIDDEN_ENV'):
        hidden.update(part for part in _ENV_SPLIT.split(raw_hidden) if part)
    payload: dict[str, object] = {
        key: env[key]
        for key in _ROOT_ENV_KEYS
        if key not in hidden and key in env and env[key] != ''
    }
    if hc_snapshot is not None:
        if isinstance(hc_snapshot.get('core_id'), str) and hc_snapshot['core_id']:
            payload[_HC_CORE_KEY] = hc_snapshot['core_id']
        if isinstance(hc_snapshot.get('session'), str) and hc_snapshot['session']:
            payload['hc_session'] = hc_snapshot['session']
    _write_session_record(directory / _ROOT_ENV_FILE, payload)


def _merge_saved_root_env(workspace: Path, environment: Mapping[str, str]) -> dict[str, str]:
    merged = dict(environment)
    saved = _read_private_json(_runtime_directory(workspace) / _ROOT_ENV_FILE)
    if not saved:
        return merged
    for key in _ROOT_ENV_KEYS:
        if isinstance(saved.get(key), str) and saved[key] != '':
            merged[key] = saved[key]
    return merged


def _verify_parent_record(
    workspace: Path,
    parent_tid: str,
    core_id: object,
    environment: Mapping[str, str],
) -> tuple[int, bool] | None:
    try:
        record_path = _safe_child_record_path(_terminals_directory(workspace), parent_tid)
    except FactoryError:
        return None
    record = _read_private_json(record_path)
    if not record or type(record.get('depth')) is not int:
        return None
    if record.get(_HC_CORE_KEY) and core_id and record.get(_HC_CORE_KEY) != core_id:
        return None
    if record.get(_CREATED_MS_KEY) is not None:
        parent_snapshot = _probe_hc_terminal(workspace, parent_tid, environment)
        parent_info = parent_snapshot.get(_TERMINAL_KEY) if parent_snapshot else None
        if (not isinstance(parent_info, dict)
                or parent_info.get(_CREATED_MS_KEY) != record.get(_CREATED_MS_KEY)):
            return None
    return record['depth'], bool(record.get('can_delegate', True))


def _lookup_parent_terminal_policy(
    workspace: Path,
    environment: Mapping[str, str],
    *,
    current_snapshot: dict | None = None,
    expected_core_id: str | None = None,
) -> tuple[int, bool] | None:
    terminal_id = environment.get(_ENV_HC_TERMINAL_ID, '').strip()
    if not terminal_id:
        return None
    snapshot = (
        current_snapshot
        if current_snapshot is not None
        else _probe_hc_terminal(workspace, terminal_id, environment)
    )
    if snapshot is None:
        return None
    core_id = snapshot.get('core_id')
    if expected_core_id and core_id != expected_core_id:
        return None
    info = snapshot.get(_TERMINAL_KEY)
    if not isinstance(info, dict):
        return None
    parent_id = info.get('parent')
    if not isinstance(parent_id, str) or not parent_id.strip():
        return None
    return _verify_parent_record(workspace, parent_id.strip(), core_id, environment)


def _record_terminal_policy(
    workspace: Path,
    environment: Mapping[str, str],
    *,
    depth: int,
    can_delegate: bool,
    role_name: str,
    session_id: str,
    hc_snapshot: dict | None = None,
) -> None:
    terminal_id = environment.get(_ENV_HC_TERMINAL_ID, '').strip()
    if not terminal_id:
        return
    term_info = hc_snapshot.get(_TERMINAL_KEY) if isinstance(hc_snapshot, dict) else None
    created_ms = term_info.get(_CREATED_MS_KEY) if isinstance(term_info, dict) else None
    core_id = hc_snapshot.get('core_id') if isinstance(hc_snapshot, dict) else None
    with contextlib.suppress(FactoryError, OSError):
        record_path = _safe_child_record_path(
            _terminals_directory(workspace, create=True), terminal_id,
        )
        _write_session_record(record_path, {
            'terminal_id': terminal_id,
            _HC_CORE_KEY: core_id if isinstance(core_id, str) else None,
            _CREATED_MS_KEY: created_ms if type(created_ms) is int else None,
            'depth': depth,
            'can_delegate': can_delegate,
            'role': role_name,
            'agent_session_id': session_id,
        })


def _sessions_directory(workspace: Path, *, create: bool = False) -> Path:
    directory = _runtime_directory(workspace, create=create) / 'sessions'
    check_real_path(directory)
    if create:
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    return directory


def _session_record_path(workspace: Path, session_id: str, *, create: bool = False) -> Path:
    if '/' in session_id or '\\' in session_id or session_id in ('.', '..'):
        raise FactoryError(f'Invalid session identifier: {session_id!r}')
    return _sessions_directory(workspace, create=create) / f'{session_id}.json'


@contextlib.contextmanager
def _lock_session_file(workspace: Path, session_id: str):
    if '/' in session_id or '\\' in session_id or session_id in ('.', '..'):
        raise FactoryError(f'Invalid session identifier: {session_id!r}')
    sessions_dir = _sessions_directory(workspace, create=True)
    lock_path = sessions_dir / f'.{session_id}.lock'
    check_real_path(lock_path)
    lock_fd = os.open(lock_path, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        info = os.fstat(lock_fd)
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid():
            raise FactoryError(f'Session lock must be a private regular file: {lock_path}')
        os.fchmod(lock_fd, 0o600)
        import fcntl

        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        try:
            yield
        finally:
            with contextlib.suppress(OSError):
                fcntl.flock(lock_fd, fcntl.LOCK_UN)
    finally:
        with contextlib.suppress(OSError):
            os.close(lock_fd)


def _write_session_record(path: Path, record: dict) -> None:
    check_real_path(path)
    pending = path.parent / f'.{path.name}.{os.getpid()}.tmp'
    pending.unlink(missing_ok=True)
    descriptor = os.open(
        pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600,
    )
    with os.fdopen(descriptor, 'w', encoding='utf-8') as stream:
        os.fchmod(stream.fileno(), 0o600)
        stream.write(json.dumps(record))
    os.replace(pending, path)


def _read_session_record(workspace: Path, session_id: str) -> dict | None:
    try:
        path = _session_record_path(workspace, session_id, create=False)
    except FactoryError:
        return None
    return _read_private_json(path)


def _update_native_session_id(session_file: str | None, native_id: object) -> None:
    if not session_file or not isinstance(native_id, str) or not native_id.strip():
        return
    path = Path(session_file)
    current = _read_private_json(path)
    if current is None:
        return
    with contextlib.suppress(FactoryError, OSError):
        current[_NATIVE_SESSION_KEY] = native_id
        _write_session_record(path, current)


def _strip_hidden_secrets(env: dict[str, str], workspace: Path) -> None:
    hidden = _workspace_secret_names(workspace)
    if raw_hidden := env.get('FACTORY_HIDDEN_ENV'):
        hidden.update(part for part in _ENV_SPLIT.split(raw_hidden) if part)
    for name in hidden:
        env.pop(name, None)
    env.pop('FACTORY_HERDR_EVENTS_FILE', None)
    env.pop('FACTORY_HERDR_OSC_TARGET', None)
    env.pop('FACTORY_HERDR_SESSION_FILE', None)


def _prepend_runtime_bins(env: dict[str, str], workspace: Path) -> None:
    runtime_bins = [
        str(workspace / '.factory/runtime/pi/node_modules/.bin'),
        str(workspace / '.factory/runtime/forgetful/bin'),
    ]
    current_path = env.get('PATH', '')
    path_parts = [part for part in current_path.split(os.pathsep) if part] if current_path else []
    missing_bins = [
        entry for entry in runtime_bins if entry not in path_parts and Path(entry).is_dir()
    ]
    if missing_bins:
        env['PATH'] = os.pathsep.join([*missing_bins, *path_parts])


def _apply_root_defaults(env: dict[str, str], role: RoleDefinition) -> None:
    assert role.agent_type and role.model
    env[_ENV_DEFAULT_HARNESS] = role.agent_type
    env[_ENV_DEFAULT_MODEL] = role.model
    if role.effort is not None:
        env[_ENV_DEFAULT_EFFORT] = role.effort
    else:
        env.pop(_ENV_DEFAULT_EFFORT, None)


def _restore_saved_env(env: dict[str, str], base_key: str, target_key: str) -> None:
    raw = env.pop(base_key, None)
    if raw is None:
        return
    try:
        saved = json.loads(raw)
    except ValueError:
        env.pop(target_key, None)
        return
    if isinstance(saved, dict) and saved.get('present') and isinstance(saved.get('value'), str):
        env[target_key] = saved['value']
    else:
        env.pop(target_key, None)


def _snapshot_env_baseline(env: dict[str, str], base_key: str, target_key: str) -> None:
    if base_key in env:
        return
    env[base_key] = json.dumps({
        'present': target_key in env,
        'value': env.get(target_key),
    })


def _scoped_environment(
    base_env: Mapping[str, str],
    *,
    workspace: Path,
    role: RoleDefinition,
    launch_cwd: Path,
    session_id: str,
    child_depth: int,
    is_root: bool,
    events_file: str | None,
    osc_target: str | None,
    session_file: str | None,
) -> dict[str, str]:
    env = dict(base_env)
    _strip_hidden_secrets(env, workspace)
    env['FACTORY_WORKSPACE'] = str(workspace)
    env['FACTORY_AGENT_ROLE'] = role.name
    env['FACTORY_AGENT_SESSION_ID'] = session_id
    if role.agent_type == _HARNESS_PI:
        env['PI_SESSION_ID'] = session_id
    env[_ENV_AGENT_DEPTH] = str(child_depth)
    env[_ENV_CAN_DELEGATE] = '1' if role.can_delegate else '0'
    env['PWD'] = str(launch_cwd)
    _prepend_runtime_bins(env, workspace)
    existing_launcher = env.get('FACTORY_HERDR_LAUNCH', '').strip()
    if not existing_launcher or not Path(existing_launcher).is_file():
        env['FACTORY_HERDR_LAUNCH'] = str(herdr_role_launcher(workspace, sys.executable))
    if is_root:
        _apply_root_defaults(env, role)
    if events_file:
        env['FACTORY_HERDR_EVENTS_FILE'] = events_file
    if osc_target:
        env['FACTORY_HERDR_OSC_TARGET'] = osc_target
    if session_file:
        env['FACTORY_HERDR_SESSION_FILE'] = session_file
    env.pop(ENV_AUTO_COMPACT_TOKENS, None)
    env.pop(ENV_COMPACT_SIGNAL, None)
    env.pop(ENV_COMPACT_STATE, None)
    env.pop(ENV_COMPACT_META, None)
    _restore_saved_env(env, _ENV_CLAUDE_BASE_WINDOW, _ENV_CLAUDE_COMPACT_WINDOW)
    _restore_saved_env(env, _ENV_OPENCODE_BASE_CFG, _ENV_OPENCODE_CFG)
    if role.compaction.max_tokens is not None:
        env[ENV_AUTO_COMPACT_TOKENS] = str(role.compaction.max_tokens)
    return env


def _child_reporting_guidance(is_root: bool, hc_parent_id: str | None) -> str | None:
    if is_root:
        return None
    if hc_parent_id and _SAFE_HC_TARGET.fullmatch(hc_parent_id):
        target = f"`hc send {hc_parent_id} '<result or blocker>'`"
    else:
        target = (
            "`hc send PARENT_ID '<result or blocker>'` using the parent terminal ID "
            'from your task assignment'
        )
    return (
        f'Herdr reporting: reporting results or blockers back to your parent via {target} '
        'is always permitted and expected when done or stuck. Neither read-only rules nor '
        '`can_delegate=false` forbid reporting back to your parent with `hc send`; all other '
        'role and approval rules still apply.'
    )


def _role_guidance_text(
    role: RoleDefinition,
    launch_cwd: Path,
    *,
    include_local_agents_md: bool = False,
    include_append_system: bool = True,
    child_reporting: str | None = None,
) -> str:
    parts: list[str] = []
    include_instructions = role.resources.get(_RES_INCLUDE_INSTRUCTIONS, True)
    if role.agents_md and (role.directory != launch_cwd or include_local_agents_md):
        if include_instructions:
            parts.append(role.agents_md.read_text(encoding='utf-8').strip())
    append_system = role.directory / _APPEND_SYSTEM_MD
    if include_append_system and include_instructions and append_system.is_file():
        text = append_system.read_text(encoding='utf-8').strip()
        if text:
            parts.append(text)
    if role.skill_files:
        listed = ', '.join(str(path) for path in role.skill_files)
        parts.append(f'Read these selected skills before work: {listed}')
    if child_reporting:
        parts.append(child_reporting)
    return '\n\n'.join(part for part in parts if part)


def _prompt_with_skills(
    role: RoleDefinition,
    launch_cwd: Path,
    prompt: str | None,
    *,
    child_reporting: str | None = None,
) -> str | None:
    if prompt is None:
        return None
    guidance = _role_guidance_text(role, launch_cwd, child_reporting=child_reporting)
    return f'{guidance}\n\n{prompt}' if guidance else prompt


def _append_pi_isolation_flags(
    command: list[str],
    role: RoleDefinition,
    launch_cwd: Path,
    env: dict[str, str],
) -> None:
    resources = role.resources
    if not resources.get('inherit_project_resources', True):
        command.append('--no-approve')
    if not resources.get('inherit_personal_resources', True):
        command.extend([
            '--no-extensions', '--no-skills', '--no-prompt-templates', '--no-themes', '--offline',
        ])
        env.setdefault('PI_OFFLINE', '1')
    if resources.get('mcp_servers') is not None:
        command.append('--no-mcp')
    if not resources.get(_RES_INCLUDE_INSTRUCTIONS, True):
        command.append('--no-context-files')
    if not resources.get('include_home_system_prompt', True):
        project_prompt = launch_cwd / '.pi' / 'SYSTEM.md'
        if project_prompt.exists() and resources.get('inherit_project_resources', True):
            raise FactoryError(
                'Pi interactive home prompt exclusion with project .pi/SYSTEM.md is unsupported.'
            )
        command.extend(['--system-prompt', ''])


def _build_pi_command(
    role: RoleDefinition,
    launch_cwd: Path,
    hook_dir: Path,
    env: dict[str, str],
    *,
    auto_approve: bool,
    native_session_id: str,
    is_resume: bool,
    prompt: str | None,
    child_reporting: str | None = None,
) -> list[str]:
    del auto_approve, is_resume  # Pi runs tools interactively; --approve is project-file trust.
    extension = hook_dir / 'herdr-pi-events.mjs'
    extension.write_text(_pi_extension_source(child_reporting), encoding='utf-8')
    os.chmod(extension, 0o600)

    command = ['pi', '--extension', str(extension), '--session-id', native_session_id]
    if role.model:
        command.extend(['--model', role.model])
    if role.effort:
        command.extend(['--thinking', role.effort])
    _append_pi_isolation_flags(command, role, launch_cwd, env)

    resources = role.resources
    for item in resources.get('extensions', []):
        resolved = _local_path(role.directory, item, 'resources.extensions')
        command.extend(['--extension', str(resolved)])
    for skill in role.skill_files:
        command.extend(['--skill', str(skill)])
    if role.agents_md and role.directory != launch_cwd and resources.get(
            _RES_INCLUDE_INSTRUCTIONS, True):
        command.extend(['--append-system-prompt', str(role.agents_md)])
    if prompt is not None:
        command.extend(['--', prompt])
    return command


def _apply_claude_compaction(role: RoleDefinition, env: dict[str, str]) -> None:
    if role.compaction.max_tokens is None:
        return
    for var in _CLAUDE_DISABLE_COMPACT_VARS:
        raw = env.get(var, '').strip().lower()
        if raw not in ('', '0', 'false'):
            raise FactoryError(
                f'Claude Code compaction.max_tokens conflicts with {var}={env[var]!r} '
                'in the environment.'
            )
    _snapshot_env_baseline(env, _ENV_CLAUDE_BASE_WINDOW, _ENV_CLAUDE_COMPACT_WINDOW)
    env[_ENV_CLAUDE_COMPACT_WINDOW] = str(role.compaction.max_tokens)


def _build_claude_command(
    role: RoleDefinition,
    launch_cwd: Path,
    hook_dir: Path,
    env: dict[str, str],
    *,
    auto_approve: bool,
    native_session_id: str,
    is_resume: bool,
    prompt: str | None,
    child_reporting: str | None = None,
) -> list[str]:
    _apply_claude_compaction(role, env)
    hook_cmd = shlex.join([
        sys.executable, '-P', '-m', _LAUNCHER_MODULE,
        '--internal-hook', 'claude',
    ])
    hook = {'type': 'command', 'command': hook_cmd}
    settings_path = hook_dir / 'claude-settings.json'
    settings_path.write_text(json.dumps({
        'hooks': {
            name: [{'hooks': [hook]}]
            for name in (
                'SessionStart', 'UserPromptSubmit', 'Notification',
                'PreToolUse', 'PostToolUse', 'PostToolUseFailure', 'Stop',
            )
        },
    }), encoding='utf-8')
    os.chmod(settings_path, 0o600)

    command = ['claude', '--settings', str(settings_path)]
    if is_resume:
        command.extend(['--resume', native_session_id])
    else:
        command.extend(['--session-id', native_session_id])
    if role.model:
        command.extend(['--model', role.model])
    if role.effort:
        command.extend(['--effort', role.effort])
    if auto_approve:
        command.append('--dangerously-skip-permissions')
    for plugin in role.resources.get('plugins', []):
        command.extend(['--plugin-dir', str(_local_path(role.directory, plugin, 'plugins'))])
    claude_md = launch_cwd / 'CLAUDE.md'
    claude_md_text = ''
    if role.directory == launch_cwd and claude_md.is_file():
        with contextlib.suppress(OSError, UnicodeError):
            claude_md_text = claude_md.read_text(encoding='utf-8')
    include_local_agents_md = not (
        role.directory == launch_cwd and f'@{_AGENTS_MD}' in claude_md_text
    )
    include_append_system = f'@{_APPEND_SYSTEM_MD}' not in claude_md_text
    guidance = _role_guidance_text(
        role, launch_cwd,
        include_local_agents_md=include_local_agents_md,
        include_append_system=include_append_system,
        child_reporting=child_reporting,
    )
    if guidance:
        command.extend(['--append-system-prompt', guidance])
    if prompt is not None:
        command.extend(['--', prompt])
    return command


def _build_codex_command(
    role: RoleDefinition,
    launch_cwd: Path,
    _hook_dir: Path,
    _env: dict[str, str],
    *,
    auto_approve: bool,
    native_session_id: str,
    is_resume: bool,
    prompt: str | None,
    child_reporting: str | None = None,
) -> list[str]:
    notify_cmd = [
        sys.executable, '-P', '-m', _LAUNCHER_MODULE,
        '--internal-hook', _HARNESS_CODEX,
    ]
    command = [_HARNESS_CODEX, '--no-daemon']
    if is_resume:
        command.extend(['resume', native_session_id])
    command.extend(['-c', 'notify=' + json.dumps(notify_cmd)])
    if role.model:
        command.extend(['--model', role.model])
    if role.effort:
        command.extend(['-c', 'model_reasoning_effort=' + json.dumps(role.effort)])
    if role.compaction.max_tokens is not None:
        command.extend([
            '-c', 'model_auto_compact_token_limit=' + json.dumps(role.compaction.max_tokens),
        ])
    if auto_approve:
        command.append('--dangerously-bypass-approvals-and-sandbox')
    guidance = _role_guidance_text(role, launch_cwd, child_reporting=child_reporting)
    if guidance:
        command.extend(['-c', 'developer_instructions=' + json.dumps(guidance)])
    if prompt is not None:
        command.extend(['--', prompt])
    return command


def _apply_opencode_compaction(config: dict, role: RoleDefinition) -> None:
    max_tokens = role.compaction.max_tokens
    if max_tokens is None:
        return
    if not role.model or '/' not in role.model:
        raise FactoryError(
            f'OpenCode compaction.max_tokens requires a provider/model selector '
            f'(got {role.model!r}).'
        )
    provider_id, _, raw_model_id = role.model.partition('/')
    base_model_id = raw_model_id.split('#', 1)[0].strip()
    if not provider_id.strip() or not base_model_id:
        raise FactoryError(
            f'OpenCode compaction.max_tokens requires a provider/model selector '
            f'(got {role.model!r}).'
        )
    compaction_cfg = dict(config.get('compaction') or {})
    compaction_cfg['auto'] = True
    config['compaction'] = compaction_cfg
    providers = dict(config.get('providers') or {})
    provider_cfg = dict(providers.get(provider_id) or {})
    models_cfg = dict(provider_cfg.get('models') or {})
    model_cfg = dict(models_cfg.get(base_model_id) or {})
    limit_cfg = dict(model_cfg.get('limit') or {})
    limit_cfg['input'] = max_tokens
    model_cfg['limit'] = limit_cfg
    models_cfg[base_model_id] = model_cfg
    provider_cfg['models'] = models_cfg
    providers[provider_id] = provider_cfg
    config['providers'] = providers


def _prepare_opencode_config(
    role: RoleDefinition,
    launch_cwd: Path,
    plugin: Path,
    env: dict[str, str],
    *,
    child_reporting_file: Path | None = None,
) -> str:
    raw_cfg = env.get(_ENV_OPENCODE_CFG) or '{}'
    try:
        config = json.loads(raw_cfg)
    except json.JSONDecodeError as error:
        raise FactoryError(f'{_ENV_OPENCODE_CFG} must be valid JSON.') from error
    if not isinstance(config, dict):
        raise FactoryError(f'{_ENV_OPENCODE_CFG} must be a JSON object.')

    plugins = list(config.get('plugin', []))
    for item in role.resources.get('plugins', []):
        plugins.append(_local_path(role.directory, item, 'resources.plugins').as_uri())
    plugins.append(plugin.as_uri())
    config['plugin'] = plugins

    if role.skill_sources:
        skills_cfg = dict(config.get('skills') or {})
        skills_cfg['paths'] = [*skills_cfg.get('paths', []), *role.skill_sources]
        config['skills'] = skills_cfg

    include_instructions = role.resources.get(_RES_INCLUDE_INSTRUCTIONS, True)
    instructions = list(config.get('instructions', []))
    if role.agents_md and role.directory != launch_cwd and include_instructions:
        instructions.append(str(role.agents_md))
    append_system = role.directory / _APPEND_SYSTEM_MD
    if include_instructions and append_system.is_file():
        with contextlib.suppress(OSError, UnicodeError):
            if append_system.read_text(encoding='utf-8').strip():
                instructions.append(str(append_system.absolute()))
    if child_reporting_file is not None:
        instructions.append(str(child_reporting_file))
    if instructions:
        config['instructions'] = instructions
    _apply_opencode_compaction(config, role)
    return json.dumps(config)


def _build_opencode_command(
    role: RoleDefinition,
    launch_cwd: Path,
    hook_dir: Path,
    env: dict[str, str],
    *,
    auto_approve: bool,
    native_session_id: str,
    is_resume: bool,
    prompt: str | None,
    child_reporting: str | None = None,
) -> list[str]:
    del is_resume
    plugin = hook_dir / 'opencode-events.mjs'
    plugin.write_text(_OPENCODE_PLUGIN_SOURCE, encoding='utf-8')
    os.chmod(plugin, 0o600)
    reporting_file: Path | None = None
    if child_reporting:
        reporting_file = hook_dir / 'herdr-reporting.md'
        reporting_file.write_text(child_reporting + '\n', encoding='utf-8')
        os.chmod(reporting_file, 0o600)
    _snapshot_env_baseline(env, _ENV_OPENCODE_BASE_CFG, _ENV_OPENCODE_CFG)
    env[_ENV_OPENCODE_CFG] = _prepare_opencode_config(
        role, launch_cwd, plugin, env, child_reporting_file=reporting_file,
    )

    command = [_HARNESS_OPENCODE]
    if role.compaction.max_tokens is not None or child_reporting:
        command.append('--standalone')
    command.extend(['--session', native_session_id])
    if role.model:
        command.extend(['--model', role.model])
    if auto_approve:
        command.append('--auto')
    if prompt is not None:
        command.extend(['--prompt', prompt])
    return command


def _write_antigravity_skills(role: RoleDefinition, agents_cfg_dir: Path) -> None:
    if not role.skill_files:
        return
    grouped: dict[str, list[str]] = {}
    for skill in role.skill_files:
        parent_dir = str(skill.parent.parent)
        names = grouped.setdefault(parent_dir, [])
        if skill.parent.name not in names:
            names.append(skill.parent.name)
    skills_path = agents_cfg_dir / 'skills.json'
    skills_path.write_text(json.dumps({
        'entries': [
            {'path': path, 'include_only': names}
            for path, names in grouped.items()
        ],
    }), encoding='utf-8')
    os.chmod(skills_path, 0o600)


def _build_antigravity_command(
    role: RoleDefinition,
    launch_cwd: Path,
    hook_dir: Path,
    env: dict[str, str],
    *,
    auto_approve: bool,
    native_session_id: str,
    is_resume: bool,
    prompt: str | None,
    child_reporting: str | None = None,
) -> list[str]:
    env[ENV_COMPACT_META] = str(hook_dir / 'compact-meta.json')
    if role.compaction.max_tokens is not None:
        env[ENV_COMPACT_STATE] = str(hook_dir / 'compact-state.json')
    hook_cmd = shlex.join([
        sys.executable, '-P', '-m', _LAUNCHER_MODULE,
        '--internal-hook', _HARNESS_ANTIGRAVITY,
    ])
    tool_group = [{
        'matcher': '*',
        'hooks': [{'type': 'command', 'command': hook_cmd, 'timeout': 10}],
    }]
    agents_cfg_dir = hook_dir / '.agents'
    agents_cfg_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    hooks_path = agents_cfg_dir / 'hooks.json'
    hooks_path.write_text(json.dumps({
        'herdr-session': {
            'SessionStart': [{'type': 'command', 'command': hook_cmd, 'timeout': 10}],
            'PreInvocation': [{'type': 'command', 'command': hook_cmd, 'timeout': 10}],
            'PreToolUse': tool_group,
            'PostToolUse': tool_group,
            'Stop': [{'type': 'command', 'command': hook_cmd, 'timeout': 10}],
        },
    }), encoding='utf-8')
    os.chmod(hooks_path, 0o600)
    _write_antigravity_skills(role, agents_cfg_dir)

    if prompt is None:
        guidance = _role_guidance_text(role, launch_cwd, child_reporting=child_reporting)
        if guidance:
            guidance_file = hook_dir / _AGENTS_MD
            guidance_file.write_text(guidance + '\n', encoding='utf-8')
            os.chmod(guidance_file, 0o600)

    command = ['agy']
    if auto_approve:
        command.append('--dangerously-skip-permissions')
    if role.model:
        command.extend(['--model', role.model])
    if role.effort:
        command.extend(['--effort', role.effort])
    if is_resume:
        command.extend(['--conversation', native_session_id])
    if role.directory != launch_cwd:
        command.extend(['--add-dir', str(role.directory)])
    command.extend(['--add-dir', str(hook_dir)])
    mapped_prompt = _prompt_with_skills(
        role, launch_cwd, prompt, child_reporting=child_reporting,
    )
    if mapped_prompt is not None:
        command.extend(['--prompt-interactive', mapped_prompt])
    return command


_HARNESS_BUILDERS = {
    _HARNESS_PI: _build_pi_command,
    _HARNESS_CLAUDE: _build_claude_command,
    _HARNESS_CODEX: _build_codex_command,
    _HARNESS_OPENCODE: _build_opencode_command,
    _HARNESS_ANTIGRAVITY: _build_antigravity_command,
}


def _copy_winsize(src_fd: int, dst_fd: int) -> None:
    import fcntl
    import termios

    with contextlib.suppress(OSError):
        size = fcntl.ioctl(src_fd, termios.TIOCGWINSZ, b'\x00' * 8)
        fcntl.ioctl(dst_fd, termios.TIOCSWINSZ, size)


def _poll_startup_ready(
    process: subprocess.Popen,
    on_ready: Callable[[], None] | None,
) -> bool:
    if on_ready is None:
        return False
    deadline = time.monotonic() + 0.1
    while time.monotonic() < deadline:
        if process.poll() is not None:
            return False
        time.sleep(0.01)
    if process.poll() is None:
        on_ready()
        return True
    return False


def _run_subprocess(
    command: list[str],
    cwd: Path,
    env: dict[str, str],
    role_name: str,
    *,
    on_ready: Callable[[], None] | None = None,
) -> int:
    try:
        process = subprocess.Popen(command, cwd=cwd, env=env)
    except OSError as error:
        raise FactoryError(
            f'Cannot start {command[0]} for role {role_name!r}: {error}'
        ) from error

    def _forward(signum, _frame):
        with contextlib.suppress(ProcessLookupError):
            process.send_signal(signum)

    def _ignore_int(_signum, _frame):
        return

    prev_term = signal.signal(signal.SIGTERM, _forward)
    prev_int = signal.signal(signal.SIGINT, _ignore_int)
    try:
        ready_fired = _poll_startup_ready(process, on_ready)
        code = process.wait()
    finally:
        signal.signal(signal.SIGINT, prev_int)
        signal.signal(signal.SIGTERM, prev_term)
    exit_code = 128 + (-code) if code < 0 else code
    if not ready_fired and on_ready is not None and exit_code == 0:
        on_ready()
    return exit_code


def _write_all(fd: int, payload: bytes) -> None:
    view = memoryview(payload)
    while view:
        try:
            written = os.write(fd, view)
        except InterruptedError:
            continue
        if written <= 0:
            break
        view = view[written:]


def _open_agy_pty(
    command: list[str],
    cwd: Path,
    env: dict[str, str],
    role_name: str,
) -> tuple[subprocess.Popen, int, int, int]:
    import fcntl
    import pty
    import termios

    master, slave = pty.openpty()
    stdin_fd = sys.stdin.fileno()
    stdout_fd = sys.stdout.fileno()
    _copy_winsize(stdin_fd, slave)

    def _child_setup():
        os.setsid()
        fcntl.ioctl(slave, termios.TIOCSCTTY, 0)

    try:
        process = subprocess.Popen(
            command,
            cwd=cwd,
            env=env,
            stdin=slave,
            stdout=slave,
            stderr=slave,
            preexec_fn=_child_setup,
            close_fds=True,
        )
    except OSError as error:
        os.close(master)
        os.close(slave)
        raise FactoryError(f'Cannot start {command[0]} for role {role_name!r}: {error}') from error
    os.close(slave)
    return process, master, stdin_fd, stdout_fd


def _read_pty_master(
    master: int,
    stdout_fd: int,
    state: AgyPtyCompactionState,
    emit_idle: Callable[[], None],
) -> bool:
    try:
        data = os.read(master, 65536)
    except BlockingIOError:
        return True
    except OSError:
        return False
    if not data:
        return False
    _write_all(stdout_fd, data)
    check_compact_output(data, state, emit_idle)
    return True


def _read_pty_stdin(
    stdin_fd: int,
    pending_to_master: bytearray,
    state: AgyPtyCompactionState,
    emit_working: Callable[[str | None], None],
) -> bool:
    data = os.read(stdin_fd, 65536)
    if not data:
        return False
    state.last_stdin_at = time.monotonic()
    submitted, is_bare_compact = consume_stdin_for_compact(data, state)
    if submitted:
        if state.compact_signal is not None:
            with contextlib.suppress(OSError):
                state.compact_signal.unlink()
            state.signal_seen_at = None
        if is_bare_compact:
            start_compacting(state, emit_working)
        else:
            state.last_submit_wall = time.time()
            state.compacting = False
            state.compact_tail = ''
            emit_working(None)
    pending_to_master.extend(data)
    return True


def _write_pty_master(master: int, pending_to_master: bytearray) -> None:
    try:
        written = os.write(master, pending_to_master)
        del pending_to_master[:written]
    except (BlockingIOError, InterruptedError):
        pass
    except OSError:
        pending_to_master.clear()


def _maybe_fire_pty_ready(
    on_ready: Callable[[], None] | None,
    ready_fired: bool,
    ready_deadline: float,
    process: subprocess.Popen,
) -> bool:
    if ready_fired or on_ready is None:
        return ready_fired
    if time.monotonic() >= ready_deadline and process.poll() is None:
        on_ready()
        return True
    return False


def _should_stop_pty(
    process: subprocess.Popen,
    pending_to_master: bytearray,
    master: int,
) -> bool:
    if process.poll() is None or pending_to_master:
        return False
    return not select.select([master], [], [], 0)[0]


def _pump_agy_pty_step(
    master: int,
    stdin_fd: int,
    stdout_fd: int,
    pending_to_master: bytearray,
    *,
    stdin_open: bool,
    state: AgyPtyCompactionState,
    emit_working: Callable[[str | None], None],
    emit_idle: Callable[[], None],
    wait_step: float,
) -> tuple[bool, bool]:
    read_fds = [master]
    if stdin_open and len(pending_to_master) < 262144:
        read_fds.append(stdin_fd)
    write_fds = [master] if pending_to_master else []
    readable, writable, _ = select.select(read_fds, write_fds, [], wait_step)
    if master in readable and not _read_pty_master(master, stdout_fd, state, emit_idle):
        return False, stdin_open
    if stdin_fd in readable:
        stdin_open = _read_pty_stdin(stdin_fd, pending_to_master, state, emit_working)
    maybe_trigger_child_compact(pending_to_master, state, emit_working)
    poll_compact_completion(state, emit_idle)
    if (master in writable or pending_to_master) and pending_to_master:
        _write_pty_master(master, pending_to_master)
    return True, stdin_open


def _pump_agy_pty(
    process: subprocess.Popen,
    master: int,
    stdin_fd: int,
    stdout_fd: int,
    state: AgyPtyCompactionState,
    on_ready: Callable[[], None] | None,
) -> tuple[int, bool]:
    stdin_open = True
    pending_to_master = bytearray()
    ready_fired = False
    ready_deadline = time.monotonic() + 0.1 if on_ready is not None else 0.0
    wait_step = 0.02 if on_ready is not None else 0.1

    def _emit_working(title: str | None) -> None:
        _emit_osc7501(
            format_osc7501(_STATE_WORKING, app=_HARNESS_ANTIGRAVITY, title=title),
            state.osc_target,
        )

    def _emit_idle() -> None:
        _emit_osc7501(
            format_osc7501(_STATE_IDLE, app=_HARNESS_ANTIGRAVITY),
            state.osc_target,
        )

    while True:
        keep_going, stdin_open = _pump_agy_pty_step(
            master,
            stdin_fd,
            stdout_fd,
            pending_to_master,
            stdin_open=stdin_open,
            state=state,
            emit_working=_emit_working,
            emit_idle=_emit_idle,
            wait_step=0.1 if ready_fired else wait_step,
        )
        if not keep_going:
            break
        ready_fired = _maybe_fire_pty_ready(on_ready, ready_fired, ready_deadline, process)
        if _should_stop_pty(process, pending_to_master, master):
            break
    if state.compacting:
        finish_compacting(state, _emit_idle)
    return process.wait(), ready_fired


def _run_agy_pty(
    command: list[str],
    cwd: Path,
    env: dict[str, str],
    role_name: str,
    osc_target: str | None,
    *,
    on_ready: Callable[[], None] | None = None,
    compact_signal: Path | None = None,
    compact_meta: Path | None = None,
) -> int:
    import termios
    import tty

    process, master, stdin_fd, stdout_fd = _open_agy_pty(command, cwd, env, role_name)
    saved_tty = termios.tcgetattr(stdin_fd)
    pty_state = AgyPtyCompactionState(
        osc_target=osc_target,
        compact_signal=compact_signal,
        compact_meta=compact_meta,
        compact_deadline_seconds=parse_compact_deadline_env(),
    )

    def _on_winch(_signum, _frame):
        _copy_winsize(stdin_fd, master)

    def _forward(signum, _frame):
        with contextlib.suppress(ProcessLookupError):
            process.send_signal(signum)

    prev_winch = signal.signal(signal.SIGWINCH, _on_winch)
    prev_term = signal.signal(signal.SIGTERM, _forward)
    os.set_blocking(master, False)
    ready_fired = False
    try:
        tty.setraw(stdin_fd, termios.TCSADRAIN)
        code, ready_fired = _pump_agy_pty(
            process, master, stdin_fd, stdout_fd, pty_state, on_ready,
        )
    finally:
        signal.signal(signal.SIGWINCH, prev_winch)
        signal.signal(signal.SIGTERM, prev_term)
        termios.tcsetattr(stdin_fd, termios.TCSADRAIN, saved_tty)
        os.close(master)
    exit_code = 128 + (-code) if code < 0 else code
    if not ready_fired and on_ready is not None and exit_code == 0:
        on_ready()
    return exit_code


def _extract_hc_parent_id(current_hc_snapshot: dict | None) -> str | None:
    if not isinstance(current_hc_snapshot, dict):
        return None
    term_info = current_hc_snapshot.get(_TERMINAL_KEY)
    if not isinstance(term_info, dict):
        return None
    raw_parent = term_info.get('parent')
    return raw_parent.strip() if isinstance(raw_parent, str) and raw_parent.strip() else None


def _enforce_pi_consent(
    resolved_ws: Path,
    role: RoleDefinition,
    effective_env: dict[str, str],
) -> None:
    if role.agent_type == _HARNESS_PI and (resolved_ws / '.factory/factory.toml').is_file():
        pi_home = saved_pi_home(resolved_ws)
        if not Path(pi_home).is_dir():
            raise FactoryError(
                f'Chosen native Pi home does not exist: {pi_home}. '
                'Run `forgetful-factory init --finalize` to approve a valid Pi home.'
            )
        effective_env['PI_CODING_AGENT_DIR'] = pi_home


def _resolve_current_depth(
    resolved_ws: Path,
    effective_env: Mapping[str, str],
    *,
    current_tid: str,
    current_hc_snapshot: dict | None,
    hc_parent_id: str | None,
    expected_core: str | None,
) -> int:
    if current_tid and (current_hc_snapshot is not None or expected_core is not None):
        parent_policy = _lookup_parent_terminal_policy(
            resolved_ws,
            effective_env,
            current_snapshot=current_hc_snapshot,
            expected_core_id=expected_core,
        )
        if parent_policy is not None:
            current_depth, parent_can_delegate = parent_policy
            if not parent_can_delegate:
                raise FactoryError(_ERR_CANNOT_DELEGATE)
            return current_depth
        if (expected_core is not None or hc_parent_id is not None
                or _ENV_AGENT_DEPTH not in effective_env):
            raise FactoryError(
                'Cannot verify parent Factory agent depth for hc terminal; '
                'refusing unparented child role launch.'
            )
        return _parse_depth(effective_env[_ENV_AGENT_DEPTH], _ENV_AGENT_DEPTH)
    if _ENV_AGENT_DEPTH in effective_env:
        return _parse_depth(effective_env[_ENV_AGENT_DEPTH], _ENV_AGENT_DEPTH)
    return 0


def _resolve_delegation_depth(
    resolved_ws: Path,
    effective_env: Mapping[str, str],
    *,
    is_root: bool,
    current_tid: str,
    current_hc_snapshot: dict | None,
    hc_parent_id: str | None,
    expected_core: str | None,
) -> int:
    if is_root:
        return 0
    if effective_env.get(_ENV_CAN_DELEGATE) == '0':
        raise FactoryError(_ERR_CANNOT_DELEGATE)
    max_depth = _parse_depth(
        effective_env.get('FACTORY_MAX_AGENT_DEPTH', '2'), 'FACTORY_MAX_AGENT_DEPTH',
    )
    current_depth = _resolve_current_depth(
        resolved_ws,
        effective_env,
        current_tid=current_tid,
        current_hc_snapshot=current_hc_snapshot,
        hc_parent_id=hc_parent_id,
        expected_core=expected_core,
    )
    if current_depth >= max_depth:
        raise FactoryError(
            f'Delegation depth limit reached ({current_depth} >= {max_depth}); '
            'leaf workers cannot launch subagents.'
        )
    return current_depth + 1


def _is_live_matching_terminal(prev_snap: dict, saved_session: dict) -> bool:
    prev_term = prev_snap.get(_TERMINAL_KEY)
    if not isinstance(prev_term, dict) or prev_term.get('state') != 'live':
        return False
    saved_core = saved_session.get(_HC_CORE_KEY)
    if saved_core and prev_snap.get('core_id') != saved_core:
        return False
    saved_created = saved_session.get('hc_created_ms')
    return saved_created is None or prev_term.get(_CREATED_MS_KEY) == saved_created


def _check_previous_terminal_liveness(
    resolved_ws: Path,
    *,
    resume_id: str,
    saved_session: dict,
    current_tid: str,
    effective_env: Mapping[str, str],
) -> None:
    raw_prev = saved_session.get('hc_terminal_id')
    prev_tid = raw_prev.strip() if isinstance(raw_prev, str) else ''
    if not prev_tid or prev_tid == current_tid:
        return
    raw_sess = saved_session.get('hc_session')
    prev_session = raw_sess if isinstance(raw_sess, str) and raw_sess else None
    outcome, prev_snap = _inspect_previous_terminal(
        resolved_ws, prev_tid, effective_env, session=prev_session,
    )
    if outcome == 'unavailable':
        if saved_session.get(_HC_CORE_KEY):
            raise FactoryError(
                f'Cannot verify whether hc terminal {prev_tid} for session {resume_id} '
                'exited; liveness is uncertain.'
            )
        return
    if outcome == 'ok' and isinstance(prev_snap, dict) and _is_live_matching_terminal(
        prev_snap, saved_session,
    ):
        raise FactoryError(
            f'Session {resume_id} is still live in hc terminal {prev_tid}; '
            f'steer it with `hc send {prev_tid} ...` instead of concurrent --resume.'
        )


def _validate_resumed_session(
    resolved_ws: Path,
    *,
    resume_id: str | None,
    saved_session: dict | None,
    role: RoleDefinition,
    current_tid: str,
    effective_env: Mapping[str, str],
) -> None:
    if resume_id is None:
        return
    if saved_session is None:
        raise FactoryError(
            f'Session {resume_id!r} has no saved Herdr session record; '
            'start a fresh session instead of resuming an unknown ID.'
        )
    if isinstance(saved_session.get('role'), str) and saved_session['role'] != role.name:
        raise FactoryError(
            f'Session {resume_id} was created for role {saved_session["role"]!r}, '
            f'not {role.name!r}.'
        )
    if (isinstance(saved_session.get('harness'), str)
            and saved_session['harness'] != role.agent_type):
        raise FactoryError(
            f'Session {resume_id} was created for harness {saved_session["harness"]!r}, '
            f'not {role.agent_type!r}.'
        )
    _check_previous_terminal_liveness(
        resolved_ws,
        resume_id=resume_id,
        saved_session=saved_session,
        current_tid=current_tid,
        effective_env=effective_env,
    )
    if role.agent_type in (_HARNESS_CODEX, _HARNESS_ANTIGRAVITY):
        saved_native = saved_session.get(_NATIVE_SESSION_KEY)
        if not (isinstance(saved_native, str) and saved_native.strip()):
            raise FactoryError(
                f'Session {resume_id} for {role.agent_type} has no recorded native session ID; '
                'the prior run exited before saving a resumable thread or conversation.'
            )


def _resolve_launch_cwd(
    cwd: Path | None,
    resume_id: str | None,
    saved_session: dict | None,
    role: RoleDefinition,
    resolved_ws: Path,
) -> Path:
    if cwd is not None:
        launch_cwd = Path(os.path.abspath(cwd))
    elif (resume_id is not None and saved_session
          and isinstance(saved_session.get('cwd'), str)
          and Path(saved_session['cwd']).is_dir()):
        launch_cwd = Path(saved_session['cwd'])
    elif role.cwd is not None:
        launch_cwd = role.cwd
    else:
        inherited_cwd = Path(os.path.abspath(Path.cwd()))
        agents_root = Path(os.path.abspath(resolved_ws / _AGENTS_REL_DIR))
        launch_cwd = (
            role.directory
            if inherited_cwd.parent == agents_root and inherited_cwd != role.directory
            else inherited_cwd
        )
    if not launch_cwd.is_dir():
        raise FactoryError(f'Launch working directory does not exist: {launch_cwd}')
    return launch_cwd


def _attach_hc_metadata(
    record: dict[str, object],
    current_tid: str,
    current_hc_snapshot: dict | None,
) -> None:
    if not current_tid:
        return
    record['hc_terminal_id'] = current_tid
    if not isinstance(current_hc_snapshot, dict):
        return
    if isinstance(current_hc_snapshot.get('session'), str):
        record['hc_session'] = current_hc_snapshot['session']
    if isinstance(current_hc_snapshot.get('core_id'), str):
        record[_HC_CORE_KEY] = current_hc_snapshot['core_id']
    cur_term = current_hc_snapshot.get(_TERMINAL_KEY)
    if isinstance(cur_term, dict) and type(cur_term.get(_CREATED_MS_KEY)) is int:
        record['hc_created_ms'] = cur_term[_CREATED_MS_KEY]


def _write_initial_session_record(
    resolved_ws: Path,
    *,
    session_id: str,
    resume_id: str | None,
    saved_session: dict | None,
    role: RoleDefinition,
    launch_cwd: Path,
    current_tid: str,
    current_hc_snapshot: dict | None,
) -> tuple[Path, str]:
    assert role.agent_type is not None
    saved_native = saved_session.get(_NATIVE_SESSION_KEY) if saved_session else None
    native_session_id = (
        str(saved_native)
        if isinstance(saved_native, str) and saved_native.strip()
        else session_id
    )
    is_cold_deferred = resume_id is None and role.agent_type in (
        _HARNESS_CODEX, _HARNESS_ANTIGRAVITY,
    )
    session_record_file = _session_record_path(resolved_ws, session_id, create=True)
    record: dict[str, object] = {
        'agent_session_id': session_id,
        'role': role.name,
        'harness': role.agent_type,
        'cwd': str(launch_cwd),
        _NATIVE_SESSION_KEY: None if is_cold_deferred else native_session_id,
    }
    _attach_hc_metadata(record, current_tid, current_hc_snapshot)
    _write_session_record(session_record_file, record)
    return session_record_file, native_session_id


def _build_post_spawn_ready_callback(
    role: RoleDefinition,
    *,
    events_path: str | None,
    osc_target: str | None,
    session_id: str,
    prompt: str | None,
) -> Callable[[], None] | None:
    if role.agent_type not in (_HARNESS_CODEX, _HARNESS_ANTIGRAVITY):
        return None
    agent_type = role.agent_type

    def _on_ready() -> None:
        _emit_osc7501(format_osc7501(_STATE_IDLE, app=agent_type), osc_target)
        _append_event(events_path, {'kind': 'ready', 'session_id': session_id})
        if agent_type == _HARNESS_ANTIGRAVITY and prompt is not None:
            _emit_osc7501(format_osc7501(_STATE_WORKING, app=_HARNESS_ANTIGRAVITY), osc_target)

    return _on_ready


def _execute_role_command(
    role: RoleDefinition,
    launch_cwd: Path,
    child_env: dict[str, str],
    *,
    auto_approve: bool,
    native_session_id: str,
    is_resume: bool,
    prompt: str | None,
    events_path: str | None,
    osc_target: str | None,
    session_id: str,
    child_reporting: str | None = None,
) -> int:
    assert role.agent_type is not None
    hook_dir = Path(tempfile.mkdtemp(prefix='herdr-hooks-'))
    os.chmod(hook_dir, 0o700)
    try:
        builder = _HARNESS_BUILDERS[role.agent_type]
        command = builder(
            role, launch_cwd, hook_dir, child_env,
            auto_approve=auto_approve,
            native_session_id=native_session_id,
            is_resume=is_resume,
            prompt=prompt,
            child_reporting=child_reporting,
        )
        on_ready = _build_post_spawn_ready_callback(
            role,
            events_path=events_path,
            osc_target=osc_target,
            session_id=session_id,
            prompt=prompt,
        )
        if role.agent_type == _HARNESS_ANTIGRAVITY and sys.stdin.isatty() and sys.stdout.isatty():
            has_compact = role.compaction.max_tokens is not None
            compact_signal = (
                hook_dir / 'compact-signal.json'
                if has_compact and events_path is None else None
            )
            if compact_signal is not None:
                child_env[ENV_COMPACT_SIGNAL] = str(compact_signal)
            compact_meta = hook_dir / 'compact-meta.json'
            returncode = _run_agy_pty(
                command,
                launch_cwd,
                child_env,
                role.name,
                osc_target,
                on_ready=on_ready,
                compact_signal=compact_signal,
                compact_meta=compact_meta,
            )
        else:
            returncode = _run_subprocess(
                command, launch_cwd, child_env, role.name, on_ready=on_ready,
            )

        if returncode == 0:
            _emit_osc7501(format_osc7501('done', app=role.agent_type), osc_target)
        else:
            _emit_osc7501(
                format_osc7501(
                    'error', app=role.agent_type, msg=f'Exited with status {returncode}',
                ),
                osc_target,
            )
        return returncode
    except FactoryError as error:
        _emit_osc7501(
            format_osc7501('error', app=role.agent_type, msg=str(error)),
            osc_target,
        )
        raise
    finally:
        shutil.rmtree(hook_dir, ignore_errors=True)


def _resolve_root_context(
    resolved_ws: Path,
    environment: Mapping[str, str],
    *,
    root: bool,
) -> tuple[str, dict | None, str | None, str | None, bool]:
    current_tid = environment.get(_ENV_HC_TERMINAL_ID, '').strip()
    current_hc_snapshot = (
        _probe_hc_terminal(resolved_ws, current_tid, environment) if current_tid else None
    )
    hc_parent_id = _extract_hc_parent_id(current_hc_snapshot)
    saved_root = _read_private_json(_runtime_directory(resolved_ws) / _ROOT_ENV_FILE)
    raw_expected_core = saved_root.get(_HC_CORE_KEY) if saved_root else None
    expected_core = (
        raw_expected_core if isinstance(raw_expected_core, str) and raw_expected_core else None
    )
    if root and (_ENV_AGENT_DEPTH in environment or hc_parent_id is not None):
        raise FactoryError(
            'Cannot launch a root role inside an existing Factory agent session '
            'or child hc terminal.'
        )
    already_initialized_core = bool(
        current_tid
        and expected_core is not None
        and isinstance(current_hc_snapshot, dict)
        and current_hc_snapshot.get('core_id') == expected_core
    )
    root_eligible = (
        _ENV_AGENT_DEPTH not in environment
        and hc_parent_id is None
        and not already_initialized_core
    )
    return current_tid, current_hc_snapshot, hc_parent_id, expected_core, root_eligible


def _prepare_locked_session(
    resolved_ws: Path,
    *,
    session_id: str,
    resume_id: str | None,
    role: RoleDefinition,
    cwd: Path | None,
    current_tid: str,
    current_hc_snapshot: dict | None,
    effective_env: Mapping[str, str],
) -> tuple[Path, Path, str]:
    with _lock_session_file(resolved_ws, session_id):
        saved_session = _read_session_record(resolved_ws, resume_id) if resume_id else None
        _validate_resumed_session(
            resolved_ws,
            resume_id=resume_id,
            saved_session=saved_session,
            role=role,
            current_tid=current_tid,
            effective_env=effective_env,
        )
        launch_cwd = _resolve_launch_cwd(cwd, resume_id, saved_session, role, resolved_ws)
        session_record_file, native_session_id = _write_initial_session_record(
            resolved_ws,
            session_id=session_id,
            resume_id=resume_id,
            saved_session=saved_session,
            role=role,
            launch_cwd=launch_cwd,
            current_tid=current_tid,
            current_hc_snapshot=current_hc_snapshot,
        )
    return launch_cwd, session_record_file, native_session_id


def launch_role(
    role_arg: str,
    *,
    workspace: Path | None = None,
    cwd: Path | None = None,
    auto_approve: bool = False,
    events_file: str | None = None,
    resume_id: str | None = None,
    prompt: str | None = None,
    root: bool = False,
    environment: Mapping[str, str] = os.environ,
) -> int:
    """Resolve role files, prepare temporary hooks, emit OSC 7501, and run the harness."""
    resolved_ws, role_dir, agent_json = _resolve_role_target(role_arg, workspace, environment)
    current_tid, current_hc_snapshot, hc_parent_id, expected_core, root_eligible = (
        _resolve_root_context(resolved_ws, environment, root=root)
    )
    is_root_hint = root or (role_dir.name == 'foreman' and root_eligible)
    effective_env = (
        dict(environment)
        if is_root_hint
        else _merge_saved_root_env(resolved_ws, environment)
    )
    role = _load_role_dir(
        role_dir, environment=effective_env, require_model=True, agent_json_path=agent_json,
    )
    assert role.agent_type is not None
    is_root = root or (role.name == 'foreman' and root_eligible)
    if not is_root and is_root_hint:
        effective_env = _merge_saved_root_env(resolved_ws, environment)
    _enforce_pi_consent(resolved_ws, role, effective_env)
    if resume_id is not None:
        _validate_selector(resume_id, 'resume')

    child_depth = _resolve_delegation_depth(
        resolved_ws,
        effective_env,
        is_root=is_root,
        current_tid=current_tid,
        current_hc_snapshot=current_hc_snapshot,
        hc_parent_id=hc_parent_id,
        expected_core=expected_core,
    )
    session_id = resume_id or str(uuid.uuid4())
    launch_cwd, session_record_file, native_session_id = _prepare_locked_session(
        resolved_ws,
        session_id=session_id,
        resume_id=resume_id,
        role=role,
        cwd=cwd,
        current_tid=current_tid,
        current_hc_snapshot=current_hc_snapshot,
        effective_env=effective_env,
    )

    events_path = str(Path(os.path.abspath(events_file))) if events_file else None
    if events_path is not None:
        check_real_path(Path(events_path))
    osc_target = _resolve_osc_target(effective_env)
    child_env = _scoped_environment(
        effective_env,
        workspace=resolved_ws,
        role=role,
        launch_cwd=launch_cwd,
        session_id=session_id,
        child_depth=child_depth,
        is_root=is_root,
        events_file=events_path,
        osc_target=osc_target,
        session_file=str(session_record_file),
    )
    if is_root:
        _save_root_env(resolved_ws, child_env, hc_snapshot=current_hc_snapshot)
    _record_terminal_policy(
        resolved_ws,
        child_env,
        depth=child_depth,
        can_delegate=role.can_delegate,
        role_name=role.name,
        session_id=session_id,
        hc_snapshot=current_hc_snapshot,
    )
    return _execute_role_command(
        role,
        launch_cwd,
        child_env,
        auto_approve=auto_approve,
        native_session_id=native_session_id,
        is_resume=resume_id is not None,
        prompt=prompt,
        events_path=events_path,
        osc_target=osc_target,
        session_id=session_id,
        child_reporting=_child_reporting_guidance(is_root, hc_parent_id),
    )


def _handle_claude_notification(payload: dict, osc_target: str | None) -> None:
    notice = payload.get('notification_type')
    if notice in ('permission_prompt', 'elicitation_dialog'):
        osc_kind = 'permission' if notice == 'permission_prompt' else 'question'
        msg = payload.get('message') or 'Approval required'
        _emit_osc7501(
            format_osc7501(_STATE_BLOCKED, app=_HARNESS_CLAUDE, kind=osc_kind, msg=str(msg)),
            osc_target,
        )


def _handle_claude_hook(
    payload: dict,
    events_file: str | None,
    osc_target: str | None,
    session_file: str | None,
) -> None:
    kind = payload.get('hook_event_name')
    session_id = payload.get('session_id')
    if kind == 'SessionStart':
        _update_native_session_id(session_file, session_id)
        _emit_osc7501(format_osc7501(_STATE_IDLE, app=_HARNESS_CLAUDE), osc_target)
        _append_event(events_file, {'kind': 'ready', 'session_id': session_id})
    elif kind in ('UserPromptSubmit', 'PostToolUse', 'PostToolUseFailure'):
        _emit_osc7501(format_osc7501(_STATE_WORKING, app=_HARNESS_CLAUDE), osc_target)
    elif kind == 'PreToolUse':
        tool = payload.get('tool_name')
        _emit_osc7501(
            format_osc7501(_STATE_WORKING, app=_HARNESS_CLAUDE, title=str(tool) if tool else None),
            osc_target,
        )
    elif kind == 'Notification':
        _handle_claude_notification(payload, osc_target)
    elif kind == 'Stop':
        _emit_osc7501(format_osc7501(_STATE_IDLE, app=_HARNESS_CLAUDE), osc_target)
        text = payload.get('last_assistant_message')
        if isinstance(text, str) and text:
            _append_event(events_file, {'kind': 'text', 'text': text})


def _handle_codex_hook(
    payload: dict,
    events_file: str | None,
    osc_target: str | None,
    session_file: str | None,
) -> None:
    if payload.get('type') != 'agent-turn-complete':
        return
    _update_native_session_id(session_file, payload.get('thread-id'))
    _emit_osc7501(format_osc7501(_STATE_IDLE, app=_HARNESS_CODEX), osc_target)
    text = payload.get('last-assistant-message')
    if isinstance(text, str) and text:
        _append_event(events_file, {'kind': 'text', 'text': text})


def _extract_agy_tool_name(payload: dict) -> str | None:
    tool_call = payload.get('toolCall')
    tool = tool_call.get('name') if isinstance(tool_call, dict) else None
    return str(tool) if tool else None


def _read_agy_full_line(transcript: Path, index: int, fallback: dict) -> dict:
    full_path = transcript.with_name('transcript_full.jsonl')
    if not full_path.is_file():
        return fallback
    with contextlib.suppress(OSError, UnicodeError, ValueError):
        lines = full_path.read_text(encoding='utf-8').splitlines()
        if 0 <= index < len(lines):
            loaded = json.loads(lines[index])
            if isinstance(loaded, dict):
                return loaded
    return fallback


def _inspect_agy_entry(path: Path, index: int, raw: str) -> tuple[bool, str | None]:
    if not raw:
        return False, None
    try:
        entry = json.loads(raw)
    except ValueError:
        return False, None
    if not isinstance(entry, dict):
        return False, None
    if entry.get('type') == 'USER_INPUT':
        return True, None
    if entry.get('type') != 'PLANNER_RESPONSE' or entry.get('tool_calls'):
        return False, None
    truncated = entry.get('truncated_fields')
    if isinstance(truncated, list) and 'content' in truncated:
        entry = _read_agy_full_line(path, index, entry)
    content = entry.get('content')
    return (True, content) if isinstance(content, str) and content else (False, None)


def _agy_reply_from_transcript(transcript_path: object) -> str | None:
    if not isinstance(transcript_path, str) or not transcript_path:
        return None
    path = Path(transcript_path)
    if not path.is_file():
        return None
    try:
        lines = path.read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeError):
        return None
    for index in range(len(lines) - 1, -1, -1):
        stop, reply = _inspect_agy_entry(path, index, lines[index].strip())
        if stop:
            return reply
    return None


def _handle_antigravity_hook(
    payload: dict,
    events_file: str | None,
    osc_target: str | None,
    session_file: str | None,
) -> str:
    conv_id = (
        payload.get('conversationId')
        or payload.get('conversation_id')
        or payload.get('session_id')
    )
    _update_native_session_id(session_file, conv_id)
    kind = payload.get('hookEventName') or payload.get('hook_event_name')
    if kind == 'SessionStart':
        _emit_osc7501(format_osc7501(_STATE_IDLE, app=_HARNESS_ANTIGRAVITY), osc_target)
        _append_event(events_file, {'kind': 'ready', 'session_id': conv_id})
    elif kind in ('PreInvocation', 'PostToolUse'):
        _emit_osc7501(format_osc7501(_STATE_WORKING, app=_HARNESS_ANTIGRAVITY), osc_target)
    elif kind == 'PreToolUse':
        _emit_osc7501(
            format_osc7501(
                _STATE_WORKING,
                app=_HARNESS_ANTIGRAVITY,
                title=_extract_agy_tool_name(payload),
            ),
            osc_target,
        )
        return '{"decision": "ask"}'
    elif kind == 'Stop':
        _emit_osc7501(format_osc7501(_STATE_IDLE, app=_HARNESS_ANTIGRAVITY), osc_target)
        text = (
            payload.get('lastAssistantMessage')
            or payload.get('last_assistant_message')
            or _agy_reply_from_transcript(payload.get('transcriptPath'))
        )
        if isinstance(text, str) and text:
            _append_event(events_file, {'kind': 'text', 'text': text})
        maybe_signal_compaction(payload, conv_id, events_file, _append_event)
        return '{"decision": "allow"}'
    return '{}'


def _parse_hook_payload(raw: str) -> dict | None:
    if not raw.strip():
        return None
    try:
        payload = json.loads(raw)
    except ValueError:
        return None
    return payload if isinstance(payload, dict) else None


def _run_internal_hook(harness: str, extra: list[str]) -> None:
    raw = extra[-1] if extra else sys.stdin.read()
    payload = _parse_hook_payload(raw)
    if payload is None:
        if harness == _HARNESS_ANTIGRAVITY:
            print('{}')
        return
    events_file = os.environ.get('FACTORY_HERDR_EVENTS_FILE') or None
    session_file = os.environ.get('FACTORY_HERDR_SESSION_FILE') or None
    osc_target = os.environ.get('FACTORY_HERDR_OSC_TARGET') or _resolve_osc_target(os.environ)
    if harness in ('claude', _HARNESS_ANTIGRAVITY) and osc_target == 'stdout' and (
            harness == _HARNESS_ANTIGRAVITY or os.environ.get('CLAUDECODE')):
        osc_target = 'tty'
    if harness == 'claude':
        _handle_claude_hook(payload, events_file, osc_target, session_file)
    elif harness == _HARNESS_CODEX:
        _handle_codex_hook(payload, events_file, osc_target, session_file)
    elif harness == _HARNESS_ANTIGRAVITY:
        print(_handle_antigravity_hook(payload, events_file, osc_target, session_file))


def _print_role_list(roles: list[dict], *, as_json: bool) -> None:
    if as_json:
        print(json.dumps(roles, indent=2))
        return
    if not roles:
        print('No roles found.')
        return
    for role in roles:
        harness = role['agent_type'] or '-'
        model = role['model'] or '-'
        desc = role['description'] or ''
        print(f"{role['name']}\t{harness}\t{model}\t{desc}")


def main(argv: list[str] | None = None) -> int:
    args_list = sys.argv[1:] if argv is None else list(argv)
    if args_list[:2] and args_list[0] == '--internal-hook':
        _run_internal_hook(args_list[1], args_list[2:])
        return 0

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('role', nargs='?', help='Role folder name or path to role/agent.json')
    parser.add_argument('--list', action='store_true', help='List available role folders')
    parser.add_argument('--json', action='store_true', help='Print --list output as JSON')
    parser.add_argument('--workspace', type=Path, help='Factory workspace root')
    parser.add_argument('--cwd', type=Path, help='Override working directory for the agent')
    parser.add_argument('--auto-approve', action='store_true',
                        help='Enable native harness auto-approval flags')
    parser.add_argument('--events-file', help='Append structured JSONL events to this path')
    parser.add_argument('--resume', dest='resume_id', help='Session ID to resume')
    parser.add_argument('--prompt', help='Initial prompt text')
    parser.add_argument('--root', action='store_true', help='Launch root Foreman at depth 0')
    parsed = parser.parse_args(args_list)

    try:
        if parsed.list:
            workspace = Path(os.path.abspath(
                parsed.workspace or os.environ.get('FACTORY_WORKSPACE') or Path.cwd()
            ))
            roles = discover_roles(workspace, environment=os.environ)
            _print_role_list(roles, as_json=parsed.json)
            return 0
        if not parsed.role:
            parser.error('role is required unless --list is passed')
        return launch_role(
            parsed.role,
            workspace=parsed.workspace,
            cwd=parsed.cwd,
            auto_approve=parsed.auto_approve,
            events_file=parsed.events_file,
            resume_id=parsed.resume_id,
            prompt=parsed.prompt,
            root=parsed.root,
            environment=os.environ,
        )
    except FactoryError as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
