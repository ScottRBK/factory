"""End-to-end lifecycle tests for the Herdr runtime across fake-hc and real hc."""

from __future__ import annotations

import asyncio
import contextlib
import inspect
import json
import os
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

import fake_hc
from profile_support import COMMAND
from test_init import GH as INIT_GH
from test_init import install_grill_skill

from forgetful_factory.agents.adapters.herdr.client import HerdrClient, validate_herdr_target
from forgetful_factory.agents.adapters.herdr.launcher import herdr_role_launcher
from forgetful_factory.agents.adapters.herdr.supervision import close_pidfd, open_pidfd
from forgetful_factory.agents.adapters.herdr.terminal import HerdrForemanTerminal
from forgetful_factory.agents.model import AgentShellLifecycleDeadlines
from forgetful_factory.channels.adapters.terminal import TerminalChannel
from forgetful_factory.channels.model import ChatMessage, Delivery, DiscordSettings
from forgetful_factory.cli.bootstrap import build_watcher
from forgetful_factory.cli.deadlines import DeadlinePolicy
from forgetful_factory.configuration import load_configuration
from forgetful_factory.factory.adapters.toml_configuration import TomlConfigurationStore
from forgetful_factory.runtime.adapters.herdr import HerdrHost
from forgetful_factory.runtime.model import RuntimeSettings
from forgetful_factory.shared.watch_stop import watch_stop_scope

FAKE_HC_SCRIPT = Path(inspect.getsourcefile(fake_hc)).resolve()
REAL_HC = shutil.which('hc')

FAKE_HERDR_PI = r'''
elif name == 'pi' and '--extension' in args:
    import shutil as _shutil
    import subprocess as _sp
    import time as _time
    ext_path = next(
        args[i + 1] for i, item in enumerate(args)
        if item == '--extension' and args[i + 1].endswith('herdr-pi-events.mjs')
    )
    node = _shutil.which('node')
    assert node, 'node binary required for fake pi extension hook'
    log_path = os.environ.get('FAKE_PI_LOG')
    if log_path:
        with open(log_path, 'a', encoding='utf-8') as stream:
            stream.write(json.dumps({
                'kind': 'launch',
                'pid': os.getpid(),
                'cwd': os.getcwd(),
                'args': args,
                'workspace': os.environ.get('FACTORY_WORKSPACE'),
                'herdr_launch': os.environ.get('FACTORY_HERDR_LAUNCH'),
                'has_discord_token': 'DISCORD_BOT_TOKEN' in os.environ,
                'hc_terminal_id': os.environ.get('HC_TERMINAL_ID'),
            }) + '\n')
    driver = (
        'import { pathToFileURL } from "node:url";\n'
        'import { createInterface } from "node:readline";\n'
        f'const mod = await import(pathToFileURL({json.dumps(ext_path)}).href);\n'
        'const handlers = {};\n'
        'const api = { on(t, fn) { (handlers[t] ||= []).push(fn); } };\n'
        'await mod.default(api);\n'
        'const ctx = { sessionManager: { getSessionId: () => "pi-hook-sid" } };\n'
        'const emit = async (t, ev = {}) => {\n'
        '  for (const fn of handlers[t] || []) await fn(ev, ctx);\n'
        '};\n'
        'await emit("session_start");\n'
        'const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });\n'
        'for await (const line of rl) {\n'
        '  if (!line) continue;\n'
        '  const msg = JSON.parse(line);\n'
        '  if (msg.cmd === "exit") break;\n'
        '  await emit("agent_start");\n'
        '  if (msg.cmd === "error") {\n'
        '    await emit("agent_end", { messages: [{ role: "assistant", stopReason: "error",\n'
        '      errorMessage: msg.error }] });\n'
        '  } else {\n'
        '    await emit("message_update", {\n'
        '      assistantMessageEvent: { type: "text_end", content: msg.text },\n'
        '    });\n'
        '    await emit("agent_end", { messages: [{ role: "assistant", stopReason: "stop" }] });\n'
        '    await emit("agent_settled");\n'
        '  }\n'
        '}\n'
    )
    hook_proc = _sp.Popen(
        [node, '--input-type=module', '-e', driver],
        stdin=_sp.PIPE,
        text=True,
    )
    events_file = os.environ.get('FACTORY_HERDR_EVENTS_FILE')
    if events_file:
        deadline = _time.monotonic() + 5.0
        while _time.monotonic() < deadline:
            if Path(events_file).exists() and '"ready"' in Path(events_file).read_text():
                break
            _time.sleep(0.02)
    try:
        for raw in sys.stdin:
            text = raw.rstrip('\r\n')
            if log_path:
                with open(log_path, 'a', encoding='utf-8') as stream:
                    stream.write(json.dumps({'kind': 'input', 'text': text}) + '\n')
            if 'EXIT_FAKE' in text:
                break
            if 'TURN_ERROR:' in text:
                err = text.split('TURN_ERROR:', 1)[1]
                payload = {'cmd': 'error', 'error': err}
            elif text.startswith('REPLY:'):
                payload = {'cmd': 'reply', 'text': text.split(':', 1)[1]}
            elif 'Factory issue notification' in text:
                payload = {'cmd': 'reply', 'text': 'Received issue notification'}
            elif '[Discord]' in text:
                payload = {'cmd': 'reply', 'text': f'Ack: {text}'}
            else:
                payload = {'cmd': 'reply', 'text': f'Echo: {text}'}
            hook_proc.stdin.write(json.dumps(payload) + '\n')
            hook_proc.stdin.flush()
    finally:
        if hook_proc.stdin and not hook_proc.stdin.closed:
            hook_proc.stdin.write(json.dumps({'cmd': 'exit'}) + '\n')
            hook_proc.stdin.flush()
            hook_proc.stdin.close()
        hook_proc.wait(timeout=5)
    sys.exit(0)
'''

FLEET_FAKE_PI = '''#!/usr/bin/env python3
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

args = sys.argv[1:]
ext_path = next(
    args[i + 1] for i, item in enumerate(args)
    if item == '--extension' and args[i + 1].endswith('herdr-pi-events.mjs')
)
node = shutil.which('node')
assert node, 'node binary required'
role = os.environ.get('FACTORY_AGENT_ROLE', '')
tid = os.environ.get('HC_TERMINAL_ID', '')
log_path = os.environ['FLEET_LOG']
worktree = os.environ['FLEET_WORKTREE']


def record(event):
    with open(log_path, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps(event) + '\\n')


record({
    'kind': 'launch',
    'role': role,
    'harness': 'pi',
    'tid': tid,
    'cwd': os.getcwd(),
    'args': args,
    'depth': os.environ.get('FACTORY_AGENT_DEPTH'),
})

driver = (
    'import { pathToFileURL } from "node:url";\\n'
    'import { createInterface } from "node:readline";\\n'
    f'const mod = await import(pathToFileURL({json.dumps(ext_path)}).href);\\n'
    'const handlers = {};\\n'
    'const api = { on(t, fn) { (handlers[t] ||= []).push(fn); } };\\n'
    'await mod.default(api);\\n'
    'const ctx = { sessionManager: { getSessionId: () => "pi-fleet-sid" } };\\n'
    'const emit = async (t, ev = {}) => {\\n'
    '  for (const fn of handlers[t] || []) await fn(ev, ctx);\\n'
    '};\\n'
    'await emit("session_start");\\n'
    'const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });\\n'
    'for await (const line of rl) {\\n'
    '  if (!line) continue;\\n'
    '  const msg = JSON.parse(line);\\n'
    '  if (msg.cmd === "exit") break;\\n'
    '  if (msg.cmd === "start") { await emit("agent_start"); }\\n'
    '  if (msg.cmd === "text") {\\n'
    '    await emit("message_update", { assistantMessageEvent: { type: "text_end",\\n'
    '      content: msg.text } });\\n'
    '  }\\n'
    '  if (msg.cmd === "idle") {\\n'
    '    await emit("agent_end", { messages: [{ role: "assistant", stopReason: "stop" }] });\\n'
    '    await emit("agent_settled");\\n'
    '  }\\n'
    '  console.log("HOOK_ACK:" + msg.cmd);\\n'
    '}\\n'
)
hook = subprocess.Popen(
    [node, '--input-type=module', '-e', driver],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
)
events_file = os.environ.get('FACTORY_HERDR_EVENTS_FILE')
if events_file:
    deadline = time.monotonic() + 5.0
    while time.monotonic() < deadline:
        if Path(events_file).exists() and '"ready"' in Path(events_file).read_text():
            break
        time.sleep(0.02)


def emit_hook(cmd, **extra):
    hook.stdin.write(json.dumps({'cmd': cmd, **extra}) + '\\n')
    hook.stdin.flush()
    while True:
        ack = hook.stdout.readline()
        if not ack or ack.strip() == f'HOOK_ACK:{cmd}':
            break


def hc(*cmd_args):
    return subprocess.run(
        ['hc', *cmd_args],
        capture_output=True,
        text=True,
        check=True,
        timeout=20,
    ).stdout.strip()


foreman_tid = ''
try:
    for raw in sys.stdin:
        line = raw.rstrip('\\r\\n').strip()
        if not line:
            continue
        record({'kind': 'stdin', 'role': role, 'tid': tid, 'line': line})
        if 'EXIT_ROLE' in line:
            break

        if role == 'foreman':
            if 'START_FLEET' in line:
                emit_hook('start')
                launcher = os.environ['FACTORY_HERDR_LAUNCH']
                hc('run', '--bg', '--name', 'fo-1', '--', launcher, 'feature-owner')
                hc('wait', 'fo-1')
                hc('send', 'fo-1', f'Plan #42 in {worktree}. Report back with hc send {tid}')
                emit_hook('idle')
            elif 'QUESTION:' in line:
                emit_hook('start')
                hc(
                    'send', 'fo-1',
                    f'Clarification answer: use strict mode. Report back with hc send {tid}',
                )
                emit_hook('idle')
            elif 'FLEET_COMPLETE' in line:
                emit_hook('start')
                emit_hook('text', text='Fleet completed #42')
                emit_hook('idle')

        elif role == 'feature-owner':
            if 'Plan #42' in line:
                emit_hook('start')
                foreman_tid = line.split('hc send ')[1].split('<')[0].strip()
                launcher = os.environ['FACTORY_HERDR_LAUNCH']
                hc('run', '--bg', '--name', 'res-1', '--', launcher, 'research')
                hc('run', '--bg', '--name', 'impl-1', '--cwd', worktree, '--',
                   launcher, 'implementation', '--auto-approve')
                hc('run', '--bg', '--name', 'rev-1', '--cwd', worktree, '--',
                   launcher, 'review')
                for child in ('res-1', 'impl-1', 'rev-1'):
                    hc('wait', child)
                hc('send', 'res-1', f'Gather repo context. Report back with hc send {tid}')
                hc('wait', 'res-1')
                hc('send', 'impl-1', f'Implement change. Report back with hc send {tid}')
                hc('wait', 'impl-1')
                hc('send', 'rev-1', f'DO_BLOCK Report back with hc send {tid}')
                hc('wait', 'rev-1')
                rev_info = json.loads(hc('get', 'rev-1', '--json'))
                record({'kind': 'observed_status', 'terminal': 'rev-1',
                        'status': rev_info.get('status')})
                hc('send', '--force', 'rev-1', f'ALLOW_REVIEW Report back with hc send {tid}')
                hc('wait', 'rev-1')
                hc('send', 'res-1', 'EXIT_ROLE')
                hc('wait', 'res-1')
                res_info = json.loads(hc('get', 'res-1', '--json'))
                record({'kind': 'observed_done', 'terminal': 'res-1',
                        'state': res_info.get('state'), 'status': res_info.get('status')})
                hc('rm', 'res-1')
                hc('send', foreman_tid, 'QUESTION: strict mode?')
                emit_hook('idle')
            elif 'Clarification answer' in line:
                emit_hook('start')
                if not foreman_tid:
                    foreman_tid = line.split('hc send ')[1].split('<')[0].strip()
                for worker in ('impl-1', 'rev-1'):
                    hc('kill', worker)
                    hc('rm', worker)
                listed = json.loads(hc('ls', '--all', '--json')).get('terminals', [])
                remaining = [t.get('name') for t in listed]
                record({'kind': 'after_cleanup_ls', 'names': remaining})
                hc('send', foreman_tid, 'FLEET_COMPLETE')
                emit_hook('idle')

        elif role == 'research':
            if 'Gather repo context' in line:
                emit_hook('start')
                parent_tid = line.split('hc send ')[1].split('<')[0].strip()
                hc('send', parent_tid, 'Research context ready')
                emit_hook('idle')
finally:
    if hook.stdin and not hook.stdin.closed:
        hook.stdin.write(json.dumps({'cmd': 'exit'}) + '\\n')
        hook.stdin.flush()
        hook.stdin.close()
    hook.wait(timeout=5)
'''

FLEET_FAKE_CODEX = '''#!/usr/bin/env python3
import json
import os
import subprocess
import sys

args = sys.argv[1:]
notify_arg = next(a for a in args if a.startswith('notify='))
notify_cmd = json.loads(notify_arg.split('=', 1)[1])
log_path = os.environ['FLEET_LOG']
with open(log_path, 'a', encoding='utf-8') as stream:
    stream.write(json.dumps({
        'kind': 'launch',
        'role': os.environ.get('FACTORY_AGENT_ROLE'),
        'harness': 'codex',
        'tid': os.environ.get('HC_TERMINAL_ID'),
        'cwd': os.getcwd(),
        'args': args,
    }) + '\\n')

for raw in sys.stdin:
    line = raw.rstrip('\\r\\n').strip()
    if not line:
        continue
    with open(log_path, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({
            'kind': 'stdin', 'role': os.environ.get('FACTORY_AGENT_ROLE'), 'line': line,
        }) + '\\n')
    if 'EXIT_ROLE' in line:
        break
    if 'Implement change' in line:
        parent_tid = line.split('hc send ')[1].split('<')[0].strip()
        subprocess.run([*notify_cmd, json.dumps({
            'type': 'agent-turn-complete',
            'thread-id': 'codex-fleet-1',
            'last-assistant-message': 'Implementation done',
        })], check=True)
        subprocess.run(['hc', 'send', parent_tid, 'Implementation done'], check=True)
'''

FLEET_FAKE_CLAUDE = '''#!/usr/bin/env python3
import json
import os
import subprocess
import sys
from pathlib import Path

args = sys.argv[1:]
settings_path = Path(args[args.index('--settings') + 1])
settings = json.loads(settings_path.read_text(encoding='utf-8'))
log_path = os.environ['FLEET_LOG']
with open(log_path, 'a', encoding='utf-8') as stream:
    stream.write(json.dumps({
        'kind': 'launch',
        'role': os.environ.get('FACTORY_AGENT_ROLE'),
        'harness': 'claude_code',
        'tid': os.environ.get('HC_TERMINAL_ID'),
        'cwd': os.getcwd(),
        'args': args,
    }) + '\\n')


def fire(event_name, payload):
    cmd = settings['hooks'][event_name][0]['hooks'][0]['command']
    subprocess.run(cmd, shell=True, input=json.dumps(payload), text=True, check=True)


fire('SessionStart', {'hook_event_name': 'SessionStart', 'session_id': 'claude-fleet-1'})
for raw in sys.stdin:
    line = raw.rstrip('\\r\\n').strip()
    if not line:
        continue
    with open(log_path, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({
            'kind': 'stdin', 'role': os.environ.get('FACTORY_AGENT_ROLE'), 'line': line,
        }) + '\\n')
    if 'EXIT_ROLE' in line:
        break
    fire('UserPromptSubmit', {
        'hook_event_name': 'UserPromptSubmit',
        'session_id': 'claude-fleet-1',
    })
    if 'DO_BLOCK' in line:
        fire('Notification', {
            'hook_event_name': 'Notification',
            'session_id': 'claude-fleet-1',
            'notification_type': 'permission_prompt',
            'message': 'Approve review inspection?',
        })
        continue
    if 'ALLOW_REVIEW' in line:
        parent_tid = line.split('hc send ')[1].split('<')[0].strip()
        fire('PreToolUse', {'hook_event_name': 'PreToolUse', 'session_id': 'claude-fleet-1',
                            'tool_name': 'Read'})
        fire('Stop', {'hook_event_name': 'Stop', 'session_id': 'claude-fleet-1',
                      'last_assistant_message': 'Review complete'})
        subprocess.run(['hc', 'send', parent_tid, 'Review passed'], check=True)
'''


def _write_executable(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding='utf-8')
    path.chmod(0o755)
    return path


def _write_hc_shim(directory: Path) -> Path:
    shim = directory / 'hc'
    shim.write_text(
        f'#!{sys.executable}\n'
        'import os, sys\n'
        f'os.execv({sys.executable!r}, [{sys.executable!r}, "-u", {str(FAKE_HC_SCRIPT)!r}, '
        '*sys.argv[1:]])\n',
        encoding='utf-8',
    )
    shim.chmod(0o755)
    return shim


class _FakeChatChannel:
    """Thread-safe `ChatChannel` test double capturing posts, marks, and inbound messages."""

    name = 'Discord'

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._changed = threading.Event()
        self.calls: list[tuple] = []
        self._inbox: list[ChatMessage] = []

    def start(self) -> None:
        self._record(('start',))

    def online(self) -> None:
        self._record(('online',))

    def post(self, text: str) -> None:
        self._record(('post', text))

    def receive(self) -> list[ChatMessage]:
        with self._lock:
            messages, self._inbox = self._inbox, []
        return messages

    def mark(self, message_id: str, delivery: Delivery) -> None:
        self._record(('mark', message_id, delivery))

    def close(self, reason: str) -> None:
        self._record(('close', reason))

    def enqueue(self, message: ChatMessage) -> None:
        with self._lock:
            self._inbox.append(message)

    def _record(self, entry: tuple) -> None:
        with self._lock:
            self.calls.append(entry)
            self._changed.set()

    def snapshot(self) -> list[tuple]:
        with self._lock:
            return list(self.calls)

    def wait_for(self, predicate, *, timeout: float = 10.0) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self._lock:
                calls = list(self.calls)
                self._changed.clear()
            if predicate(calls):
                return
            remaining = deadline - time.monotonic()
            if remaining > 0:
                self._changed.wait(timeout=min(remaining, 0.1))
        raise AssertionError(f'Timed out waiting for chat calls; saw: {self.snapshot()}')


class HerdrFakeHcFixture(unittest.TestCase):
    """Isolated temp workspace, fake GitHub/Forgetful/Pi binaries, and fake_hc daemon."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.runtime_dir = self.root / 'xdg-runtime'
        self.state_dir = self.root / 'xdg-state'
        self.config_dir = self.root / 'xdg-config'
        for folder in (self.runtime_dir, self.state_dir, self.config_dir):
            folder.mkdir(mode=0o700)
        self.pi_home = self.root / 'pi-home'
        self.pi_home.mkdir()
        self.grill_skill = install_grill_skill(self.root)
        self.session = f'herdr-lifecycle-{uuid.uuid4().hex[:10]}'

        _write_hc_shim(self.bin)
        pi_code = COMMAND.replace(
            "elif name == 'pi' and args == ['mcp', 'list', '--json']:",
            FAKE_HERDR_PI + "\nelif name == 'pi' and args == ['mcp', 'list', '--json']:",
        )
        _write_executable(self.bin / 'pi', pi_code)
        _write_executable(self.bin / 'forgetful', COMMAND)
        _write_executable(self.bin / 'gh', INIT_GH.replace(
            "    if endpoint.endswith('/labels'):",
            "    if endpoint.endswith('/comments') and '/issues/' in endpoint:\n"
            "        source_key = '/'.join(endpoint.split('/')[1:3])\n"
            "        print(json.dumps([state.get('comments', {}).get(source_key, [])]))\n"
            "        sys.exit(0)\n"
            "    if endpoint.endswith('/issues'):\n"
            "        source_key = '/'.join(endpoint.split('/')[1:3])\n"
            "        print(json.dumps([state.get('sources', {}).get(source_key, [[]])[0]]))\n"
            "        sys.exit(0)\n"
            "    if endpoint.endswith('/labels'):",
        ))
        self.gh_state = self.root / 'gh-state.json'
        self.gh_state.write_text('{}', encoding='utf-8')
        self.pi_log = self.root / 'pi-events.jsonl'
        self.env = dict(os.environ)
        for key in (
            'HC_SOCKET', 'HC_TERMINAL_ID', 'PI_AGENT_SHELL_CHILD', 'PI_AGENT_SHELL_DEPTH',
            'PI_AGENT_SHELL_MAX_DEPTH', 'FACTORY_AGENT_DEPTH', 'FACTORY_AGENT_ROLE',
            'FACTORY_AGENT_CAN_DELEGATE', 'DISCORD_BOT_TOKEN',
        ):
            self.env.pop(key, None)
        self.env.update({
            'PATH': os.pathsep.join((str(self.bin), os.environ.get('PATH', ''))),
            'HOME': str(self.root),
            'XDG_RUNTIME_DIR': str(self.runtime_dir),
            'XDG_STATE_HOME': str(self.state_dir),
            'XDG_CONFIG_HOME': str(self.config_dir),
            'HC_SESSION': self.session,
            'GH_STATE': str(self.gh_state),
            'PI_CODING_AGENT_DIR': str(self.pi_home),
            'FAKE_PI_LOG': str(self.pi_log),
            'PLANNING_STATE': str(self.root / 'plans.json'),
        })
        self.control = fake_hc.FakeHcControl(self.session, self.runtime_dir)
        self.addCleanup(self.control.stop_server)

    def create_git_repo(self, name: str = 'app') -> Path:
        repo = self.workspace / name
        repo.mkdir(parents=True, exist_ok=True)
        subprocess.run(['git', 'init', '-b', 'main', str(repo)], check=True, capture_output=True)
        subprocess.run(
            ['git', '-C', str(repo), 'remote', 'add', 'origin', 'git@github.com:team/app.git'],
            check=True, capture_output=True,
        )
        subprocess.run(
            [
                'git', '-C', str(repo), '-c', 'user.name=Fixture',
                '-c', 'user.email=fixture@example.invalid',
                'commit', '--allow-empty', '-qm', 'fixture',
            ],
            check=True, capture_output=True,
        )
        return repo

    def cli(self, *args: str, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, '-m', 'forgetful_factory', *args],
            cwd=self.workspace,
            env=self.env,
            input=input_text,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def init_herdr(self, repo: Path) -> None:
        result = self.cli(
            'init',
            '--workspace', str(self.workspace),
            '--repo', str(repo),
            '--label', 'factory',
            '--foreman-model', 'provider/model',
            '--foreman-effort', 'high',
            '--forgetful-instance', 'local',
            '--forgetful-project', '12',
            '--share-pi-profile',
            '--planning-only',
            '--grill-me-skill', str(self.grill_skill),
            '--runtime', 'herdr',
            input_text='1\ny\n',
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def pi_records(self) -> list[dict]:  # NOSONAR(S5899)
        if not self.pi_log.exists():
            return []
        return [json.loads(line) for line in self.pi_log.read_text(encoding='utf-8').splitlines()]

    @staticmethod
    def _terminate_pid_gracefully(pid: int) -> None:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            return
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return
            time.sleep(0.05)

    def cleanup_owner_and_target(self) -> None:  # NOSONAR(S5899)
        owner_file = self.workspace / '.factory/runtime/foreman/owner.json'
        if not owner_file.is_file():
            return
        try:
            saved = json.loads(owner_file.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return
        status = self.cli('watch', '--workspace', str(self.workspace), '--status')
        if status.returncode == 0:
            pid = json.loads(status.stdout).get('owner_pid')
            if pid:
                self._terminate_pid_gracefully(pid)
        target = saved.get('target')
        if isinstance(target, dict) and isinstance(target.get('terminal_pid'), int):
            try:
                os.killpg(target['terminal_pid'], signal.SIGKILL)
            except OSError:
                pass


class HerdrPlainWatchDiscordLifecycleTests(HerdrFakeHcFixture):
    def _configure_runtime_and_discord(
        self, *, space: str | None, tab: str | None, ui_labels: bool, with_discord: bool,
    ):
        store = TomlConfigurationStore(self.workspace)
        loaded = load_configuration(self.workspace)
        discord = (
            DiscordSettings('123456789012345678', ('234567890123456789',))
            if with_discord else None
        )
        updated = type(loaded)(
            watcher_label=loaded.watcher_label,
            foreman_agent_file=loaded.foreman_agent_file,
            execution_enabled=loaded.execution_enabled,
            repository=loaded.repository,
            forgetful=loaded.forgetful,
            discord=discord,
            env_file=loaded.env_file,
            alert_after_failed_polls=loaded.alert_after_failed_polls,
            runtime=RuntimeSettings(
                kind='herdr', session=self.session, space=space, tab=tab, ui_labels=ui_labels,
            ),
        )
        (self.workspace / '.factory/factory.toml').unlink()
        store.save(updated)
        return load_configuration(self.workspace)

    def _run_watcher_until(self, watcher, config, predicate, *, timeout: float = 15.0) -> list[str]:
        reports: list[str] = []
        errors: list[tuple[str, BaseException | None]] = []
        stop_holder: list = []

        def runner() -> None:
            with watch_stop_scope() as stop:
                stop_holder.append(stop)
                try:
                    watcher.run(
                        config, self.workspace, 0.05, lambda: True,
                        reports.append, lambda msg, exc: errors.append((msg, exc)),
                    )
                except KeyboardInterrupt:
                    pass

        thread = threading.Thread(target=runner, daemon=True)
        thread.start()
        try:
            deadline = time.monotonic() + timeout
            while time.monotonic() < deadline:
                if not thread.is_alive() or predicate():
                    break
                time.sleep(0.03)
            self.assertTrue(
                predicate(), f'Watch predicate not satisfied; reports={reports} err={errors}',
            )
        finally:
            if stop_holder:
                stop_holder[0].requested = True
            thread.join(timeout=10.0)
            self.assertFalse(thread.is_alive(), 'Watcher thread did not stop cleanly')
        self.assertEqual(errors, [])
        return reports

    def test_plain_watch_discord_relay_labels_and_cleanup(self):
        # Arrange
        repo = self.create_git_repo()
        self.init_herdr(repo)
        config = self._configure_runtime_and_discord(
            space='custom-space', tab='ops-tab', ui_labels=True, with_discord=True,
        )
        self.gh_state.write_text(json.dumps({
            'sources': {'team/app': [[{
                'number': 11,
                'title': 'Herdr Discord issue',
                'body': 'Verify reply streaming',
                'state': 'open',
                'html_url': 'https://github.com/team/app/issues/11',
                'updated_at': '2026-01-01T00:00:00Z',
                'labels': [{'name': 'factory'}],
            }]]},
        }), encoding='utf-8')
        fake_chat = _FakeChatChannel()
        observed_labels: dict[str, str] = {}

        with patch.dict(os.environ, self.env, clear=True):
            watcher = build_watcher(
                sys.executable, config, self.workspace,
                deadlines=DeadlinePolicy(), chat_interval=0.05,
            )
            self.assertIsInstance(watcher.relay.terminal, HerdrForemanTerminal)
            watcher.relay.chat = fake_chat
            terminal = watcher.relay.terminal

            # Act: run plain watch, relay issue + Discord chat + turn error, then stop
            def _scenario_complete() -> bool:
                calls = fake_chat.snapshot()
                if ('post', 'Received issue notification') not in calls:
                    return False
                if not observed_labels and terminal.target is not None:
                    info = HerdrClient(
                        self.workspace, session=self.session, env=self.env,
                    ).get_terminal_sync(terminal.target.terminal_id)
                    observed_labels.update(info['labels'])
                    fake_chat.enqueue(ChatMessage('m1', 'Scott', 'status?'))
                    fake_chat.enqueue(ChatMessage('m2', 'Scott', 'TURN_ERROR:Model quota hit'))
                return (
                    ('post', 'Ack: [Discord] Scott: status?') in calls
                    and ('post', '⚠️ Model quota hit') in calls
                    and ('mark', 'm1', Delivery.SENT) in calls
                    and ('mark', 'm2', Delivery.SENT) in calls
                )

            self._run_watcher_until(watcher, config, _scenario_complete)
            terminal_id = None
            for req in self.control.requests():
                if req['method'] == 'terminal.kill':
                    terminal_id = req['params']['terminal']

        # Assert
        self.assertEqual(observed_labels, {
            'factory.workspace': str(self.workspace),
            'factory.role': 'foreman',
            'herdr.space': 'custom-space',
            'herdr.tab': 'ops-tab',
        })
        calls = fake_chat.snapshot()
        self.assertEqual(calls[0], ('start',))
        self.assertEqual(calls[1], ('online',))
        self.assertIn(('post', 'Received issue notification'), calls)
        self.assertIn(('post', 'Ack: [Discord] Scott: status?'), calls)
        self.assertIn(('post', '⚠️ Model quota hit'), calls)
        self.assertEqual(
            calls[-1], ('close', 'Watch was stopped with Ctrl-C or a stop signal.'),
        )
        self.assertIsNotNone(terminal_id)
        methods = [(r['method'], r['params'].get('terminal')) for r in self.control.requests()]
        self.assertIn(('terminal.kill', terminal_id), methods)
        self.assertIn(('terminal.rm', terminal_id), methods)
        self.assertIn('Herdr Discord issue', ' '.join(
            r['text'] for r in self.pi_records() if r.get('kind') == 'input'
        ))

    def test_plain_watch_ui_labels_false_omits_herdr_space_and_tab(self):
        # Arrange
        repo = self.create_git_repo()
        self.init_herdr(repo)
        config = self._configure_runtime_and_discord(
            space='ignored-space', tab='ignored-tab', ui_labels=False, with_discord=False,
        )
        observed_labels: dict[str, str] = {}

        with patch.dict(os.environ, self.env, clear=True):
            watcher = build_watcher(
                sys.executable, config, self.workspace, deadlines=DeadlinePolicy(),
            )
            terminal = watcher.relay.terminal
            self.assertIsInstance(terminal, HerdrForemanTerminal)

            def _ready_and_checked() -> bool:
                if terminal.target is None:
                    return False
                if not observed_labels:
                    info = HerdrClient(
                        self.workspace, session=self.session, env=self.env,
                    ).get_terminal_sync(terminal.target.terminal_id)
                    observed_labels.update(info['labels'])
                return bool(observed_labels)

            # Act
            self._run_watcher_until(watcher, config, _ready_and_checked)

        # Assert
        self.assertEqual(observed_labels, {
            'factory.workspace': str(self.workspace),
            'factory.role': 'foreman',
        })
        methods = [r['method'] for r in self.control.requests()]
        self.assertIn('terminal.kill', methods)
        self.assertIn('terminal.rm', methods)


class HerdrPersistentForemanLifecycleTests(HerdrFakeHcFixture):
    def test_persistent_foreman_attach_borrowed_watch_start_and_stop(self):
        # Arrange
        repo = self.create_git_repo()
        self.init_herdr(repo)
        self.addCleanup(self.cleanup_owner_and_target)

        # Act 1: launch persistent foreman via CLI and inspect status + attach
        started = self.cli('foreman', '--workspace', str(self.workspace))
        self.assertEqual(started.returncode, 0, started.stderr)
        status_proc = self.cli('watch', '--workspace', str(self.workspace), '--status')
        self.assertEqual(status_proc.returncode, 0, status_proc.stderr)
        status = json.loads(status_proc.stdout)
        target = validate_herdr_target(status['target'])
        attach_proc = self.cli('foreman', '--workspace', str(self.workspace), '--attach')

        # Assert 1: status and attach output
        self.assertEqual(status['source'], 'managed_owner')
        self.assertEqual(status['observation'], 'live')
        self.assertEqual(status['foreman'], 'ready')
        self.assertEqual(status['watcher'], 'stopped')
        self.assertEqual(status['setup'], 'complete')
        self.assertIn(f'hc attach {target.terminal_id}', started.stdout)
        self.assertEqual(attach_proc.returncode, 0, attach_proc.stderr)
        self.assertIn(f'hc attach {target.terminal_id}', attach_proc.stdout)
        self.assertEqual(
            HerdrHost(RuntimeSettings(kind='herdr')).how_to_attach(target.terminal_id),
            f'hc attach {target.terminal_id}',
        )

        # Act 2: start managed watcher (--owner-fd / BorrowedForemanTerminal) to deliver an issue
        self.gh_state.write_text(json.dumps({
            'sources': {'team/app': [[{
                'number': 22,
                'title': 'Borrowed delivery issue',
                'body': 'Verify owner-fd delivery',
                'state': 'open',
                'html_url': 'https://github.com/team/app/issues/22',
                'updated_at': '2026-01-01T00:00:00Z',
                'labels': [{'name': 'factory'}],
            }]]},
        }), encoding='utf-8')
        watch_start = self.cli(
            'watch', '--workspace', str(self.workspace),
            '--start', '--existing', '--interval', '0.1',
        )
        self.assertEqual(watch_start.returncode, 0, watch_start.stderr)
        self.assertEqual(json.loads(watch_start.stdout)['watcher'], 'running')

        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            inputs = [r['text'] for r in self.pi_records() if r.get('kind') == 'input']
            if any('Borrowed delivery issue' in text for text in inputs):
                break
            time.sleep(0.05)
        self.assertTrue(
            any('Borrowed delivery issue' in r.get('text', '')
                for r in self.pi_records() if r.get('kind') == 'input'),
            'Managed watcher did not deliver issue over --owner-fd',
        )

        # Act 3: stop managed watcher and verify Foreman stays alive with identical target
        watch_stop = self.cli('watch', '--workspace', str(self.workspace), '--stop')
        self.assertEqual(watch_stop.returncode, 0, watch_stop.stderr)
        stopped_reply = json.loads(watch_stop.stdout)
        after_stop = json.loads(
            self.cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )

        # Assert 3
        self.assertEqual(stopped_reply['foreman'], 'ready')
        self.assertEqual(stopped_reply['watcher'], 'stopped')
        self.assertEqual(after_stop['source'], 'managed_owner')
        self.assertEqual(after_stop['observation'], 'live')
        self.assertEqual(after_stop['foreman'], 'ready')
        self.assertEqual(after_stop['watcher'], 'stopped')
        self.assertEqual(after_stop['target'], target.to_dict())

        # Cleanly exit Foreman and verify owner settles as stopped
        owner_fd = open_pidfd(after_stop['owner_pid'])
        self.addCleanup(close_pidfd, owner_fd)
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        client.send_text_sync(target, 'PING_AFTER_WATCH_STOP')
        client.send_text_sync(target, 'EXIT_FAKE')
        self.assertTrue(select.select([owner_fd], [], [], 10.0)[0])
        final_status = json.loads(
            self.cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )
        self.assertEqual(final_status['observation'], 'saved')
        self.assertEqual(final_status['recorded_foreman'], 'stopped')
        self.assertNotIn('recovery', final_status)


class HerdrUncertaintyAndPidfdTests(HerdrFakeHcFixture):
    def test_sudden_death_without_hc_confirmation_latches_unknown_without_duplicate(self):
        # Arrange
        repo = self.create_git_repo()
        self.init_herdr(repo)
        self.addCleanup(self.cleanup_owner_and_target)
        started = self.cli('foreman', '--workspace', str(self.workspace))
        self.assertEqual(started.returncode, 0, started.stderr)
        live = json.loads(
            self.cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )
        owner_fd = open_pidfd(live['owner_pid'])
        self.addCleanup(close_pidfd, owner_fd)
        run_id = live['run_id']

        # Act: stop fake_hc server so terminal_pid dies suddenly while hc cannot confirm exit
        self.control.stop_server()
        self.assertTrue(select.select([owner_fd], [], [], 10.0)[0])
        status = json.loads(
            self.cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )
        dup_foreman = self.cli('foreman', '--workspace', str(self.workspace))
        dup_start = self.cli('watch', '--workspace', str(self.workspace), '--start', '--existing')
        dup_watch = self.cli('watch', '--workspace', str(self.workspace), '--new-only')

        # Assert: saved uncertain state with recovery guidance and zero duplicate launches
        self.assertEqual(status['source'], 'managed_owner')
        self.assertEqual(status['observation'], 'saved')
        self.assertEqual(status['foreman'], 'unknown')
        self.assertEqual(status['recorded_foreman'], 'unknown')
        self.assertEqual(status['run_id'], run_id)
        self.assertTrue(status.get('warning'))
        self.assertIn('Inspect the recorded terminal', status.get('recovery', ''))
        self.assertIn('Do not signal saved PIDs', status.get('recovery', ''))
        self.assertNotEqual(dup_foreman.returncode, 0)
        self.assertNotEqual(dup_start.returncode, 0)
        self.assertNotEqual(dup_watch.returncode, 0)
        launches = [r for r in self.pi_records() if r.get('kind') == 'launch']
        self.assertEqual(len(launches), 1)

    def test_recycled_terminal_identity_latches_unknown_and_preserves_foreign_terminal(self):
        # Arrange
        repo = self.create_git_repo()
        self.init_herdr(repo)
        self.addCleanup(self.cleanup_owner_and_target)
        self.assertEqual(self.cli('foreman', '--workspace', str(self.workspace)).returncode, 0)
        live = json.loads(
            self.cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )
        target = validate_herdr_target(live['target'])
        owner_fd = open_pidfd(live['owner_pid'])
        self.addCleanup(close_pidfd, owner_fd)
        self.control.clear_requests()

        # Act: recycle terminal identity so created_ms no longer matches
        self.control.recycle_terminal(target.terminal_id, created_ms=target.created_ms + 999)
        self.assertTrue(select.select([owner_fd], [], [], 10.0)[0])
        status = json.loads(
            self.cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )
        dup_foreman = self.cli('foreman', '--workspace', str(self.workspace))

        # Assert: owner latches unknown, preserves foreign terminal, never auto-spawns
        self.assertEqual(status['observation'], 'saved')
        self.assertEqual(status['recorded_foreman'], 'unknown')
        self.assertIn('Inspect the recorded terminal', status.get('recovery', ''))
        self.assertNotEqual(dup_foreman.returncode, 0)
        os.kill(target.terminal_pid, 0)
        methods = [r['method'] for r in self.control.requests()]
        self.assertNotIn('terminal.kill', methods)
        self.assertNotIn('terminal.rm', methods)
        self.assertNotIn('terminal.run', methods)


@unittest.skipIf(REAL_HC is None, 'hc executable not found on PATH')
class RealHcFullFleetCoordinationTests(unittest.TestCase):
    """Live isolated real-hc multi-agent fleet validation (zero model API calls)."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.worktree = self.root / 'worktree'
        self.worktree.mkdir()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.run_dir = self.root / 'xdg-runtime'
        self.state_dir = self.root / 'xdg-state'
        self.config_dir = self.root / 'xdg-config'
        for folder in (self.run_dir, self.state_dir, self.config_dir):
            folder.mkdir(mode=0o700)
        self.session = f'factory-fleet-{uuid.uuid4().hex[:12]}'
        self.fleet_log = self.root / 'fleet.jsonl'

        _write_executable(self.bin / 'pi', FLEET_FAKE_PI)
        _write_executable(self.bin / 'codex', FLEET_FAKE_CODEX)
        _write_executable(self.bin / 'claude', FLEET_FAKE_CLAUDE)
        self.launcher = herdr_role_launcher(self.workspace, sys.executable)

        self.env = {
            key: value for key, value in os.environ.items()
            if key not in (
                'HC_SOCKET', 'HC_TERMINAL_ID', 'FACTORY_AGENT_DEPTH', 'FACTORY_AGENT_ROLE',
                'FACTORY_AGENT_CAN_DELEGATE',
            )
        }
        self.env.update({
            'PATH': os.pathsep.join((str(self.bin), str(Path(REAL_HC).parent),
                                     os.environ.get('PATH', ''))),
            'HC_SESSION': self.session,
            'XDG_RUNTIME_DIR': str(self.run_dir),
            'XDG_STATE_HOME': str(self.state_dir),
            'XDG_CONFIG_HOME': str(self.config_dir),
            'FACTORY_WORKSPACE': str(self.workspace),
            'FACTORY_HERDR_LAUNCH': str(self.launcher),
            'FLEET_LOG': str(self.fleet_log),
            'FLEET_WORKTREE': str(self.worktree),
        })
        self.addCleanup(self._stop_isolated_hc)
        subprocess.run([REAL_HC, 'server', 'start'], env=self.env, check=True,
                       capture_output=True, timeout=15)

    def _stop_isolated_hc(self) -> None:
        subprocess.run(
            [REAL_HC, 'server', 'stop'],
            env=self.env,
            capture_output=True,
            timeout=15,
            check=False,
        )

    def _write_fleet_roles(self) -> None:
        roles = {
            'foreman': {'agent_type': 'pi', 'model': 'provider/model', 'effort': 'high',
                        'cwd': '.'},
            'feature-owner': {'agent_type': 'pi', 'model': 'provider/model', 'effort': 'high',
                              'cwd': '.'},
            'research': {'agent_type': 'pi', 'model': 'provider/model', 'effort': 'medium',
                         'cwd': '.'},
            'implementation': {'agent_type': 'codex', 'model': 'gpt-5.4', 'effort': 'high'},
            'review': {'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5',
                       'effort': 'medium'},
        }
        for name, config in roles.items():
            role_dir = self.workspace / '.factory/agents' / name
            (role_dir / 'skills' / name).mkdir(parents=True, exist_ok=True)
            (role_dir / 'AGENTS.md').write_text(f'# {name}\nRole guidance.\n', encoding='utf-8')
            (role_dir / 'skills' / name / 'SKILL.md').write_text(
                f'---\nname: {name}\ndescription: {name} skill\n---\n', encoding='utf-8',
            )
            (role_dir / 'agent.json').write_text(json.dumps(config), encoding='utf-8')

    def _fleet_events(self) -> list[dict]:
        if not self.fleet_log.exists():
            return []
        return [
            json.loads(line) for line in self.fleet_log.read_text(encoding='utf-8').splitlines()
        ]

    def test_live_real_hc_fleet_coordination_and_two_round_steering(self):
        # Arrange
        self._write_fleet_roles()
        host = HerdrHost(RuntimeSettings(
            kind='herdr', session=self.session, space='fleet-space', tab='fleet-tab',
        ))
        terminal = HerdrForemanTerminal(
            self.workspace,
            sys.executable,
            environment=self.env,
            cwd=str(self.workspace / '.factory/agents/foreman'),
            deadlines=AgentShellLifecycleDeadlines(),
            host=host,
            channel=TerminalChannel(host),
            replies=True,
        )
        self.addCleanup(terminal.close)

        hc_events: list[dict] = []
        sub_state: dict[str, object] = {}
        sub_ready = threading.Event()

        def _collect_hc_events() -> None:
            async def _watch_events() -> None:
                loop = asyncio.get_running_loop()
                sub_state['loop'] = loop
                async with HerdrClient(
                    self.workspace, session=self.session, hc_executable=REAL_HC, env=self.env,
                ) as ev_client:
                    async def _drain() -> None:
                        async with contextlib.aclosing(ev_client.subscribe_events()) as stream:
                            async for event in stream:
                                hc_events.append(event)

                    task = asyncio.create_task(_drain())
                    sub_state['task'] = task
                    await asyncio.sleep(0.15)
                    sub_ready.set()
                    with contextlib.suppress(asyncio.CancelledError):
                        await task

            asyncio.run(_watch_events())

        ev_thread = threading.Thread(target=_collect_hc_events, daemon=True)
        ev_thread.start()
        self.assertTrue(sub_ready.wait(timeout=5.0), 'Event subscriber did not start')
        self.addCleanup(lambda: (
            sub_state['loop'].call_soon_threadsafe(sub_state['task'].cancel)
            if 'loop' in sub_state and 'task' in sub_state
            and not sub_state['loop'].is_closed() else None,
            ev_thread.join(timeout=5),
        ))

        # Act
        terminal.start()
        assert terminal.target is not None
        foreman_tid = terminal.target.terminal_id
        terminal.send('START_FLEET')

        replies = []
        deadline = time.monotonic() + 25.0
        while time.monotonic() < deadline:
            replies.extend(terminal.wait(0.2))
            if any(reply.text == 'Fleet completed #42' for reply in replies):
                break

        ls_proc = subprocess.run(
            [REAL_HC, 'ls', '--all', '--json'],
            env=self.env,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        )
        live_after = json.loads(ls_proc.stdout).get('terminals', [])
        foreman_info = json.loads(subprocess.run(
            [REAL_HC, 'get', foreman_tid, '--json'],
            env=self.env,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        ).stdout)
        subprocess.run([REAL_HC, 'kill', 'fo-1'], env=self.env, capture_output=True, check=False)
        subprocess.run([REAL_HC, 'rm', 'fo-1'], env=self.env, capture_output=True, check=False)
        terminal.close()
        sub_state['loop'].call_soon_threadsafe(sub_state['task'].cancel)
        ev_thread.join(timeout=5)
        osc_states = {
            ev.get('data', {}).get('status', {}).get('state')
            for ev in hc_events
            if ev.get('type') == 'status' and isinstance(ev.get('data', {}).get('status'), dict)
        }

        # Assert
        events = self._fleet_events()
        launches = {e['role']: e for e in events if e.get('kind') == 'launch'}
        stdins = [e for e in events if e.get('kind') == 'stdin']

        self.assertEqual(foreman_info['labels'], {
            'factory.workspace': str(self.workspace),
            'factory.role': 'foreman',
            'herdr.space': 'fleet-space',
            'herdr.tab': 'fleet-tab',
        })
        self.assertTrue({'idle', 'working', 'blocked', 'done'}.issubset(osc_states),
                        f'Missing expected OSC 7501 states; observed={osc_states}')

        self.assertEqual(
            [r.text for r in replies if r.text],
            ['Fleet completed #42'],
            f'Missing expected completion reply; events={events}',
        )
        self.assertEqual(set(launches), {
            'foreman', 'feature-owner', 'research', 'implementation', 'review',
        })
        self.assertEqual(launches['implementation']['cwd'], str(self.worktree))
        self.assertIn(
            '--dangerously-bypass-approvals-and-sandbox',
            launches['implementation']['args'],
        )
        self.assertEqual(launches['review']['cwd'], str(self.worktree))
        self.assertNotIn('--dangerously-skip-permissions', launches['review']['args'])

        blocked = next(e for e in events if e.get('kind') == 'observed_status')
        self.assertEqual(blocked['status']['state'], 'blocked')
        done = next(e for e in events if e.get('kind') == 'observed_done')
        self.assertEqual(done['state'], 'finished')

        cleanup_ls = next(e for e in events if e.get('kind') == 'after_cleanup_ls')
        for worker in ('res-1', 'impl-1', 'rev-1'):
            self.assertNotIn(worker, cleanup_ls['names'])

        fo_entry = next(item for item in live_after if item.get('name') == 'fo-1')
        self.assertEqual(fo_entry['state'], 'live')
        self.assertEqual(fo_entry['parent'], foreman_tid)
        self.assertEqual(fo_entry['status'], 'idle')

        foreman_msgs = [e['line'] for e in stdins if e['role'] == 'foreman']
        fo_msgs = [e['line'] for e in stdins if e['role'] == 'feature-owner']
        self.assertTrue(
            any('<hc from=' in m and 'QUESTION: strict mode?' in m for m in foreman_msgs),
        )
        self.assertTrue(any('<hc from=' in m and 'FLEET_COMPLETE' in m for m in foreman_msgs))
        self.assertTrue(any('<hc from=' in m and 'Plan #42' in m for m in fo_msgs))
        self.assertTrue(any('<hc from=' in m and 'Clarification answer' in m for m in fo_msgs))
        self.assertTrue(any('<hc from=' in m and 'Research context ready' in m for m in fo_msgs))
        self.assertTrue(any('<hc from=' in m and 'Implementation done' in m for m in fo_msgs))
        self.assertTrue(any('<hc from=' in m and 'Review passed' in m for m in fo_msgs))


if __name__ == '__main__':
    unittest.main()
