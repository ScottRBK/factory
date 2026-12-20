"""Tests for Herdr role launcher, OSC 7501 hooks, native model catalog, and skill."""
import base64
import json
import os
import pty
import re
import select
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resources import resource_root

LAUNCHER_MODULE = 'forgetful_factory.agents.adapters.herdr.launcher'
CATALOG_MODULE = 'forgetful_factory.agents.adapters.herdr.model_catalog'
OSC_RE = re.compile(r'\x1b\]7501;([^\x1b\x07]+)\x1b\\')


def _parse_osc(output: str) -> list[dict[str, str]]:
    records = []
    for raw in OSC_RE.findall(output):
        fields = {}
        for part in raw.split(':'):
            key, _, value = part.partition('=')
            if key in ('title', 'msg'):
                fields[key] = base64.b64decode(value).decode('utf-8')
            else:
                fields[key] = value
        records.append(fields)
    return records


def _write_executable(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding='utf-8')
    path.chmod(0o755)
    return path


FAKE_CLI = r'''#!/usr/bin/env python3
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

name = Path(sys.argv[0]).name
args = sys.argv[1:]
log_path = os.environ.get('FAKE_CLI_LOG')
if log_path:
    extra = {}
    if name == 'opencode' and os.environ.get('OPENCODE_CONFIG_CONTENT'):
        try:
            oc_cfg = json.loads(os.environ['OPENCODE_CONFIG_CONTENT'])
            for item in oc_cfg.get('instructions', []):
                candidate = Path(item)
                if candidate.name == 'herdr-reporting.md' and candidate.is_file():
                    extra['herdr_reporting'] = candidate.read_text(encoding='utf-8')
                    extra['herdr_reporting_path'] = str(candidate)
                    extra['herdr_reporting_mode'] = oct(candidate.stat().st_mode & 0o777)
        except (OSError, ValueError, AttributeError, TypeError):
            pass
    if name == 'agy':
        for index, token in enumerate(args):
            if token == '--add-dir' and index + 1 < len(args):
                dir_path = Path(args[index + 1])
                candidate = dir_path / 'AGENTS.md'
                if dir_path.name.startswith('herdr-hooks-') and candidate.is_file():
                    extra['hook_agents_md'] = candidate.read_text(encoding='utf-8')
                    extra['hook_agents_md_mode'] = oct(candidate.stat().st_mode & 0o777)
    with open(log_path, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({
            'name': name,
            'args': args,
            'cwd': os.getcwd(),
            'env': dict(os.environ),
            **extra,
        }) + '\n')

if os.environ.get('FAKE_CLI_FAIL') == name:
    print(f'{name} failed intentionally', file=sys.stderr)
    sys.exit(int(os.environ.get('FAKE_CLI_EXIT_CODE', '2')))

if name == 'pi' and args == ['--no-approve', '--list-models']:
    print(os.environ.get(
        'FAKE_PI_MODELS',
        'provider  model  context  max-out  thinking  images\n'
        'anthropic  claude-sonnet-4-5  200000  8192  yes  yes\n'
        'openai-codex  gpt-5.4  128000  8192  yes  no',
    ))
    sys.exit(0)

if name == 'codex' and args == ['debug', 'models']:
    print(os.environ.get('FAKE_CODEX_MODELS', json.dumps({
        'models': [
            {'slug': 'gpt-5.4', 'visibility': 'list'},
            {'slug': 'internal-hidden', 'visibility': 'hidden'},
            {'slug': 'gpt-5.3-codex', 'visibility': 'list'},
        ],
    })))
    sys.exit(0)

if name == 'claude' and '--input-format' in args:
    payload = sys.stdin.readline()
    request = json.loads(payload)
    print(json.dumps({
        'type': 'control_response',
        'response': {
            'subtype': 'success',
            'request_id': request['request_id'],
            'response': {'models': [
                {'value': 'claude-sonnet-4-5'},
                {'value': 'claude-opus-4-6'},
            ]},
        },
    }))
    sys.exit(0)

if name == 'opencode' and args == ['models']:
    print(os.environ.get('FAKE_OPENCODE_MODELS', 'anthropic/claude-sonnet-4-5\nopenai/gpt-5\n'))
    sys.exit(0)

if name == 'agy' and args == ['models']:
    print(os.environ.get(
        'FAKE_AGY_MODELS',
        'gemini-3-pro-low\tGemini 3 Pro (Low)\n'
        'gemini-3-pro-high\tGemini 3 Pro (High)\n'
        'orchestrator\tOrchestrator\n',
    ))
    sys.exit(0)

# Interactive fake execution exercising generated hooks:
if name == 'pi' and '--extension' in args:
    ext = next(args[i + 1] for i, item in enumerate(args)
               if item == '--extension' and args[i + 1].endswith('herdr-pi-events.mjs'))
    if log_path:
        with open(log_path, 'a', encoding='utf-8') as stream:
            stream.write(json.dumps({'hook_dir_mode': oct(Path(ext).parent.stat().st_mode & 0o777)})
                         + '\n')
    node = shutil.which('node')
    assert node, 'node binary required for fake pi extension test'
    driver = (
        'import { appendFileSync } from "node:fs";\n'
        'import { pathToFileURL } from "node:url";\n'
        f'const mod = await import(pathToFileURL({json.dumps(ext)}).href);\n'
        'const handlers = {};\n'
        'const api = { on(t, fn) { (handlers[t] ||= []).push(fn); } };\n'
        'await mod.default(api);\n'
        'const ctx = { sessionManager: { getSessionId: () => "pi-native-1" } };\n'
        'const emit = async (t, ev = {}) => {\n'
        '  let last;\n'
        '  for (const fn of handlers[t] || []) {\n'
        '    const r = await fn(ev, ctx);\n'
        '    if (r !== undefined) last = r;\n'
        '  }\n'
        '  return last;\n'
        '};\n'
        'await emit("session_start");\n'
        'const before = await emit("before_agent_start", { systemPrompt: "BASE_SYSTEM_PROMPT" });\n'
        'if (process.env.FAKE_CLI_LOG) {\n'
        '  const assembled = before?.systemPrompt ?? "BASE_SYSTEM_PROMPT";\n'
        '  appendFileSync(process.env.FAKE_CLI_LOG,\n'
        '    JSON.stringify({ pi_system_prompt: assembled }) + "\\n");\n'
        '}\n'
        'await emit("agent_start");\n'
        'await emit("tool_execution_start", { toolName: "bash" });\n'
        'await emit("message_update", {\n'
        '  assistantMessageEvent: { type: "text_end", content: "Pi reply text" },\n'
        '});\n'
        'if (process.env.FAKE_PI_TURN_ERROR) {\n'
        '  await emit("agent_end", { messages: [{ role: "assistant", stopReason: "error",\n'
        '    errorMessage: "Model quota exceeded" }] });\n'
        '} else {\n'
        '  await emit("agent_end", { messages: [{ role: "assistant", stopReason: "stop" }] });\n'
        '  await emit("agent_settled");\n'
        '}\n'
    )
    subprocess.run([node, '--input-type=module', '-e', driver], check=True)
    sys.exit(0)

if name == 'claude' and '--settings' in args:
    settings_path = Path(args[args.index('--settings') + 1])
    settings = json.loads(settings_path.read_text(encoding='utf-8'))
    if log_path:
        with open(log_path, 'a', encoding='utf-8') as stream:
            stream.write(json.dumps({
                'hook_dir_mode': oct(settings_path.parent.stat().st_mode & 0o777),
            }) + '\n')
    events = [
        ('SessionStart', {'hook_event_name': 'SessionStart', 'session_id': 'claude-native-1'}),
        ('UserPromptSubmit', {'hook_event_name': 'UserPromptSubmit',
                              'session_id': 'claude-native-1'}),
        ('Notification', {'hook_event_name': 'Notification', 'session_id': 'claude-native-1',
                          'notification_type': 'permission_prompt',
                          'message': 'Allow bash tool?'}),
        ('PreToolUse', {'hook_event_name': 'PreToolUse', 'session_id': 'claude-native-1',
                        'tool_name': 'Read'}),
        ('Stop', {'hook_event_name': 'Stop', 'session_id': 'claude-native-1',
                  'last_assistant_message': 'Claude reply text'}),
    ]
    for event_name, payload in events:
        cmd = settings['hooks'][event_name][0]['hooks'][0]['command']
        subprocess.run(cmd, shell=True, input=json.dumps(payload), text=True, check=True)
    sys.exit(0)

if name == 'codex' and any(arg.startswith('notify=') for arg in args):
    notify_arg = next(arg for arg in args if arg.startswith('notify='))
    notify_cmd = json.loads(notify_arg.split('=', 1)[1])
    payload = {
        'type': 'agent-turn-complete',
        'thread-id': 'codex-thread-1',
        'last-assistant-message': 'Codex reply text',
    }
    subprocess.run([*notify_cmd, json.dumps(payload)], check=True)
    sys.exit(0)

if name == 'opencode' and os.environ.get('OPENCODE_CONFIG_CONTENT'):
    cfg = json.loads(os.environ['OPENCODE_CONFIG_CONTENT'])
    plugin_uri = cfg['plugin'][0]
    node = shutil.which('node')
    assert node, 'node binary required for fake opencode plugin test'
    driver = (
        f'const mod = await import({json.dumps(plugin_uri)});\n'
        'const plugin = await mod.default();\n'
        'const send = (type, properties) => plugin.event({ event: { type, properties } });\n'
        'await send("session.created", { info: { id: "oc-native-1" } });\n'
        'await send("message.updated", { info: { id: "msg-1", role: "assistant" } });\n'
        'await send("message.part.updated", { part: { id: "p-1", messageID: "msg-1",\n'
        '  sessionID: "oc-native-1", type: "text", text: "OpenCode reply", time: { end: 1 } } });\n'
        'await send("permission.asked", { title: "Run shell" });\n'
        'await send("session.idle", { sessionID: "oc-native-1" });\n'
        'if (process.env.FAKE_OPENCODE_ERROR) {\n'
        '  await send("session.error", { sessionID: "oc-native-1",\n'
        '    error: { message: "Provider failed" } });\n'
        '}\n'
    )
    subprocess.run([node, '--input-type=module', '-e', driver], check=True)
    sys.exit(0)
'''


class Osc7501Tests(unittest.TestCase):
    def test_format_osc7501_omits_empty_optionals_and_encodes_utf8_base64(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.launcher import format_osc7501

        # Act
        idle = format_osc7501('idle')
        working = format_osc7501('working', app='claude_code', title='Run tests',
                                  msg='Apply UTF-8 café?')
        blocked = format_osc7501('blocked', app='copilot_cli', kind='permission', msg='Allow?')
        kept = {name: format_osc7501('done', app=name)
                for name in ('pi', 'codex', 'opencode', 'antigravity', 'cursor', 'grok')}

        # Assert
        self.assertEqual(idle, '\x1b]7501;state=idle\x1b\\')
        expected_title = base64.b64encode(b'Run tests').decode('ascii')
        expected_msg = base64.b64encode('Apply UTF-8 café?'.encode()).decode('ascii')
        self.assertEqual(
            working,
            f'\x1b]7501;state=working:app=claude:title={expected_title}:msg={expected_msg}\x1b\\',
        )
        expected_allow = base64.b64encode(b'Allow?').decode('ascii')
        self.assertEqual(
            blocked,
            f'\x1b]7501;state=blocked:kind=permission:app=copilot:msg={expected_allow}\x1b\\',
        )
        for name, seq in kept.items():
            self.assertEqual(seq, f'\x1b]7501;state=done:app={name}\x1b\\')
        with self.assertRaises(FactoryError):
            format_osc7501('bogus')


class HerdrLauncherWrapperTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()

    def test_writes_private_executable_wrapper_and_guards_permissions(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.launcher import herdr_role_launcher

        folder = self.root / "it's quoted"
        folder.mkdir()
        wrapper_py = _write_executable(
            folder / 'python',
            f'#!/bin/sh\nexec {shlex.quote(sys.executable)} "$@"\n',
        )
        poison_cwd = self.root / 'poison-worktree'
        poison_cwd.mkdir()
        (poison_cwd / 'json.py').write_text('raise RuntimeError("cwd sys.path hijack")\n',
                                            encoding='utf-8')

        # Act
        launcher = herdr_role_launcher(self.workspace, str(wrapper_py))
        result = subprocess.run([str(launcher), '--list', '--workspace', str(self.workspace),
                                 '--json'], cwd=poison_cwd, capture_output=True, text=True,
                                timeout=30)

        # Assert
        self.assertEqual(launcher, self.workspace / '.factory/runtime/herdr/launch-role')
        self.assertIn(' -P -m ', launcher.read_text(encoding='utf-8'))
        self.assertEqual(stat.S_IMODE(launcher.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE(launcher.parent.stat().st_mode), 0o700)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [])

    def test_shared_directory_refused_and_symlink_replaced(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.launcher import herdr_role_launcher

        target = self.root / 'outside'
        target.write_text('keep', encoding='utf-8')
        runtime = self.workspace / '.factory/runtime/herdr'
        runtime.mkdir(parents=True, mode=0o755)
        runtime.chmod(0o755)

        # Act / Assert: shared directory refused
        with self.assertRaisesRegex(FactoryError, 'private owned directory'):
            herdr_role_launcher(self.workspace, sys.executable)

        # Arrange: private dir with symlink at target
        runtime.chmod(0o700)
        (runtime / 'launch-role').symlink_to(target)

        # Act
        launcher = herdr_role_launcher(self.workspace, sys.executable)

        # Assert
        self.assertEqual(target.read_text(encoding='utf-8'), 'keep')
        self.assertFalse(launcher.is_symlink())
        self.assertTrue(os.access(launcher, os.X_OK))


class HerdrRoleFixtures(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.agents = self.workspace / '.factory/agents'
        self.agents.mkdir(parents=True)
        self.bin_dir = self.root / 'bin'
        self.bin_dir.mkdir()
        for name in ('pi', 'claude', 'codex', 'opencode', 'agy'):
            _write_executable(self.bin_dir / name, FAKE_CLI)
        _write_executable(self.bin_dir / 'hc', '#!/bin/sh\nexit 1\n')
        self.tmp_dir = self.root / 'tmp'
        self.tmp_dir.mkdir()
        self.log = self.root / 'cli.jsonl'
        self.env = dict(os.environ)
        self.env['TMPDIR'] = str(self.tmp_dir)
        self.env['PATH'] = f'{self.bin_dir}{os.pathsep}{os.environ.get("PATH", "")}'
        self.env['FAKE_CLI_LOG'] = str(self.log)
        self.env['HC_SESSION'] = f'ff-launcher-unit-{os.getpid()}'
        self.env['HC_TERMINAL_ID'] = 't1'
        for var in ('FACTORY_AGENT_DEPTH', 'FACTORY_MAX_AGENT_DEPTH',
                    'FACTORY_AGENT_CAN_DELEGATE', 'FACTORY_DEFAULT_HARNESS',
                    'FACTORY_DEFAULT_MODEL', 'FACTORY_DEFAULT_EFFORT',
                    'FACTORY_WORKSPACE', 'FACTORY_HERDR_LAUNCH',
                    'FACTORY_HERDR_EVENTS_FILE', 'FACTORY_HERDR_OSC_TARGET',
                    'FACTORY_HERDR_SESSION_FILE', 'FACTORY_AGENT_SESSION_ID',
                    'FACTORY_HIDDEN_ENV', 'DISCORD_BOT_TOKEN', 'FORGETFUL_TOKEN',
                    'CLAUDECODE', 'OPENCODE_CONFIG_CONTENT', 'FACTORY_OPENCODE_BASE_CONFIG'):
            self.env.pop(var, None)

    def run_launcher(self, *args, env=None):
        run_env = self.env if env is None else env
        return subprocess.run(
            [sys.executable, '-m', LAUNCHER_MODULE, *args],
            cwd=self.workspace, env=run_env, capture_output=True, text=True, timeout=30,
        )

    def cli_events(self):  # NOSONAR(S5899)
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text(encoding='utf-8').splitlines()]


class RoleDiscoveryAndLaunchTests(HerdrRoleFixtures):
    def test_list_discovers_normalized_flat_and_folder_only_roles(self):
        # Arrange
        norm = self.agents / 'feature-owner'
        norm.mkdir()
        (norm / 'agent.json').write_text(json.dumps({
            'agent': {
                'name': 'feature-owner',
                'description': 'Own feature planning',
                'agent_type': 'pi',
                'model': 'anthropic/claude-sonnet-4-5',
                'effort': 'high',
                'cwd': '.',
                'resources': {'skills': ['./skills']},
            },
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        flat = self.agents / 'reviewer'
        flat.mkdir()
        (flat / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code',
            'model': 'claude-sonnet-4-5',
            'effort': 'medium',
        }), encoding='utf-8')
        (flat / 'AGENTS.md').write_text('# Reviewer\n\nReview pull requests carefully.\n',
                                        encoding='utf-8')
        custom = self.agents / 'custom-auditor'
        (custom / 'skills/audit').mkdir(parents=True)
        (custom / 'AGENTS.md').write_text('# Custom Auditor\n\nAudit dependencies and tests.\n',
                                          encoding='utf-8')
        (custom / 'skills/audit/SKILL.md').write_text('---\nname: audit\ndescription: Audit\n---\n',
                                                      encoding='utf-8')
        (self.agents / 'empty-ignored').mkdir()

        # Act
        without_defaults = self.run_launcher('--list', '--workspace', str(self.workspace), '--json')
        plain_list = self.run_launcher('--list', '--workspace', str(self.workspace))
        env_with_defaults = dict(self.env, FACTORY_DEFAULT_HARNESS='codex',
                                 FACTORY_DEFAULT_MODEL='gpt-5.4', FACTORY_DEFAULT_EFFORT='high')
        with_defaults = self.run_launcher('--list', '--workspace', str(self.workspace), '--json',
                                          env=env_with_defaults)

        # Assert
        self.assertEqual(without_defaults.returncode, 0, without_defaults.stderr)
        self.assertEqual(plain_list.returncode, 0, plain_list.stderr)
        self.assertIn('custom-auditor', plain_list.stdout)
        self.assertIn('feature-owner', plain_list.stdout)
        self.assertIn('reviewer', plain_list.stdout)
        roles = json.loads(without_defaults.stdout)
        self.assertEqual([r['name'] for r in roles],
                         ['custom-auditor', 'feature-owner', 'reviewer'])
        by_name = {r['name']: r for r in roles}
        self.assertEqual(by_name['custom-auditor'], {
            'name': 'custom-auditor',
            'description': 'Audit dependencies and tests.',
            'agent_type': None,
            'model': None,
            'effort': None,
            'directory': str(custom),
        })
        self.assertEqual(by_name['reviewer']['description'], 'Review pull requests carefully.')
        self.assertEqual(by_name['reviewer']['agent_type'], 'claude_code')
        self.assertEqual(by_name['feature-owner']['model'], 'anthropic/claude-sonnet-4-5')

        self.assertEqual(with_defaults.returncode, 0, with_defaults.stderr)
        with_def_by_name = {r['name']: r for r in json.loads(with_defaults.stdout)}
        self.assertEqual(with_def_by_name['custom-auditor']['agent_type'], 'codex')
        self.assertEqual(with_def_by_name['custom-auditor']['model'], 'gpt-5.4')
        self.assertEqual(with_def_by_name['custom-auditor']['effort'], 'high')

    def test_folder_only_role_inherits_defaults_or_fails_clearly_without_model(self):
        # Arrange
        custom = self.agents / 'folder-only'
        (custom / 'skills/check').mkdir(parents=True)
        (custom / 'AGENTS.md').write_text('# Folder Only\n\nRun checks.\n', encoding='utf-8')
        (custom / 'skills/check/SKILL.md').write_text('Check skill\n', encoding='utf-8')

        # Act: missing model fails cleanly
        missing = self.run_launcher('folder-only', '--workspace', str(self.workspace))

        # Assert
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn('model', missing.stderr.lower())
        self.assertNotIn('Traceback', missing.stderr)

        # Act: inheriting defaults succeeds (and avoids inheriting a sibling role's cwd)
        foreman_dir = self.agents / 'foreman'
        foreman_dir.mkdir()
        env = dict(self.env, FACTORY_DEFAULT_HARNESS='claude_code',
                   FACTORY_DEFAULT_MODEL='claude-sonnet-4-5', FACTORY_DEFAULT_EFFORT='medium')
        ok = subprocess.run(
            [sys.executable, '-m', LAUNCHER_MODULE, 'folder-only',
             '--workspace', str(self.workspace)],
            cwd=foreman_dir, env=env, capture_output=True, text=True, timeout=30,
        )

        # Assert
        self.assertEqual(ok.returncode, 0, ok.stderr)
        call = next(e for e in self.cli_events() if 'name' in e)
        self.assertEqual(call['name'], 'claude')
        self.assertEqual(call['cwd'], str(custom))
        self.assertIn('--model', call['args'])
        self.assertIn('claude-sonnet-4-5', call['args'])
        self.assertIn('--effort', call['args'])
        self.assertIn('medium', call['args'])

    def test_delegation_depth_enforced_and_root_foreman_exports_defaults(self):
        # Arrange
        foreman = self.agents / 'foreman'
        foreman.mkdir()
        (foreman / 'AGENTS.md').write_text('# Foreman\n\nCoordinate.\n', encoding='utf-8')
        (foreman / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi',
            'model': 'anthropic/claude-sonnet-4-5',
            'effort': 'high',
            'cwd': '.',
        }), encoding='utf-8')
        owner = self.agents / 'feature-owner'
        owner.mkdir()
        (owner / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi',
            'model': 'anthropic/claude-sonnet-4-5',
            'effort': 'high',
        }), encoding='utf-8')
        worker = self.agents / 'worker'
        worker.mkdir()
        (worker / 'AGENTS.md').write_text('# Worker\n\nExecute.\n', encoding='utf-8')

        # Act: root Foreman (depth unset -> 0), depth 0 -> 1, depth 1 -> 2, depth 2 -> refused
        root_res = self.run_launcher('foreman', '--workspace', str(self.workspace))
        d0_res = self.run_launcher('feature-owner', '--workspace', str(self.workspace),
                                   env=dict(self.env, FACTORY_AGENT_DEPTH='0'))
        d1_res = self.run_launcher('worker', '--workspace', str(self.workspace),
                                   env=dict(self.env, FACTORY_AGENT_DEPTH='1',
                                            FACTORY_DEFAULT_HARNESS='pi',
                                            FACTORY_DEFAULT_MODEL='anthropic/claude-sonnet-4-5'))
        d2_res = self.run_launcher('worker', '--workspace', str(self.workspace),
                                   env=dict(self.env, FACTORY_AGENT_DEPTH='2',
                                            FACTORY_DEFAULT_MODEL='anthropic/claude-sonnet-4-5'))

        # Assert
        self.assertEqual(root_res.returncode, 0, root_res.stderr)
        self.assertEqual(d0_res.returncode, 0, d0_res.stderr)
        self.assertEqual(d1_res.returncode, 0, d1_res.stderr)
        self.assertNotEqual(d2_res.returncode, 0)
        self.assertIn('depth', d2_res.stderr.lower())
        calls = [e for e in self.cli_events() if 'name' in e]
        self.assertEqual([c['env']['FACTORY_AGENT_DEPTH'] for c in calls], ['0', '1', '2'])
        self.assertEqual(calls[0]['env']['FACTORY_DEFAULT_HARNESS'], 'pi')
        self.assertEqual(calls[0]['env']['FACTORY_DEFAULT_MODEL'], 'anthropic/claude-sonnet-4-5')
        self.assertEqual(calls[0]['env']['FACTORY_DEFAULT_EFFORT'], 'high')

    def test_secret_stripping_scoped_env_and_resume_preservation(self):
        # Arrange
        (self.workspace / '.factory/factory.toml').write_text(
            '[discord]\nchannel_id = "123456789012345678"\n'
            'allowed_users = ["234567890123456789"]\n'
            'token_variable = "CUSTOM_DISCORD_SECRET"\n',
            encoding='utf-8',
        )
        role = self.agents / 'impl'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'codex',
            'model': 'gpt-5.4',
            'effort': 'xhigh',
            'can_delegate': False,
        }), encoding='utf-8')
        claude_role = self.agents / 'claude-owner'
        claude_role.mkdir()
        (claude_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code',
            'model': 'claude-sonnet-4-5',
        }), encoding='utf-8')
        env = dict(
            self.env,
            DISCORD_BOT_TOKEN='discord-secret',
            CUSTOM_DISCORD_SECRET='custom-discord-secret',
            FORGETFUL_TOKEN='forgetful-secret',
            CUSTOM_SECRET='custom-secret',
            OTHER_SECRET='other-secret',
            FACTORY_HIDDEN_ENV='CUSTOM_SECRET, OTHER_SECRET',
            FACTORY_HERDR_EVENTS_FILE=str(self.root / 'parent-events.jsonl'),
        )

        # Act: fresh codex launch records native thread-id (`codex-thread-1`), then resume maps it.
        fresh = self.run_launcher('impl', '--workspace', str(self.workspace), env=env)
        first_call = [e for e in self.cli_events() if 'name' in e][0]
        saved_sid = first_call['env']['FACTORY_AGENT_SESSION_ID']
        resumed = self.run_launcher(str(role / 'agent.json'), '--workspace', str(self.workspace),
                                    '--resume', saved_sid, env=env)
        blocked_delegate = self.run_launcher(
            'impl', '--workspace', str(self.workspace),
            env=dict(env, FACTORY_AGENT_DEPTH='1', FACTORY_AGENT_CAN_DELEGATE='0'),
        )
        claude_fresh = self.run_launcher('claude-owner', '--workspace', str(self.workspace))
        claude_call = [e for e in self.cli_events() if e.get('name') == 'claude'][-1]
        claude_sid = claude_call['env']['FACTORY_AGENT_SESSION_ID']
        claude_resumed = self.run_launcher(
            'claude-owner', '--workspace', str(self.workspace), '--resume', claude_sid,
        )

        # Assert
        self.assertEqual(fresh.returncode, 0, fresh.stderr)
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        self.assertNotEqual(blocked_delegate.returncode, 0)
        self.assertIn('can_delegate', blocked_delegate.stderr)
        self.assertEqual(claude_fresh.returncode, 0, claude_fresh.stderr)
        self.assertEqual(claude_resumed.returncode, 0, claude_resumed.stderr)

        calls = [e for e in self.cli_events() if 'name' in e]
        fresh_env = calls[0]['env']
        self.assertNotIn('DISCORD_BOT_TOKEN', fresh_env)
        self.assertNotIn('CUSTOM_DISCORD_SECRET', fresh_env)
        self.assertNotIn('FORGETFUL_TOKEN', fresh_env)
        self.assertNotIn('CUSTOM_SECRET', fresh_env)
        self.assertNotIn('OTHER_SECRET', fresh_env)
        self.assertNotIn('FACTORY_HERDR_EVENTS_FILE', fresh_env)
        self.assertEqual(fresh_env['FACTORY_WORKSPACE'], str(self.workspace))
        self.assertEqual(fresh_env['FACTORY_AGENT_ROLE'], 'impl')
        self.assertEqual(fresh_env['FACTORY_AGENT_CAN_DELEGATE'], '0')
        self.assertTrue(Path(fresh_env['FACTORY_HERDR_LAUNCH']).is_file())
        self.assertEqual(calls[1]['env']['FACTORY_AGENT_SESSION_ID'], saved_sid)
        self.assertIn('resume', calls[1]['args'])
        self.assertIn('codex-thread-1', calls[1]['args'])
        self.assertIn('--session-id', claude_call['args'])
        self.assertIn(claude_sid, claude_call['args'])
        claude_resume_call = [e for e in self.cli_events() if e.get('name') == 'claude'][-1]
        self.assertIn('--resume', claude_resume_call['args'])
        self.assertIn('claude-native-1', claude_resume_call['args'])

    def test_mismatched_harness_does_not_inherit_incompatible_default_model(self):
        # Arrange
        mixed = self.agents / 'mixed-codex'
        mixed.mkdir()
        (mixed / 'agent.json').write_text(json.dumps({'agent_type': 'codex'}), encoding='utf-8')
        env = dict(
            self.env,
            FACTORY_DEFAULT_HARNESS='pi',
            FACTORY_DEFAULT_MODEL='anthropic/claude-sonnet-4-5',
            FACTORY_DEFAULT_EFFORT='high',
        )

        # Act
        listing = self.run_launcher('--list', '--workspace', str(self.workspace), '--json', env=env)
        launched = self.run_launcher('mixed-codex', '--workspace', str(self.workspace), env=env)

        # Assert
        self.assertEqual(listing.returncode, 0, listing.stderr)
        by_name = {r['name']: r for r in json.loads(listing.stdout)}
        self.assertIsNone(by_name['mixed-codex']['model'])
        self.assertIsNone(by_name['mixed-codex']['effort'])
        self.assertNotEqual(launched.returncode, 0)
        self.assertIn('model', launched.stderr.lower())

    def test_worktree_cwd_preserves_role_agents_md_and_skills_across_harnesses(self):
        # Arrange
        worktree = self.root / 'repo-worktree'
        worktree.mkdir()
        harnesses = (
            ('pi', 'anthropic/claude-sonnet-4-5', 'high'),
            ('claude_code', 'claude-sonnet-4-5', 'medium'),
            ('codex', 'gpt-5.4', 'xhigh'),
            ('opencode', 'anthropic/claude-sonnet-4-5', None),
            ('antigravity', 'gemini-3-pro', 'high'),
        )
        for harness, model, effort in harnesses:
            role_dir = self.agents / f'worker-{harness}'
            (role_dir / 'skills/tdd').mkdir(parents=True)
            (role_dir / 'AGENTS.md').write_text(f'# {harness}\n\nFollow {harness} rules.\n',
                                                encoding='utf-8')
            skill = role_dir / 'skills/tdd/SKILL.md'
            skill.write_text('---\nname: tdd\ndescription: Red green refactor.\n---\n',
                             encoding='utf-8')
            spec = {'agent_type': harness, 'model': model}
            if effort is not None:
                spec['effort'] = effort
            (role_dir / 'agent.json').write_text(json.dumps(spec), encoding='utf-8')

            # Act
            res = self.run_launcher(f'worker-{harness}', '--workspace', str(self.workspace),
                                    '--cwd', str(worktree), '--prompt', 'Implement fix')

            # Assert
            self.assertEqual(res.returncode, 0, res.stderr)
            call = [e for e in self.cli_events() if 'name' in e][-1]
            self.assertEqual(call['cwd'], str(worktree))
            joined = ' '.join(call['args'])
            if harness == 'pi':
                self.assertIn(str(skill), joined)
                self.assertIn(str(role_dir / 'AGENTS.md'), joined)
            elif harness == 'claude_code':
                self.assertIn('--append-system-prompt', call['args'])
                self.assertIn(str(skill), joined)
                self.assertIn(f'Follow {harness} rules.', joined)
            elif harness == 'codex':
                self.assertIn(str(skill), joined)
                self.assertIn(f'Follow {harness} rules.', joined)
            elif harness == 'opencode':
                cfg = json.loads(call['env']['OPENCODE_CONFIG_CONTENT'])
                self.assertIn(str(role_dir / 'skills'), cfg['skills']['paths'])
                self.assertIn(str(role_dir / 'AGENTS.md'), cfg['instructions'])
            elif harness == 'antigravity':
                self.assertIn('--add-dir', call['args'])
                self.assertIn(str(role_dir), call['args'])
                self.assertIn(str(skill), joined)

    def test_child_reporting_guidance_injected_across_harnesses_and_omitted_for_root(self):
        # Arrange: fake hc answers server.status + terminal.get for root t50, child t55/t60
        # (parent t50), and grandchild t61 (parent t60).
        fake_hc = (
            '#!/usr/bin/env python3\n'
            'import json, sys\n'
            'PARENTS = {"t55": "t50", "t60": "t50", "t61": "t60"}\n'
            'for line in sys.stdin:\n'
            '    req = json.loads(line)\n'
            '    method = req.get("method")\n'
            '    if method == "server.status":\n'
            '        result = {"core": {"id": "core-1"}, "pid": 1234}\n'
            '    elif method == "terminal.get":\n'
            '        tid = req.get("params", {}).get("terminal", "")\n'
            '        result = {"address": tid, "state": "live", "created_ms": 1, '
            '"pid": 5678, "parent": PARENTS.get(tid)}\n'
            '    else:\n'
            '        result = {}\n'
            '    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req["id"], '
            '"result": result}) + "\\n")\n'
            '    sys.stdout.flush()\n'
        )
        _write_executable(self.bin_dir / 'hc', fake_hc)
        harnesses = (
            ('pi', 'anthropic/claude-sonnet-4-5', 'high'),
            ('claude_code', 'claude-sonnet-4-5', 'medium'),
            ('codex', 'gpt-5.4', 'xhigh'),
            ('opencode', 'anthropic/claude-sonnet-4-5', None),
            ('antigravity', 'gemini-3-pro', 'high'),
        )
        child_env = dict(self.env, HC_TERMINAL_ID='t55')
        owner_env = dict(self.env, HC_TERMINAL_ID='t60')
        grandchild_env = dict(self.env, HC_TERMINAL_ID='t61')
        root_env = dict(self.env, HC_TERMINAL_ID='t50')

        def last_pi_system_prompt() -> str:
            return [e for e in self.cli_events() if 'pi_system_prompt' in e][-1][
                'pi_system_prompt'
            ]

        def delivered_guidance(harness: str, call: dict) -> str:
            args = call['args']
            if harness == 'pi':
                return last_pi_system_prompt()
            if harness == 'claude_code':
                return '\n'.join(
                    args[i + 1]
                    for i, token in enumerate(args)
                    if token == '--append-system-prompt' and i + 1 < len(args)
                )
            if harness == 'codex':
                return '\n'.join(
                    json.loads(item.split('=', 1)[1])
                    for item in args
                    if item.startswith('developer_instructions=')
                )
            if harness == 'opencode':
                return call.get('herdr_reporting', '')
            parts = []
            if 'hook_agents_md' in call:
                parts.append(call['hook_agents_md'])
            if '--prompt-interactive' in args:
                parts.append(args[args.index('--prompt-interactive') + 1])
            return '\n'.join(parts)

        worktree = self.root / 'wt'
        worktree.mkdir()

        # Act & Assert: custom-named --root omits child reporting; every child harness gets t50.
        for harness, model, effort in harnesses:
            with self.subTest(harness=harness):
                root_dir = self.agents / 'director'
                root_dir.mkdir(parents=True, exist_ok=True)
                root_spec = {'agent_type': harness, 'model': model}
                if effort is not None:
                    root_spec['effort'] = effort
                (root_dir / 'agent.json').write_text(json.dumps(root_spec), encoding='utf-8')
                root_res = self.run_launcher(
                    'director', '--workspace', str(self.workspace), '--root', env=root_env,
                )
                self.assertEqual(root_res.returncode, 0, root_res.stderr)
                root_call = [e for e in self.cli_events() if 'name' in e][-1]
                self.assertNotIn('hc send', delivered_guidance(harness, root_call))
                if harness == 'opencode':
                    self.assertNotIn('--standalone', root_call['args'])

                child_dir = self.agents / f'leaf-{harness}'
                child_dir.mkdir(parents=True)
                spec = {'agent_type': harness, 'model': model, 'can_delegate': False}
                if effort is not None:
                    spec['effort'] = effort
                if harness in ('claude_code', 'pi'):
                    spec['cwd'] = '.'
                    (child_dir / 'AGENTS.md').write_text('# Research\n', encoding='utf-8')
                if harness == 'claude_code':
                    (child_dir / 'CLAUDE.md').write_text('@AGENTS.md\n', encoding='utf-8')
                (child_dir / 'agent.json').write_text(json.dumps(spec), encoding='utf-8')

                run_env = child_env
                if harness == 'opencode':
                    run_env = dict(
                        child_env,
                        OPENCODE_CONFIG_CONTENT=json.dumps({
                            'instructions': ['/synthetic/user-guide.md'],
                        }),
                    )
                child_res = self.run_launcher(
                    f'leaf-{harness}', '--workspace', str(self.workspace), env=run_env,
                )
                self.assertEqual(child_res.returncode, 0, child_res.stderr)
                child_call = [e for e in self.cli_events() if 'name' in e][-1]
                child_text = delivered_guidance(harness, child_call)
                self.assertIn('hc send t50', child_text)

                if harness == 'claude_code':
                    self.assertEqual(child_call['cwd'], str(child_dir))
                    self.assertNotIn('# Research', child_text)
                elif harness == 'pi':
                    self.assertEqual(child_call['cwd'], str(child_dir))
                    self.assertNotIn('--append-system-prompt', child_call['args'])
                    self.assertIn('BASE_SYSTEM_PROMPT', child_text)
                    wt_res = self.run_launcher(
                        f'leaf-{harness}', '--workspace', str(self.workspace),
                        '--cwd', str(worktree), env=child_env,
                    )
                    self.assertEqual(wt_res.returncode, 0, wt_res.stderr)
                    wt_call = [e for e in self.cli_events() if 'name' in e][-1]
                    self.assertEqual(
                        [wt_call['args'][i + 1]
                         for i, t in enumerate(wt_call['args'])
                         if t == '--append-system-prompt'],
                        [str(child_dir / 'AGENTS.md')],
                    )
                    self.assertIn('hc send t50', last_pi_system_prompt())
                elif harness == 'opencode':
                    self.assertIn('--standalone', child_call['args'])
                    self.assertEqual(child_call.get('herdr_reporting_mode'), '0o600')
                    reporting_path = Path(child_call['herdr_reporting_path'])
                    self.assertFalse(reporting_path.exists())
                    oc_cfg = json.loads(child_call['env']['OPENCODE_CONFIG_CONTENT'])
                    self.assertIn('/synthetic/user-guide.md', oc_cfg['instructions'])
                    self.assertIn(str(reporting_path), oc_cfg['instructions'])
                elif harness == 'antigravity':
                    self.assertNotIn('--prompt-interactive', child_call['args'])
                    self.assertEqual(child_call.get('hook_agents_md_mode'), '0o600')
                    prompt_res = self.run_launcher(
                        f'leaf-{harness}', '--workspace', str(self.workspace),
                        '--prompt', 'Check logs', env=child_env,
                    )
                    self.assertEqual(prompt_res.returncode, 0, prompt_res.stderr)
                    prompt_call = [e for e in self.cli_events() if 'name' in e][-1]
                    self.assertNotIn('hook_agents_md', prompt_call)
                    idx = prompt_call['args'].index('--prompt-interactive')
                    interactive_prompt = prompt_call['args'][idx + 1]
                    self.assertIn('Check logs', interactive_prompt)
                    self.assertIn('hc send t50', interactive_prompt)

        # Two-level delegation chain without FACTORY_AGENT_DEPTH: owner (t60 -> t50) and leaf
        # (t61 -> t60) each get their immediate parent ID (and standalone OpenCode isolation).
        owner_dir = self.agents / 'feature-owner'
        owner_dir.mkdir(parents=True)
        (owner_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'opencode', 'model': 'anthropic/claude-sonnet-4-5',
            'can_delegate': True,
        }), encoding='utf-8')
        owner_res = self.run_launcher(
            'feature-owner', '--workspace', str(self.workspace), env=owner_env,
        )
        self.assertEqual(owner_res.returncode, 0, owner_res.stderr)
        owner_call = [e for e in self.cli_events() if 'name' in e][-1]
        self.assertIn('--standalone', owner_call['args'])
        self.assertIn('hc send t50', owner_call.get('herdr_reporting', ''))

        grand_res = self.run_launcher(
            'leaf-opencode', '--workspace', str(self.workspace), env=grandchild_env,
        )
        self.assertEqual(grand_res.returncode, 0, grand_res.stderr)
        grand_call = [e for e in self.cli_events() if 'name' in e][-1]
        self.assertIn('--standalone', grand_call['args'])
        self.assertIn('hc send t60', grand_call.get('herdr_reporting', ''))
        self.assertNotIn('hc send t50', grand_call.get('herdr_reporting', ''))

    def test_child_reporting_guidance_falls_back_when_parent_missing_or_malformed(self):
        # Arrange: failing stub hc (parent None), plus direct guard against malformed parent IDs.
        from forgetful_factory.agents.adapters.herdr.launcher import _child_reporting_guidance

        role_dir = self.agents / 'research'
        role_dir.mkdir(parents=True)
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'can_delegate': False,
        }), encoding='utf-8')

        # Act
        res = self.run_launcher('research', '--workspace', str(self.workspace))
        call = [e for e in self.cli_events() if e.get('name') == 'claude'][-1]
        prompt = call['args'][call['args'].index('--append-system-prompt') + 1]
        malformed = _child_reporting_guidance(False, 't50; `evil`')

        # Assert
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn('hc send PARENT_ID', prompt)
        self.assertNotIn('hc send None', prompt)
        self.assertIsNotNone(malformed)
        assert malformed is not None
        self.assertIn('hc send PARENT_ID', malformed)
        self.assertNotIn('evil', malformed)


class HookExecutionAndApprovalTests(HerdrRoleFixtures):
    def test_auto_approve_off_by_default_and_explicit_when_requested(self):
        # Arrange: non-Pi harnesses add native auto-approve flags; Pi never adds `--approve`
        # (which means project-file trust in Pi) and adds `--no-approve` when project files
        # are excluded.
        cases = (
            ('claude_code', 'claude', '--dangerously-skip-permissions'),
            ('codex', 'codex', '--dangerously-bypass-approvals-and-sandbox'),
            ('opencode', 'opencode', '--auto'),
            ('antigravity', 'agy', '--dangerously-skip-permissions'),
        )
        for harness, binary, flag in cases:
            role = self.agents / f'app-{harness}'
            role.mkdir()
            (role / 'agent.json').write_text(json.dumps({
                'agent_type': harness, 'model': 'test-model',
            }), encoding='utf-8')

            # Act
            off = self.run_launcher(f'app-{harness}', '--workspace', str(self.workspace))
            on = self.run_launcher(f'app-{harness}', '--workspace', str(self.workspace),
                                   '--auto-approve')

            # Assert
            self.assertEqual(off.returncode, 0, off.stderr)
            self.assertEqual(on.returncode, 0, on.stderr)
            calls = [e for e in self.cli_events() if e.get('name') == binary]
            self.assertNotIn(flag, calls[-2]['args'])
            self.assertIn(flag, calls[-1]['args'])

        pi_role = self.agents / 'app-pi'
        pi_role.mkdir()
        (pi_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi',
            'model': 'anthropic/claude-sonnet-4-5',
            'resources': {'inherit_project_resources': False},
        }), encoding='utf-8')
        pi_on = self.run_launcher('app-pi', '--workspace', str(self.workspace), '--auto-approve')
        self.assertEqual(pi_on.returncode, 0, pi_on.stderr)
        pi_call = [e for e in self.cli_events() if e.get('name') == 'pi'][-1]
        self.assertNotIn('--approve', pi_call['args'])
        self.assertIn('--no-approve', pi_call['args'])
        self.assertIn('--session-id', pi_call['args'])

    def test_hooks_emit_osc7501_and_events_jsonl_and_cleanup_temp_dir(self):
        # Arrange
        events_file = self.root / 'events.jsonl'
        roles = (
            ('pi', 'pi'),
            ('claude_code', 'claude'),
            ('codex', 'codex'),
            ('opencode', 'opencode'),
            ('antigravity', 'antigravity'),
        )
        for harness, expected_app in roles:
            role = self.agents / f'hook-{harness}'
            role.mkdir()
            (role / 'agent.json').write_text(json.dumps({
                'agent_type': harness, 'model': 'test-model',
            }), encoding='utf-8')
            events_file.unlink(missing_ok=True)
            before_tmp = set(self.tmp_dir.glob('herdr-hooks-*'))

            # Act
            args = [f'hook-{harness}', '--workspace', str(self.workspace),
                    '--events-file', str(events_file)]
            if harness == 'antigravity':
                args.extend(['--prompt', 'Do task'])
            res = self.run_launcher(*args)

            # Assert
            self.assertEqual(res.returncode, 0, res.stderr)
            after_tmp = set(self.tmp_dir.glob('herdr-hooks-*'))
            self.assertEqual(after_tmp - before_tmp, set())
            osc = _parse_osc(res.stdout)
            states = [item['state'] for item in osc]
            self.assertEqual(states[0], 'idle', f'{harness}: {osc}')
            self.assertEqual(states[-1], 'done', f'{harness}: {osc}')
            self.assertTrue(all(item.get('app') == expected_app for item in osc))
            if harness in ('pi', 'claude_code', 'opencode', 'antigravity'):
                self.assertIn('working', states)
            if harness in ('claude_code', 'opencode'):
                self.assertIn('blocked', states)
            records = [json.loads(line)
                       for line in events_file.read_text(encoding='utf-8').splitlines()]
            if harness == 'codex':
                self.assertTrue(any(r['kind'] == 'ready' for r in records), records)
            else:
                self.assertEqual(records[0]['kind'], 'ready')
            if harness in ('pi', 'claude_code', 'codex', 'opencode'):
                self.assertTrue(any(r['kind'] == 'text' for r in records),
                                f'{harness}: {records}')

    def test_claude_post_tool_use_hooks_clear_blocked_and_codex_agy_post_spawn_ready(self):
        # Arrange
        claude_role = self.agents / 'post-claude'
        claude_role.mkdir()
        (claude_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'test-model',
        }), encoding='utf-8')
        events_file = self.root / 'post-tool-events.jsonl'
        hook_env = dict(self.env, FACTORY_HERDR_OSC_TARGET='stdout',
                        FACTORY_HERDR_EVENTS_FILE=str(events_file))

        # Act 1: Notification -> PostToolUse -> Notification -> PostToolUseFailure
        outputs = []
        for payload in (
            {'hook_event_name': 'Notification', 'notification_type': 'permission_prompt',
             'message': 'Allow?'},
            {'hook_event_name': 'PostToolUse', 'tool_name': 'Bash'},
            {'hook_event_name': 'Notification', 'notification_type': 'elicitation_dialog',
             'message': 'Confirm?'},
            {'hook_event_name': 'PostToolUseFailure', 'tool_name': 'Bash'},
        ):
            res = subprocess.run(
                [sys.executable, '-P', '-m', LAUNCHER_MODULE, '--internal-hook', 'claude'],
                input=json.dumps(payload), text=True, capture_output=True,
                env=hook_env, timeout=10,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            outputs.append(_parse_osc(res.stdout)[0])
        self.assertEqual(
            [o['state'] for o in outputs], ['blocked', 'working', 'blocked', 'working'],
        )

        # Act 2: Immediate non-zero exit for codex & agy NEVER emits ready or idle
        for harness, binary in (('codex', 'codex'), ('antigravity', 'agy')):
            fail_role = self.agents / f'fail-{harness}'
            fail_role.mkdir()
            (fail_role / 'agent.json').write_text(json.dumps({
                'agent_type': harness, 'model': 'test-model',
            }), encoding='utf-8')
            fail_events = self.root / f'fail-{harness}.jsonl'
            fail_res = self.run_launcher(
                f'fail-{harness}', '--workspace', str(self.workspace),
                '--events-file', str(fail_events), '--prompt', 'Go',
                env=dict(self.env, FAKE_CLI_FAIL=binary),
            )
            self.assertEqual(fail_res.returncode, 2)
            self.assertFalse(fail_events.exists(), f'{harness} emitted ready despite failure')
            states = [item['state'] for item in _parse_osc(fail_res.stdout)]
            self.assertEqual(states, ['error'])

        # Act 3: Long-lived codex emits ready after 0.1s survival while still running
        slow_events = self.root / 'slow-codex.jsonl'
        _write_executable(
            self.bin_dir / 'codex',
            '#!/usr/bin/env python3\nimport os, time\ntime.sleep(0.25)\n',
        )
        slow_role = self.agents / 'slow-codex'
        slow_role.mkdir()
        (slow_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'codex', 'model': 'test-model',
        }), encoding='utf-8')
        slow_res = self.run_launcher(
            'slow-codex', '--workspace', str(self.workspace),
            '--events-file', str(slow_events),
        )
        self.assertEqual(slow_res.returncode, 0, slow_res.stderr)
        slow_records = [json.loads(line) for line in slow_events.read_text().splitlines()]
        self.assertEqual(slow_records[0]['kind'], 'ready')
        self.assertEqual([i['state'] for i in _parse_osc(slow_res.stdout)], ['idle', 'done'])

    def test_security_fd_leak_symlink_hook_root_guard_and_env_override(self):
        # Arrange 1: _read_private_json closes fd when permissions fail fstat
        from forgetful_factory.agents.adapters.herdr.launcher import _read_private_json

        insecure = self.root / 'world-readable.json'
        insecure.write_text('{"ok": true}', encoding='utf-8')
        insecure.chmod(0o644)
        before_fds = len(os.listdir('/proc/self/fd'))
        for _ in range(12):
            self.assertIsNone(_read_private_json(insecure))
        self.assertEqual(len(os.listdir('/proc/self/fd')), before_fds)

        # Arrange 2: check_real_path AND JS hook emitEvent refuse symlinked EVENTS_FILE
        outside = self.root / 'outside-events.jsonl'
        outside.write_text('KEEP\n', encoding='utf-8')
        sym_events = self.root / 'sym-events.jsonl'
        sym_events.symlink_to(outside)
        pi_role = self.agents / 'sym-pi'
        pi_role.mkdir()
        (pi_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi', 'model': 'test-model',
        }), encoding='utf-8')
        res = self.run_launcher(
            'sym-pi', '--workspace', str(self.workspace), '--events-file', str(sym_events),
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertEqual(outside.read_text(encoding='utf-8'), 'KEEP\n')

        from forgetful_factory.agents.adapters.herdr.launcher import _PI_EXTENSION_SOURCE

        node = shutil.which('node')
        if node:
            ext_file = self.root / 'pi-nofollow.mjs'
            ext_file.write_text(_PI_EXTENSION_SOURCE, encoding='utf-8')
            driver = (
                f'const mod = await import({json.dumps(ext_file.as_uri())});\n'
                'const h = {};\n'
                'await mod.default({ on(t, fn) { (h[t] ||= []).push(fn); } });\n'
                'for (const fn of h.session_start || []) await fn({}, {});\n'
            )
            node_res = subprocess.run(
                [node, '--input-type=module', '-e', driver],
                env=dict(self.env, FACTORY_HERDR_EVENTS_FILE=str(sym_events)),
                capture_output=True, text=True, timeout=10,
            )
            self.assertEqual(node_res.returncode, 0, node_res.stderr)
            self.assertEqual(outside.read_text(encoding='utf-8'), 'KEEP\n')

        # Arrange 3: root-env.json & saved pi_home override stale inherited hc env
        pi_home = (self.root / 'workspace-pi-home').resolve()
        pi_home.mkdir()
        (self.workspace / '.factory/factory.toml').write_text('', encoding='utf-8')
        pi_profile = self.workspace / '.factory/pi-profile.json'
        pi_profile.write_text(
            json.dumps({
                'shared_profile_consent': True,
                'agent_directory': str(pi_home),
            }),
            encoding='utf-8',
        )
        pi_profile.chmod(0o600)
        foreman_dir = self.agents / 'foreman'
        foreman_dir.mkdir()
        (foreman_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi', 'model': 'workspace/model', 'effort': 'high',
        }), encoding='utf-8')
        child_dir = self.agents / 'child-pi'
        child_dir.mkdir()
        (child_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi', 'model': 'workspace/model',
        }), encoding='utf-8')

        root_res = self.run_launcher(
            'foreman', '--workspace', str(self.workspace), '--root',
            env=dict(self.env, SQLITE_PATH='/ws/right.db', FACTORY_DEFAULT_MODEL='workspace/model'),
        )
        self.assertEqual(root_res.returncode, 0, root_res.stderr)

        # Act: launch child with stale SQLITE_PATH, FACTORY_WORKSPACE, PI_CODING_AGENT_DIR
        stale_env = dict(
            self.env,
            FACTORY_AGENT_DEPTH='0',
            FACTORY_WORKSPACE='/stale/other-ws',
            SQLITE_PATH='/stale/other.db',
            PI_CODING_AGENT_DIR='/stale/other-pi',
        )
        child_res = self.run_launcher(
            'child-pi', '--workspace', str(self.workspace), env=stale_env,
        )
        self.assertEqual(child_res.returncode, 0, child_res.stderr)
        child_call = [e for e in self.cli_events() if e.get('name') == 'pi'][-1]
        self.assertEqual(child_call['env']['FACTORY_WORKSPACE'], str(self.workspace))
        self.assertEqual(child_call['env']['SQLITE_PATH'], '/ws/right.db')
        self.assertEqual(child_call['env']['PI_CODING_AGENT_DIR'], str(pi_home))

        # Act 4: --root inside existing agent session is refused
        bad_root = self.run_launcher(
            'foreman', '--workspace', str(self.workspace), '--root',
            env=dict(self.env, FACTORY_AGENT_DEPTH='0'),
        )
        self.assertNotEqual(bad_root.returncode, 0)
        self.assertIn('existing factory agent session', bad_root.stderr.lower())

    def test_turn_error_and_process_failure_emit_osc_error_and_jsonl(self):
        # Arrange
        events_file = self.root / 'err-events.jsonl'
        pi_role = self.agents / 'err-pi'
        pi_role.mkdir()
        (pi_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi', 'model': 'test-model',
        }), encoding='utf-8')
        claude_role = self.agents / 'err-claude'
        claude_role.mkdir()
        (claude_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'test-model',
        }), encoding='utf-8')

        # Act
        pi_res = self.run_launcher('err-pi', '--workspace', str(self.workspace),
                                   '--events-file', str(events_file),
                                   env=dict(self.env, FAKE_PI_TURN_ERROR='1'))
        fail_res = self.run_launcher('err-claude', '--workspace', str(self.workspace),
                                     env=dict(self.env, FAKE_CLI_FAIL='claude'))

        # Assert
        self.assertEqual(pi_res.returncode, 0, pi_res.stderr)
        records = [json.loads(line)
                   for line in events_file.read_text(encoding='utf-8').splitlines()]
        self.assertTrue(any(r == {'kind': 'turn_error', 'error': 'Model quota exceeded'}
                            for r in records))
        pi_osc = _parse_osc(pi_res.stdout)
        self.assertIn('error', [item['state'] for item in pi_osc])

        self.assertEqual(fail_res.returncode, 2)
        fail_osc = _parse_osc(fail_res.stdout)
        self.assertEqual(fail_osc[-1]['state'], 'error')
        self.assertEqual(fail_osc[-1]['app'], 'claude')

    def _run_in_pty(self, *launcher_args: str, env: dict[str, str]) -> tuple[int, str]:
        master, slave = pty.openpty()
        trampoline = (
            'import fcntl, os, sys, termios\n'
            'os.setsid()\n'
            'fcntl.ioctl(0, termios.TIOCSCTTY, 0)\n'
            'os.execvpe(sys.executable, [sys.executable, "-m", *sys.argv[1:]], os.environ)\n'
        )
        process = subprocess.Popen(
            [sys.executable, '-c', trampoline, LAUNCHER_MODULE, *launcher_args],
            cwd=self.workspace,
            env=env,
            stdin=slave,
            stdout=slave,
            stderr=slave,
            close_fds=True,
        )
        os.close(slave)
        chunks = []
        try:
            while True:
                if select.select([master], [], [], 5.0)[0]:
                    try:
                        data = os.read(master, 65536)
                    except OSError:
                        break
                    if not data:
                        break
                    chunks.append(data)
                else:
                    break
        finally:
            os.close(master)
            returncode = process.wait(timeout=10)
        return returncode, b''.join(chunks).decode('utf-8', errors='replace')

    def test_pty_execution_emits_osc7501_to_controlling_tty(self):
        # Arrange
        role = self.agents / 'pty-claude'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'test-model',
        }), encoding='utf-8')
        env = dict(self.env)
        env.pop('HC_TERMINAL_ID', None)

        # Act
        returncode, output = self._run_in_pty(
            'pty-claude', '--workspace', str(self.workspace), env=env,
        )

        # Assert
        self.assertEqual(returncode, 0)
        osc = _parse_osc(output)
        self.assertEqual([item['state'] for item in osc],
                         ['idle', 'working', 'blocked', 'working', 'idle', 'done'])

    def test_pty_agy_wrapper_emits_osc7501_and_restores_tty(self):
        # Arrange
        role = self.agents / 'pty-agy'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'antigravity', 'model': 'gemini-3-pro',
        }), encoding='utf-8')
        env = dict(self.env)
        env.pop('HC_TERMINAL_ID', None)

        # Act
        returncode, output = self._run_in_pty(
            'pty-agy', '--workspace', str(self.workspace), '--prompt', 'Run task', env=env,
        )

        # Assert
        self.assertEqual(returncode, 0)
        osc = _parse_osc(output)
        self.assertEqual([item['state'] for item in osc], ['idle', 'working', 'done'])
        self.assertTrue(all(item.get('app') == 'antigravity' for item in osc))

    def test_claude_hook_with_claudecode_env_never_pollutes_hook_stdout(self):
        # Arrange
        events_file = self.root / 'claude-hook-events.jsonl'
        env = dict(
            self.env,
            CLAUDECODE='1',
            FACTORY_HERDR_OSC_TARGET='stdout',
            FACTORY_HERDR_EVENTS_FILE=str(events_file),
        )
        payload = json.dumps({
            'hook_event_name': 'SessionStart',
            'session_id': 'claude-clean-stdout',
        })

        # Act
        res = subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, '--internal-hook', 'claude'],
            input=payload, text=True, capture_output=True, env=env, timeout=10,
        )

        # Assert: zero OSC bytes on hook stdout (would otherwise enter Claude context).
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout, '')
        records = [json.loads(line) for line in events_file.read_text().splitlines()]
        self.assertEqual(records, [{'kind': 'ready', 'session_id': 'claude-clean-stdout'}])

    def test_antigravity_stop_hook_extracts_transcript_reply_and_returns_allow_decision(self):
        # Arrange
        events_file = self.root / 'agy-hook-events.jsonl'
        transcript = self.root / 'transcript.jsonl'
        transcript.write_text(
            json.dumps({'type': 'USER_INPUT', 'content': 'Status?'}) + '\n'
            + json.dumps({
                'type': 'PLANNER_RESPONSE',
                'tool_calls': [{'name': 'run_command'}],
                'content': 'ignored intermediate',
            }) + '\n'
            + json.dumps({
                'type': 'PLANNER_RESPONSE',
                'status': 'DONE',
                'content': 'All tasks green.',
            }) + '\n',
            encoding='utf-8',
        )
        env = dict(
            self.env,
            FACTORY_HERDR_OSC_TARGET='stdout',
            FACTORY_HERDR_EVENTS_FILE=str(events_file),
        )
        payload = json.dumps({
            'hookEventName': 'Stop',
            'conversationId': 'agy-conv-stop',
            'transcriptPath': str(transcript),
        })

        # Act
        res = subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, '--internal-hook', 'antigravity'],
            input=payload, text=True, capture_output=True, env=env, timeout=10,
        )

        # Assert
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(json.loads(res.stdout), {'decision': 'allow'})
        records = [json.loads(line) for line in events_file.read_text().splitlines()]
        self.assertEqual(records, [{'kind': 'text', 'text': 'All tasks green.'}])

        pre_tool = subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, '--internal-hook', 'antigravity'],
            input=json.dumps({
                'hookEventName': 'PreToolUse',
                'conversationId': 'agy-conv-stop',
                'toolCall': {'name': 'run_command'},
            }),
            text=True, capture_output=True, env=env, timeout=10,
        )
        self.assertEqual(pre_tool.returncode, 0, pre_tool.stderr)
        self.assertEqual(json.loads(pre_tool.stdout), {'decision': 'ask'})

    def test_launcher_resolves_role_by_configured_agent_name_when_folder_differs(self):
        # Arrange: folder 'explainer' declares agent.name = 'product-explainer'
        role = self.agents / 'explainer'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent': {
                'name': 'product-explainer',
                'description': 'Build explainer video',
                'agent_type': 'codex',
                'model': 'gpt-5.4',
            },
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')

        # Act
        by_name = self.run_launcher('product-explainer', '--workspace', str(self.workspace))
        by_folder = self.run_launcher('explainer', '--workspace', str(self.workspace))

        # Assert
        self.assertEqual(by_name.returncode, 0, by_name.stderr)
        self.assertEqual(by_folder.returncode, 0, by_folder.stderr)
        calls = self.cli_events()
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]['env']['FACTORY_AGENT_ROLE'], 'product-explainer')
        self.assertEqual(calls[1]['env']['FACTORY_AGENT_ROLE'], 'product-explainer')

    @staticmethod
    def _read_master_chunk(master: int) -> tuple[bytes | None, bool]:
        try:
            data = os.read(master, 65536)
        except OSError:
            return None, False
        return (data, bool(data))

    @classmethod
    def _pump_pty_step(
        cls,
        master: int,
        payload: bytes,
        sent: int,
        ready_to_send: bool,
        chunks: list[bytes],
    ) -> tuple[int, bool, bool]:
        wlist = [master] if ready_to_send and sent < len(payload) else []
        readable, writable, _ = select.select([master], wlist, [], 5.0)
        if master in readable:
            data, alive = cls._read_master_chunk(master)
            if not alive or data is None:
                return sent, ready_to_send, False
            chunks.append(data)
            ready_to_send = ready_to_send or b'OUT:' in data
        if master in writable and sent < len(payload):
            sent += cls._write_pty_chunk(master, payload[sent:])
        return sent, ready_to_send, True

    @classmethod
    def _pump_pty_payload(
        cls,
        master: int,
        process: subprocess.Popen[bytes],
        payload: bytes,
    ) -> bytes:
        sent = 0
        ready_to_send = False
        chunks: list[bytes] = []
        os.set_blocking(master, False)
        while True:
            sent, ready_to_send, alive = cls._pump_pty_step(
                master, payload, sent, ready_to_send, chunks,
            )
            if not alive:
                break
            if process.poll() is not None and not select.select([master], [], [], 0)[0]:
                break
        return b''.join(chunks)

    @staticmethod
    def _write_pty_chunk(master: int, chunk: bytes) -> int:
        try:
            return os.write(master, chunk)
        except BlockingIOError:
            return 0

    def test_pty_agy_wrapper_handles_large_stdin_without_deadlock_or_loss(self):
        # Arrange: fake agy echoes stdin byte count while also writing bulk stdout.
        _write_executable(
            self.bin_dir / 'agy',
            '#!/usr/bin/env python3\n'
            'import os, sys, termios\n'
            'attrs = termios.tcgetattr(0)\n'
            'attrs[3] &= ~(termios.ECHO | termios.ICANON)\n'
            'termios.tcsetattr(0, termios.TCSANOW, attrs)\n'
            'sys.stdout.write("OUT:" + ("y" * 32768) + "\\n")\n'
            'sys.stdout.flush()\n'
            'buf = bytearray()\n'
            'while not buf.endswith(b"END\\n"):\n'
            '    chunk = os.read(0, 4096)\n'
            '    if not chunk:\n'
            '        break\n'
            '    buf.extend(chunk)\n'
            'print(f"LEN:{len(buf)}", flush=True)\n',
        )
        role = self.agents / 'pty-agy-large'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'antigravity', 'model': 'gemini-3-pro',
        }), encoding='utf-8')
        env = dict(self.env)
        env.pop('HC_TERMINAL_ID', None)

        master, slave = pty.openpty()
        trampoline = (
            'import fcntl, os, sys, termios\n'
            'os.setsid()\n'
            'fcntl.ioctl(0, termios.TIOCSCTTY, 0)\n'
            'os.execvpe(sys.executable, [sys.executable, "-P", "-m", *sys.argv[1:]], os.environ)\n'
        )
        process = subprocess.Popen(
            [sys.executable, '-c', trampoline, LAUNCHER_MODULE,
             'pty-agy-large', '--workspace', str(self.workspace)],
            cwd=self.workspace, env=env, stdin=slave, stdout=slave, stderr=slave, close_fds=True,
        )
        os.close(slave)
        payload = ((b'x' * 1024 + b'\n') * 96) + b'END\n'
        try:
            raw_output = self._pump_pty_payload(master, process, payload)
        finally:
            os.close(master)
            code = process.wait(timeout=10)

        output = raw_output.decode('utf-8', errors='replace')
        self.assertEqual(code, 0)
        self.assertIn(f'LEN:{len(payload)}', output)


class CompactionSupportTests(HerdrRoleFixtures):
    def test_compaction_validation_and_role_discovery(self):
        # Arrange
        valid = self.agents / 'compact-role'
        valid.mkdir()
        (valid / 'agent.json').write_text(json.dumps({
            'agent_type': 'codex',
            'model': 'gpt-5.4',
            'effort': 'high',
            'compaction': {'max_tokens': 300000},
        }), encoding='utf-8')
        empty_cfg = self.agents / 'default-role'
        empty_cfg.mkdir()
        (empty_cfg / 'agent.json').write_text(json.dumps({
            'agent_type': 'codex',
            'model': 'gpt-5.4',
            'effort': 'high',
            'compaction': {},
        }), encoding='utf-8')

        # Act
        listed = self.run_launcher('--list', '--workspace', str(self.workspace), '--json')

        # Assert
        self.assertEqual(listed.returncode, 0, listed.stderr)
        by_name = {item['name']: item for item in json.loads(listed.stdout)}
        self.assertEqual(by_name['compact-role']['compaction'], {'max_tokens': 300000})
        self.assertNotIn('compaction', by_name['default-role'])

        # Arrange / Act / Assert: invalid compaction settings fail cleanly
        bad_role = self.agents / 'bad-compact'
        bad_role.mkdir()
        for bad in (None, 300000, {'extra': 1}, {'max_tokens': 0}, {'max_tokens': True},
                    {'max_tokens': '300k'}):
            with self.subTest(compaction=bad):
                (bad_role / 'agent.json').write_text(json.dumps({
                    'agent_type': 'codex', 'model': 'gpt-5.4', 'effort': 'high',
                    'compaction': bad,
                }), encoding='utf-8')
                res = self.run_launcher('bad-compact', '--workspace', str(self.workspace))
                self.assertNotEqual(res.returncode, 0)
                self.assertIn('compaction', res.stderr)
                self.assertNotIn('Traceback', res.stderr)

    def test_codex_claude_and_opencode_native_compaction_wiring(self):
        # Arrange: Codex, Claude (with baseline restore & disable conflict), and OpenCode
        # (--standalone, variant stripping, invalid selector, and parent->child env isolation).
        specs = [
            ('codex-compact', {'agent_type': 'codex', 'model': 'gpt-5.4', 'effort': 'high',
                               'compaction': {'max_tokens': 300000}}),
            ('codex-default', {'agent_type': 'codex', 'model': 'gpt-5.4', 'effort': 'high'}),
            ('claude-compact', {'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5',
                                'effort': 'high', 'compaction': {'max_tokens': 300000}}),
            ('claude-default', {'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5',
                                'effort': 'high'}),
            ('opencode-compact', {'agent_type': 'opencode',
                                  'model': 'openrouter/anthropic/claude-sonnet-4-5#high',
                                  'compaction': {'max_tokens': 300000}}),
            ('opencode-default', {'agent_type': 'opencode', 'model': 'openai/gpt-5'}),
        ]
        for role_name, doc in specs:
            role_dir = self.agents / role_name
            role_dir.mkdir()
            (role_dir / 'agent.json').write_text(json.dumps(doc), encoding='utf-8')

        # Act: launch Codex, Claude (parent overwriting user 500000 -> child restores 500000,
        # and parent overwriting unset -> child restores unset), and OpenCode (parent -> child).
        user_oc_base = json.dumps({'compaction': {'keep': {'tokens': 12000}}})
        res = self.run_launcher('codex-compact', '--workspace', str(self.workspace))
        self.assertEqual(res.returncode, 0, res.stderr)
        res = self.run_launcher('codex-default', '--workspace', str(self.workspace))
        self.assertEqual(res.returncode, 0, res.stderr)

        claude_parent_env = dict(self.env, CLAUDE_CODE_AUTO_COMPACT_WINDOW='500000')
        res = self.run_launcher(
            'claude-compact', '--workspace', str(self.workspace), env=claude_parent_env,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        calls = [item for item in self.cli_events() if 'args' in item]
        claude_parent_call = calls[-1]
        # Child inherits parent's full env -> must restore user's 500000!
        res = self.run_launcher(
            'claude-default', '--workspace', str(self.workspace), env=claude_parent_call['env'],
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        # Child inheriting parent that started with unset window -> must restore unset!
        res = self.run_launcher('claude-compact', '--workspace', str(self.workspace))
        self.assertEqual(res.returncode, 0, res.stderr)
        claude_unset_parent = [item for item in self.cli_events() if 'args' in item][-1]
        res = self.run_launcher(
            'claude-default', '--workspace', str(self.workspace), env=claude_unset_parent['env'],
        )
        self.assertEqual(res.returncode, 0, res.stderr)

        # OpenCode parent with user baseline -> child inheriting parent's env must not inherit
        # parent's limit.input or compaction.auto!
        oc_parent_env = dict(self.env, OPENCODE_CONFIG_CONTENT=user_oc_base)
        res = self.run_launcher(
            'opencode-compact', '--workspace', str(self.workspace), env=oc_parent_env,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        oc_parent_call = [item for item in self.cli_events() if 'args' in item][-1]
        res = self.run_launcher(
            'opencode-default', '--workspace', str(self.workspace), env=oc_parent_call['env'],
        )
        self.assertEqual(res.returncode, 0, res.stderr)

        # Conflict / validation failures: Claude DISABLE_AUTO_COMPACT & OpenCode model without '/'
        for var in ('DISABLE_AUTO_COMPACT', 'DISABLE_COMPACT'):
            bad = self.run_launcher(
                'claude-compact', '--workspace', str(self.workspace),
                env=dict(self.env, **{var: '1'}),
            )
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn(var, bad.stderr)
            self.assertNotIn('Traceback', bad.stderr)
        bad_oc = self.agents / 'opencode-bad-model'
        bad_oc.mkdir()
        (bad_oc / 'agent.json').write_text(json.dumps({
            'agent_type': 'opencode', 'model': 'gpt-5',
            'compaction': {'max_tokens': 300000},
        }), encoding='utf-8')
        bad_oc_res = self.run_launcher('opencode-bad-model', '--workspace', str(self.workspace))
        self.assertNotEqual(bad_oc_res.returncode, 0)
        self.assertIn('provider/model', bad_oc_res.stderr)

        # Assert
        all_calls = [item for item in self.cli_events() if 'args' in item]
        codex_compact, codex_default = all_calls[0], all_calls[1]
        claude_from_user, claude_restored_user = all_calls[2], all_calls[3]
        claude_from_unset, claude_restored_unset = all_calls[4], all_calls[5]
        oc_compact, oc_child_default = all_calls[6], all_calls[7]

        self.assertIn('model_auto_compact_token_limit=300000', codex_compact['args'])
        self.assertFalse(any(
            'model_auto_compact_token_limit' in arg for arg in codex_default['args']
        ))

        self.assertEqual(claude_from_user['env'].get('CLAUDE_CODE_AUTO_COMPACT_WINDOW'), '300000')
        self.assertEqual(
            claude_restored_user['env'].get('CLAUDE_CODE_AUTO_COMPACT_WINDOW'), '500000',
        )
        self.assertEqual(claude_from_unset['env'].get('CLAUDE_CODE_AUTO_COMPACT_WINDOW'), '300000')
        self.assertNotIn('CLAUDE_CODE_AUTO_COMPACT_WINDOW', claude_restored_unset['env'])

        self.assertIn('--standalone', oc_compact['args'])
        self.assertIn('openrouter/anthropic/claude-sonnet-4-5#high', oc_compact['args'])
        self.assertIn('--standalone', oc_child_default['args'])
        oc_cfg = json.loads(oc_compact['env']['OPENCODE_CONFIG_CONTENT'])
        self.assertEqual(oc_cfg['compaction'], {'keep': {'tokens': 12000}, 'auto': True})
        model_limit = (
            oc_cfg['providers']['openrouter']['models']['anthropic/claude-sonnet-4-5']['limit']
        )
        self.assertEqual(model_limit, {'input': 300000})
        self.assertNotIn('context', model_limit)
        oc_child_cfg = json.loads(oc_child_default['env']['OPENCODE_CONFIG_CONTENT'])
        self.assertEqual(oc_child_cfg['compaction'], {'keep': {'tokens': 12000}})
        self.assertNotIn('providers', oc_child_cfg)

    def test_pi_extension_compacts_on_agent_settled_and_guards_errors(self):
        # Arrange: fake pi enforces compact() is NEVER called before agent_settled.
        compact_log = self.root / 'pi-compact.jsonl'
        _write_executable(
            self.bin_dir / 'pi',
            '#!/usr/bin/env python3\n'
            'import json, os, shutil, subprocess, sys\n'
            'args = sys.argv[1:]\n'
            'ext = next(args[i + 1] for i, a in enumerate(args)\n'
            '           if a == "--extension" and args[i + 1].endswith("herdr-pi-events.mjs"))\n'
            'node = shutil.which("node")\n'
            'assert node, "node binary required for fake pi extension test"\n'
            'driver = (\n'
            '  "import { pathToFileURL } from \\"node:url\\";\\n"\n'
            '  "import { appendFileSync } from \\"node:fs\\";\\n"\n'
            '  f"const mod = await import(pathToFileURL({json.dumps(ext)}).href);\\n"\n'
            '  "const handlers = {};\\n"\n'
            '  "const api = { on(t, fn) { (handlers[t] ||= []).push(fn); } };\\n"\n'
            '  "await mod.default(api);\\n"\n'
            '  "let currentTokens = 100000;\\n"\n'
            '  "let settled = false;\\n"\n'
            '  "let pendingCompact = null;\\n"\n'
            '  "const logPath = process.env.PI_COMPACT_LOG;\\n"\n'
            '  "const ctx = {\\n"\n'
            '  "  sessionManager: { getSessionId: () => \\"pi-compact-1\\" },\\n"\n'
            '  "  getContextUsage: () => ({ tokens: currentTokens }),\\n"\n'
            '  "  compact: (opts) => {\\n"\n'
            '  "    if (!settled) throw new Error(\\"compact called before agent_settled\\");\\n"\n'
            '  "    const rec = JSON.stringify({ tokens: currentTokens });\\n"\n'
            '  "    appendFileSync(logPath, rec + \\"\\\\n\\");\\n"\n'
            '  "    pendingCompact = opts;\\n"\n'
            '  "  },\\n"\n'
            '  "};\\n"\n'
            '  "const emit = async (t, ev = {}) => {\\n"\n'
            '  "  for (const fn of handlers[t] || []) await fn(ev, ctx);\\n"\n'
            '  "};\\n"\n'
            '  "const ok = { messages: [{ role: \\"assistant\\", stopReason: \\"stop\\" }] };\\n"\n'
            '  "const err = { messages: [{ role: \\"assistant\\", stopReason: \\"error\\",\\n"\n'
            '  "  errorMessage: \\"boom\\" }] };\\n"\n'
            '  "await emit(\\"session_start\\");\\n"\n'
            '  "settled = false; await emit(\\"agent_end\\", ok);\\n"\n'
            '  "settled = true; await emit(\\"agent_settled\\", { aborted: false });\\n"\n'
            '  "currentTokens = 350000;\\n"\n'
            '  "settled = false; await emit(\\"agent_end\\", err);\\n"\n'
            '  "settled = true; await emit(\\"agent_settled\\", { aborted: false });\\n"\n'
            '  "settled = false; await emit(\\"agent_end\\", ok);\\n"\n'
            '  "settled = true; await emit(\\"agent_settled\\", { aborted: true });\\n"\n'
            '  "settled = false; await emit(\\"agent_start\\");\\n"\n'
            '  "await emit(\\"agent_end\\", ok);\\n"\n'
            '  "settled = true; await emit(\\"agent_settled\\", { aborted: false });\\n"\n'
            '  "pendingCompact.onComplete({});\\n"\n'
            '  "currentTokens = 360000;\\n"\n'
            '  "settled = false; await emit(\\"agent_start\\");\\n"\n'
            '  "await emit(\\"agent_end\\", ok);\\n"\n'
            '  "settled = true; await emit(\\"agent_settled\\", { aborted: false });\\n"\n'
            '  "pendingCompact.onError(new Error(\\"failed\\"));\\n"\n'
            ')\n'
            'subprocess.run([node, "--input-type=module", "-e", driver], check=True)\n',
        )
        role_dir = self.agents / 'pi-compact'
        role_dir.mkdir()
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi',
            'model': 'anthropic/claude-sonnet-4-5',
            'effort': 'high',
            'compaction': {'max_tokens': 300000},
        }), encoding='utf-8')
        env = dict(self.env, PI_COMPACT_LOG=str(compact_log), FACTORY_HERDR_OSC_TARGET='stdout')

        # Act
        res = self.run_launcher('pi-compact', '--workspace', str(self.workspace), env=env)

        # Assert
        self.assertEqual(res.returncode, 0, res.stderr)
        calls = [json.loads(line) for line in compact_log.read_text(encoding='utf-8').splitlines()]
        self.assertEqual(calls, [{'tokens': 350000}, {'tokens': 360000}])
        oscs = _parse_osc(res.stdout)
        compact_indices = [i for i, item in enumerate(oscs) if item.get('title') == 'compact']
        self.assertEqual(len(compact_indices), 2)
        first_idx, second_idx = compact_indices
        # No premature idle emitted between agent_start -> working(compact).
        self.assertEqual(oscs[first_idx - 1]['state'], 'working')
        self.assertEqual(oscs[first_idx]['state'], 'working')
        # Between first compact start and second compact start: idle (onComplete), working (turn 2).
        between = [item['state'] for item in oscs[first_idx + 1:second_idx]]
        self.assertEqual(between, ['idle', 'working'])
        # After second compact's onError, OSC returns to idle before final done.
        self.assertEqual(oscs[second_idx + 1]['state'], 'idle')

        # Verify child Pi role without compaction strips inherited FACTORY_AUTO_COMPACT_TOKENS.
        child_pi = self.agents / 'pi-default'
        child_pi.mkdir()
        (child_pi / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi', 'model': 'anthropic/claude-sonnet-4-5', 'effort': 'high',
        }), encoding='utf-8')
        _write_executable(self.bin_dir / 'pi', FAKE_CLI)
        child_res = self.run_launcher(
            'pi-default', '--workspace', str(self.workspace),
            env=dict(self.env, FACTORY_AUTO_COMPACT_TOKENS='300000'),
        )
        self.assertEqual(child_res.returncode, 0, child_res.stderr)
        child_call = [item for item in self.cli_events() if item.get('name') == 'pi'][-1]
        self.assertNotIn('FACTORY_AUTO_COMPACT_TOKENS', child_call['env'])

    def test_antigravity_stop_hook_signals_compaction_with_dedupe_and_guards(self):
        # Arrange
        transcript = self.root / 'transcript.jsonl'
        events_file = self.root / 'events.jsonl'
        state_file = self.root / 'compact-state.json'
        signal_file = self.root / 'compact-signal.json'
        meta_file = self.root / 'compact-meta.json'

        def run_hook(payload: dict, *, with_events: bool) -> subprocess.CompletedProcess[str]:
            env = dict(
                self.env,
                FACTORY_AUTO_COMPACT_TOKENS='300000',
                FACTORY_HERDR_COMPACT_STATE=str(state_file),
                FACTORY_HERDR_COMPACT_SIGNAL=str(signal_file),
                FACTORY_HERDR_COMPACT_META=str(meta_file),
                FACTORY_HERDR_OSC_TARGET='stdout',
            )
            if with_events:
                env['FACTORY_HERDR_EVENTS_FILE'] = str(events_file)
            else:
                env.pop('FACTORY_HERDR_EVENTS_FILE', None)
            return subprocess.run(
                [sys.executable, '-P', '-m', LAUNCHER_MODULE, '--internal-hook', 'antigravity'],
                input=json.dumps(payload),
                text=True,
                capture_output=True,
                env=env,
                timeout=10,
            )

        base_payload = {
            'hookEventName': 'Stop',
            'conversationId': 'conv-1',
            'transcriptPath': str(transcript),
            'fullyIdle': True,
            'terminationReason': 'NO_TOOL_CALL',
        }

        # Case 1: below threshold -> no signal, but transcript_path IS recorded in meta_file.
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 10,
            'input_tokens': 20000, 'cache_read_tokens': 200000, 'content': 'ok',
        }) + '\n', encoding='utf-8')
        self.assertEqual(run_hook(base_payload, with_events=True).returncode, 0)
        events = [json.loads(line) for line in events_file.read_text().splitlines()]
        self.assertFalse(any(e.get('kind') == 'compact_needed' for e in events))
        self.assertEqual(json.loads(meta_file.read_text())['transcript_path'], str(transcript))

        # Case 2: above threshold, fullyIdle=False or ERROR/USER_CANCELED -> skipped
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 12,
            'input_tokens': 50000, 'cache_read_tokens': 260000, 'content': 'big',
        }) + '\n', encoding='utf-8')
        for override in ({'fullyIdle': False}, {'terminationReason': 'USER_CANCELED'},
                         {'terminationReason': 'ERROR'}):
            self.assertEqual(run_hook({**base_payload, **override}, with_events=True).returncode, 0)
        events = [json.loads(line) for line in events_file.read_text().splitlines()]
        self.assertFalse(any(e.get('kind') == 'compact_needed' for e in events))

        # Case 3: CHECKPOINT after latest PLANNER_RESPONSE -> skipped
        transcript.write_text(
            json.dumps({'type': 'PLANNER_RESPONSE', 'step_index': 12,
                        'input_tokens': 50000, 'cache_read_tokens': 260000}) + '\n'
            + json.dumps({'type': 'CHECKPOINT', 'step_index': 13, 'status': 'DONE'}) + '\n',
            encoding='utf-8',
        )
        self.assertEqual(run_hook(base_payload, with_events=True).returncode, 0)
        events = [json.loads(line) for line in events_file.read_text().splitlines()]
        self.assertFalse(any(e.get('kind') == 'compact_needed' for e in events))

        # Case 4: above threshold on Foreman (events_file) -> emits once and dedupes same step
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 14,
            'input_tokens': 50000, 'cache_read_tokens': 260000, 'content': 'ready',
        }) + '\n', encoding='utf-8')
        self.assertEqual(run_hook(base_payload, with_events=True).returncode, 0)
        self.assertEqual(run_hook(base_payload, with_events=True).returncode, 0)
        compact_events = [
            json.loads(line) for line in events_file.read_text().splitlines()
            if json.loads(line).get('kind') == 'compact_needed'
        ]
        self.assertEqual(len(compact_events), 1)
        self.assertEqual(compact_events[0]['tokens'], 310000)
        self.assertEqual(compact_events[0]['step_index'], 14)

        # Case 5: child role (no events_file) on a new step -> writes compact-signal.json
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 20,
            'input_tokens': 60000, 'cache_read_tokens': 250000, 'content': 'child',
        }) + '\n', encoding='utf-8')
        self.assertEqual(run_hook(base_payload, with_events=False).returncode, 0)
        self.assertTrue(signal_file.is_file())
        sig = json.loads(signal_file.read_text(encoding='utf-8'))
        self.assertEqual(sig['tokens'], 310000)
        self.assertEqual(sig['step_index'], 20)
        self.assertIn('created_at', sig)

        # Case 6: non-TTY headless Antigravity run does NOT export FACTORY_HERDR_COMPACT_SIGNAL.
        headless_role = self.agents / 'agy-headless'
        headless_role.mkdir()
        (headless_role / 'agent.json').write_text(json.dumps({
            'agent_type': 'antigravity', 'model': 'gemini-3-pro', 'effort': 'high',
            'compaction': {'max_tokens': 300000},
        }), encoding='utf-8')
        res = self.run_launcher('agy-headless', '--workspace', str(self.workspace))
        self.assertEqual(res.returncode, 0, res.stderr)
        agy_call = [item for item in self.cli_events() if item.get('name') == 'agy'][-1]
        self.assertNotIn('FACTORY_HERDR_COMPACT_SIGNAL', agy_call['env'])
        self.assertIn('FACTORY_HERDR_COMPACT_META', agy_call['env'])

    def _spawn_pty_role(self, role_name: str, env: dict[str, str]):
        master, slave = pty.openpty()
        trampoline = (
            'import fcntl, os, sys, termios\n'
            'os.setsid()\n'
            'fcntl.ioctl(0, termios.TIOCSCTTY, 0)\n'
            'os.execvpe(sys.executable, [sys.executable, "-P", "-m", *sys.argv[1:]], os.environ)\n'
        )
        process = subprocess.Popen(
            [sys.executable, '-c', trampoline, LAUNCHER_MODULE,
             role_name, '--workspace', str(self.workspace)],
            cwd=self.workspace, env=env, stdin=slave, stdout=slave, stderr=slave, close_fds=True,
        )
        os.close(slave)
        os.set_blocking(master, False)

        def _cleanup() -> None:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=3)
            try:
                os.close(master)
            except OSError:
                pass

        self.addCleanup(_cleanup)
        return master, process

    @staticmethod
    def _drain_pty_until_exit(
        master: int,
        process: subprocess.Popen[bytes],
        *,
        timeout: float = 10.0,
    ) -> bytes:
        import time as _time

        chunks: list[bytes] = []
        deadline = _time.monotonic() + timeout
        while _time.monotonic() < deadline:
            remaining = max(0.02, min(0.2, deadline - _time.monotonic()))
            readable, _, _ = select.select([master], [], [], remaining)
            if master in readable:
                try:
                    data = os.read(master, 65536)
                except OSError:
                    break
                if not data:
                    break
                chunks.append(data)
            if process.poll() is not None and not select.select([master], [], [], 0)[0]:
                break
        return b''.join(chunks)

    def test_antigravity_pty_child_auto_compacts_and_recovers_osc_idle(self):
        # Arrange: fake agy triggers Stop hook over threshold, then reads /compact.
        transcript = self.root / 'child-transcript.jsonl'
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 7,
            'input_tokens': 40000, 'cache_read_tokens': 270000, 'content': 'Done turn',
        }) + '\n', encoding='utf-8')
        _write_executable(
            self.bin_dir / 'agy',
            '#!/usr/bin/env python3\n'
            'import json, os, subprocess, sys, termios\n'
            'from pathlib import Path\n'
            'attrs = termios.tcgetattr(0)\n'
            'attrs[3] &= ~(termios.ECHO | termios.ICANON)\n'
            'termios.tcsetattr(0, termios.TCSANOW, attrs)\n'
            'args = sys.argv[1:]\n'
            'hook_dir = next(\n'
            '    Path(args[i + 1]) for i, a in enumerate(args)\n'
            '    if a == "--add-dir" and (Path(args[i + 1]) / ".agents/hooks.json").is_file()\n'
            ')\n'
            'hooks = json.loads((hook_dir / ".agents/hooks.json").read_text())\n'
            'stop_cmd = hooks["herdr-session"]["Stop"][0]["command"]\n'
            'payload = {"hookEventName": "Stop", "conversationId": "c-child",\n'
            '           "transcriptPath": os.environ["FAKE_TRANSCRIPT"], "fullyIdle": True}\n'
            'subprocess.run(\n'
            '    stop_cmd, shell=True, input=json.dumps(payload), text=True, check=True,\n'
            ')\n'
            'buf = bytearray()\n'
            'while b"\\r" not in buf and b"\\n" not in buf:\n'
            '    chunk = os.read(0, 1024)\n'
            '    if not chunk:\n'
            '        break\n'
            '    buf.extend(chunk)\n'
            'cmd_text = buf.decode("utf-8", errors="ignore").strip()\n'
            'sys.stdout.write(f"GOT:{cmd_text}\\nConversation compacted\\n")\n'
            'sys.stdout.flush()\n',
        )
        role = self.agents / 'child-agy-compact'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'antigravity',
            'model': 'gemini-3-pro',
            'effort': 'high',
            'compaction': {'max_tokens': 300000},
        }), encoding='utf-8')
        env = dict(self.env, FAKE_TRANSCRIPT=str(transcript), FACTORY_HERDR_OSC_TARGET='stdout')
        env.pop('HC_TERMINAL_ID', None)

        master, process = self._spawn_pty_role('child-agy-compact', env)
        raw = self._drain_pty_until_exit(master, process, timeout=10.0)
        code = process.wait(timeout=5)

        # Assert
        output = raw.decode('utf-8', errors='replace')
        self.assertEqual(code, 0, output)
        self.assertIn('GOT:/compact', output)
        oscs = _parse_osc(output)
        compact_working = [i for i, item in enumerate(oscs)
                           if item.get('state') == 'working' and item.get('title') == 'compact']
        self.assertTrue(compact_working, oscs)
        after_compact = [item['state'] for item in oscs[compact_working[-1] + 1:]]
        self.assertIn('idle', after_compact)

    def test_antigravity_pty_never_injects_into_paused_draft_and_discards_on_submit(self):
        # Arrange: user types a partial draft and pauses >0.4s after Stop signal; no /compact!
        import time as _time

        transcript = self.root / 'draft-transcript.jsonl'
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 9,
            'input_tokens': 50000, 'cache_read_tokens': 260000, 'content': 'Done',
        }) + '\n', encoding='utf-8')
        _write_executable(
            self.bin_dir / 'agy',
            '#!/usr/bin/env python3\n'
            'import json, os, select, subprocess, sys, termios, time\n'
            'from pathlib import Path\n'
            'attrs = termios.tcgetattr(0)\n'
            'attrs[3] &= ~(termios.ECHO | termios.ICANON)\n'
            'termios.tcsetattr(0, termios.TCSANOW, attrs)\n'
            'args = sys.argv[1:]\n'
            'hook_dir = next(\n'
            '    Path(args[i + 1]) for i, a in enumerate(args)\n'
            '    if a == "--add-dir" and (Path(args[i + 1]) / ".agents/hooks.json").is_file()\n'
            ')\n'
            'hooks = json.loads((hook_dir / ".agents/hooks.json").read_text())\n'
            'stop_cmd = hooks["herdr-session"]["Stop"][0]["command"]\n'
            'sys.stdout.write("BOOTED\\n")\n'
            'sys.stdout.flush()\n'
            'buf = bytearray()\n'
            'while b"partial draft" not in buf:\n'
            '    chunk = os.read(0, 1024)\n'
            '    if not chunk:\n'
            '        break\n'
            '    buf.extend(chunk)\n'
            'payload = {"hookEventName": "Stop", "conversationId": "c-draft",\n'
            '           "transcriptPath": os.environ["FAKE_TRANSCRIPT"], "fullyIdle": True}\n'
            'subprocess.run(\n'
            '    stop_cmd, shell=True, input=json.dumps(payload), text=True, check=True,\n'
            ')\n'
            'sys.stdout.write("SIGNAL_WRITTEN\\n")\n'
            'sys.stdout.flush()\n'
            'while b"\\r" not in buf and b"\\n" not in buf:\n'
            '    chunk = os.read(0, 1024)\n'
            '    if not chunk:\n'
            '        break\n'
            '    buf.extend(chunk)\n'
            'end = time.monotonic() + 0.45\n'
            'extra = bytearray()\n'
            'while time.monotonic() < end:\n'
            '    r, _, _ = select.select([0], [], [], 0.05)\n'
            '    if r:\n'
            '        extra.extend(os.read(0, 1024))\n'
            'sys.stdout.write("LINE:" + buf.decode("utf-8", errors="ignore").strip() + "\\n")\n'
            'if extra:\n'
            '    sys.stdout.write("EXTRA:" + extra.decode("utf-8", errors="ignore") + "\\n")\n'
            'sys.stdout.flush()\n',
        )
        role = self.agents / 'child-agy-draft'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'antigravity', 'model': 'gemini-3-pro', 'effort': 'high',
            'compaction': {'max_tokens': 300000},
        }), encoding='utf-8')
        env = dict(self.env, FAKE_TRANSCRIPT=str(transcript), FACTORY_HERDR_OSC_TARGET='stdout')
        env.pop('HC_TERMINAL_ID', None)

        master, process = self._spawn_pty_role('child-agy-draft', env)
        buf = bytearray()

        def wait_for(token: bytes) -> None:
            deadline = _time.monotonic() + 5.0
            while _time.monotonic() < deadline and token not in buf:
                readable, _, _ = select.select([master], [], [], 0.05)
                if master in readable:
                    buf.extend(os.read(master, 65536))
            self.assertIn(token, buf)

        wait_for(b'BOOTED')
        os.write(master, b'partial draft')
        wait_for(b'SIGNAL_WRITTEN')
        _time.sleep(0.5)
        self.assertIsNone(process.poll(), 'Compaction must not submit unfinished draft')
        os.write(master, b'\r')
        buf.extend(self._drain_pty_until_exit(master, process, timeout=5.0))
        code = process.wait(timeout=5)

        output = buf.decode('utf-8', errors='replace')
        self.assertEqual(code, 0, output)
        self.assertIn('LINE:partial draft', output)
        self.assertNotIn('/compact', output)

    def test_antigravity_pty_split_escape_large_stdout_checkpoint_and_deadline(self):
        # Arrange: exercises split bracketed paste, >2048-char trailing redraw after marker,
        # /compact <args> (not bare), CHECKPOINT-only fallback, and deadline recovery.
        import time as _time

        transcript = self.root / 'checkpoint-transcript.jsonl'
        transcript.write_text(json.dumps({
            'type': 'PLANNER_RESPONSE', 'step_index': 1,
            'input_tokens': 1000, 'cache_read_tokens': 0, 'content': 'hi',
        }) + '\n', encoding='utf-8')
        _write_executable(
            self.bin_dir / 'agy',
            '#!/usr/bin/env python3\n'
            'import json, os, subprocess, sys, termios\n'
            'from pathlib import Path\n'
            'attrs = termios.tcgetattr(0)\n'
            'attrs[3] &= ~(termios.ECHO | termios.ICANON)\n'
            'termios.tcsetattr(0, termios.TCSANOW, attrs)\n'
            'args = sys.argv[1:]\n'
            'hook_dir = next(\n'
            '    Path(args[i + 1]) for i, a in enumerate(args)\n'
            '    if a == "--add-dir" and (Path(args[i + 1]) / ".agents/hooks.json").is_file()\n'
            ')\n'
            'hooks = json.loads((hook_dir / ".agents/hooks.json").read_text())\n'
            'stop_cmd = hooks["herdr-session"]["Stop"][0]["command"]\n'
            'payload = {"hookEventName": "Stop", "conversationId": "c-chk",\n'
            '           "transcriptPath": os.environ["FAKE_TRANSCRIPT"], "fullyIdle": True}\n'
            'subprocess.run(\n'
            '    stop_cmd, shell=True, input=json.dumps(payload), text=True, check=True,\n'
            ')\n'
            'sys.stdout.write("OUT:ready\\n")\n'
            'sys.stdout.flush()\n'
            'def read_line():\n'
            '    b = bytearray()\n'
            '    while b"\\r" not in b and b"\\n" not in b:\n'
            '        c = os.read(0, 1024)\n'
            '        if not c:\n'
            '            break\n'
            '        b.extend(c)\n'
            '    return b.decode("utf-8", errors="ignore")\n'
            'read_line()\n'
            'sys.stdout.write("Nothing to compact yet." + (" " * 4096) + "\\n")\n'
            'sys.stdout.flush()\n'
            'read_line()\n'
            'with open(os.environ["FAKE_TRANSCRIPT"], "a", encoding="utf-8") as f:\n'
            '    f.write(json.dumps({"type": "CHECKPOINT", "step_index": 2}) + "\\n")\n'
            'sys.stdout.write("SILENT_CHECKPOINT_DONE\\n")\n'
            'sys.stdout.flush()\n'
            'read_line()\n'
            'sys.stdout.write("WAITING_DEADLINE\\n")\n'
            'sys.stdout.flush()\n'
            'read_line()\n',
        )
        role = self.agents / 'foreman-agy-paste'
        role.mkdir()
        (role / 'agent.json').write_text(json.dumps({
            'agent_type': 'antigravity', 'model': 'gemini-3-pro', 'effort': 'high',
        }), encoding='utf-8')
        env = dict(
            self.env,
            FAKE_TRANSCRIPT=str(transcript),
            FACTORY_HERDR_OSC_TARGET='stdout',
            FACTORY_HERDR_COMPACT_DEADLINE='0.35',
        )
        env.pop('HC_TERMINAL_ID', None)

        master, process = self._spawn_pty_role('foreman-agy-paste', env)
        buf = bytearray()

        def read_until(needle: bytes, limit: float = 5.0) -> None:
            end = _time.monotonic() + limit
            while _time.monotonic() < end and needle not in buf:
                readable, _, _ = select.select([master], [], [], 0.05)
                if master in readable:
                    buf.extend(os.read(master, 65536))
            self.assertIn(needle, buf)

        read_until(b'OUT:ready')
        # 1. Split bracketed paste across two writes + >4096-char trailing redraw after marker
        os.write(master, b'\x1b[')
        _time.sleep(0.05)
        os.write(master, b'200~/compact\x1b[201~\r')
        read_until(b'Nothing to compact yet.')
        # 2. Second bare /compact with NO text marker -> recovered via appended CHECKPOINT line
        os.write(master, b'/compact\r')
        read_until(b'SILENT_CHECKPOINT_DONE')
        _time.sleep(0.35)
        # 3. Third bare /compact with NO marker and NO checkpoint -> recovered via 0.35s deadline
        os.write(master, b'/compact\r')
        read_until(b'WAITING_DEADLINE')
        _time.sleep(0.45)
        # 4. /compact with arguments -> ordinary working (NOT title=compact), then exit
        os.write(master, b'/compact keep plan\r')
        buf.extend(self._drain_pty_until_exit(master, process, timeout=5.0))
        code = process.wait(timeout=5)

        output = buf.decode('utf-8', errors='replace')
        self.assertEqual(code, 0, output)
        oscs = _parse_osc(output)
        compact_indices = [
            i for i, item in enumerate(oscs)
            if item.get('state') == 'working' and item.get('title') == 'compact'
        ]
        # Exactly 3 bare /compact invocations (the 4th with arguments has no title=compact).
        self.assertEqual(len(compact_indices), 3, oscs)
        for idx in compact_indices:
            self.assertEqual(oscs[idx + 1]['state'], 'idle', oscs[idx:idx + 3])
        last_working = [
            item for item in oscs[compact_indices[-1] + 2:]
            if item.get('state') == 'working'
        ]
        self.assertTrue(last_working and 'title' not in last_working[0], oscs)


class ModelCatalogTests(HerdrRoleFixtures):
    def test_list_native_models_and_cli_for_all_harnesses(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.model_catalog import list_native_models

        expected = {
            'pi': ['anthropic/claude-sonnet-4-5', 'openai-codex/gpt-5.4'],
            'claude_code': ['claude-sonnet-4-5', 'claude-opus-4-6'],
            'codex': ['gpt-5.4', 'gpt-5.3-codex'],
            'opencode': ['anthropic/claude-sonnet-4-5', 'openai/gpt-5'],
            'antigravity': ['gemini-3-pro', 'orchestrator'],
        }

        for harness, models in expected.items():
            # Act
            direct = list_native_models(harness, self.workspace, self.env)
            cli = subprocess.run(
                [sys.executable, '-m', CATALOG_MODULE, harness],
                cwd=self.workspace, env=self.env, capture_output=True, text=True, timeout=30,
            )

            # Assert
            self.assertEqual(direct, models, harness)
            self.assertEqual(cli.returncode, 0, cli.stderr)
            self.assertEqual(json.loads(cli.stdout), models)

    def test_model_catalog_failures_raise_factory_error_cleanly(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.model_catalog import list_native_models

        # Act / Assert
        with self.assertRaises(FactoryError):
            list_native_models('unknown_harness', self.workspace, self.env)
        with self.assertRaises(FactoryError):
            list_native_models('pi', self.workspace, dict(self.env, FAKE_CLI_FAIL='pi'))
        with self.assertRaises(FactoryError):
            list_native_models('pi', self.workspace, dict(self.env, FAKE_PI_MODELS='bad header'))

        cli = subprocess.run(
            [sys.executable, '-m', CATALOG_MODULE, 'codex'],
            cwd=self.workspace, env=dict(self.env, FAKE_CLI_FAIL='codex'),
            capture_output=True, text=True, timeout=30,
        )
        self.assertNotEqual(cli.returncode, 0)
        self.assertNotIn('Traceback', cli.stderr)


class HerdrDelegationSkillTests(unittest.TestCase):
    def test_skill_has_valid_frontmatter_column_limit_and_hc_protocol(self):
        # Arrange
        skill_path = resource_root() / 'herdr/skills/herdr-delegation/SKILL.md'

        # Act
        self.assertTrue(skill_path.is_file(), f'Missing {skill_path}')
        text = skill_path.read_text(encoding='utf-8')
        lines = text.splitlines()

        # Assert
        self.assertEqual(lines[0], '---')
        end = lines.index('---', 1)
        frontmatter = '\n'.join(lines[1:end])
        self.assertIn('name: herdr-delegation', frontmatter)
        self.assertIn('description:', frontmatter)
        for number, line in enumerate(lines, start=1):
            self.assertLessEqual(len(line), 100, f'Line {number} exceeds 100 columns: {line!r}')
        for snippet in (
            '$FACTORY_HERDR_LAUNCH',
            '--list',
            'hc run --bg',
            'hc read',
            'hc send',
            'hc wait',
            '<hc from=',
            'hc get',
            '--resume',
            'hc kill',
            'hc rm',
        ):
            self.assertIn(snippet, text)


if __name__ == '__main__':
    unittest.main()
