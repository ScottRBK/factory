"""Stage 2 tests: multi-harness Feature Owner & Research on Herdr."""
import asyncio
import inspect
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

import fake_hc
from contracts.tools import ToolInstallerContract
from profile_support import COMMAND, install_grill_skill
from test_herdr_launcher import FAKE_CLI
from test_init import GH as INIT_GH

from forgetful_factory.agents.adapters.herdr.client import HerdrClient
from forgetful_factory.agents.adapters.herdr.launcher import herdr_role_launcher
from forgetful_factory.agents.adapters.pi.agent_definitions import read_definition
from forgetful_factory.agents.model import InitialAgentChoices, validate_initial_agents
from forgetful_factory.planning.model import ForgetfulConnection
from forgetful_factory.runtime.model import RuntimeSettings
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resources import resource_root

ROOT = Path(__file__).resolve().parents[1]
FAKE_HC_SCRIPT = Path(inspect.getsourcefile(fake_hc)).resolve()
REAL_HC = shutil.which('hc')
LAUNCHER_MODULE = 'forgetful_factory.agents.adapters.herdr.launcher'

AGY_WITH_HOOK = r'''#!/usr/bin/env python3
import json
import os
import subprocess
import sys
from pathlib import Path

args = sys.argv[1:]
log_path = os.environ.get('FAKE_CLI_LOG')
if log_path:
    with open(log_path, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({
            'name': 'agy',
            'args': args,
            'cwd': os.getcwd(),
            'env': dict(os.environ),
        }) + '\n')

if args == ['models']:
    print('gemini-3-pro-high\tGemini 3 Pro (High)\ngemini-3-pro-low\tGemini 3 Pro (Low)\n')
    sys.exit(0)

if '--add-dir' in args:
    for idx, token in enumerate(args):
        if token == '--add-dir' and idx + 1 < len(args):
            hooks_file = Path(args[idx + 1]) / '.agents' / 'hooks.json'
            if hooks_file.is_file():
                cfg = json.loads(hooks_file.read_text(encoding='utf-8'))
                for group in cfg.values():
                    if not isinstance(group, dict):
                        continue
                    for handler in group.get('SessionStart', []):
                        payload = {
                            'hookEventName': 'SessionStart',
                            'conversationId': os.environ.get(
                                'FAKE_AGY_CONV_ID', 'agy-conv-9001',
                            ),
                            'cwd': os.getcwd(),
                        }
                        res = subprocess.run(
                            handler['command'],
                            shell=True,
                            input=json.dumps(payload),
                            capture_output=True,
                            text=True,
                            check=True,
                        )
                        json.loads(res.stdout)
sys.exit(0)
'''


def _write_exe(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding='utf-8')
    path.chmod(0o755)
    return path


class AgentDefinitionMultiHarnessTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def _write_def(self, name: str, agent: dict, roster: dict | None = None) -> Path:
        path = self.root / name / 'agent.json'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            'agent': agent,
            'roster': roster or {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        return path

    def test_read_definition_supports_opencode_null_and_omitted_effort_and_can_delegate(self):
        # Arrange
        opencode_null = self._write_def('oc-null', {
            'name': 'feature-owner',
            'description': 'Plan and own a feature',
            'agent_type': 'opencode',
            'model': 'anthropic/claude-sonnet-4-5',
            'effort': None,
            'cwd': '.',
            'can_delegate': True,
            'resources': {'skills': ['./skills']},
        })
        opencode_omitted = self._write_def('oc-omitted', {
            'name': 'research',
            'description': 'Gather facts',
            'agent_type': 'opencode',
            'model': 'openai/gpt-5',
            'can_delegate': False,
        })

        # Act
        loaded_null = read_definition(opencode_null)
        loaded_omitted = read_definition(opencode_omitted)

        # Assert
        self.assertIsNone(loaded_null['agent']['effort'])
        self.assertIs(loaded_null['agent']['can_delegate'], True)
        self.assertNotIn('effort', loaded_omitted['agent'])
        self.assertIs(loaded_omitted['agent']['can_delegate'], False)

    def test_read_definition_rejects_missing_effort_for_effort_harnesses_and_bad_types(self):
        # Arrange
        cases = (
            {
                'name': 'owner', 'description': 'Own', 'agent_type': 'pi',
                'model': 'provider/model', 'effort': None,
            },
            {
                'name': 'owner', 'description': 'Own', 'agent_type': 'claude_code',
                'model': 'claude-sonnet-4-5',
            },
            {
                'name': 'owner', 'description': 'Own', 'agent_type': 'opencode',
                'model': 'openai/gpt-5', 'effort': 'high',
            },
            {
                'name': 'owner', 'description': 'Own', 'agent_type': 'codex',
                'model': 'gpt-5.4', 'effort': 'high', 'can_delegate': 'yes',
            },
        )

        # Act / Assert
        for index, agent in enumerate(cases):
            with self.subTest(index=index):
                path = self._write_def(f'bad-{index}', agent)
                with self.assertRaises(FactoryError):
                    read_definition(path)


class MultiHarnessLauncherResumeTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.workspace = self.root / 'workspace'
        self.agents = self.workspace / '.factory/agents'
        self.agents.mkdir(parents=True)
        self.bin_dir = self.root / 'bin'
        self.bin_dir.mkdir()
        for name in ('pi', 'claude', 'codex', 'opencode'):
            _write_exe(self.bin_dir / name, FAKE_CLI)
        _write_exe(self.bin_dir / 'agy', AGY_WITH_HOOK)
        _write_exe(self.bin_dir / 'hc', '#!/bin/sh\nexit 1\n')
        self.log = self.root / 'cli.jsonl'
        self.env = dict(os.environ)
        self.env['PATH'] = f'{self.bin_dir}{os.pathsep}{os.environ.get("PATH", "")}'
        self.env['FAKE_CLI_LOG'] = str(self.log)
        self.env['HC_SESSION'] = f'ff-owner-unit-{uuid.uuid4().hex[:8]}'
        self.env['HC_TERMINAL_ID'] = 't-owner-1'
        for var in (
            'FACTORY_AGENT_DEPTH', 'FACTORY_MAX_AGENT_DEPTH', 'FACTORY_AGENT_CAN_DELEGATE',
            'FACTORY_DEFAULT_HARNESS', 'FACTORY_DEFAULT_MODEL', 'FACTORY_DEFAULT_EFFORT',
            'FACTORY_WORKSPACE', 'FACTORY_HERDR_LAUNCH', 'FACTORY_HERDR_EVENTS_FILE',
            'FACTORY_HERDR_OSC_TARGET', 'FACTORY_HERDR_SESSION_FILE', 'FACTORY_AGENT_SESSION_ID',
            'CLAUDECODE',
        ):
            self.env.pop(var, None)

    def _run_launcher(self, *args: str, env: dict[str, str] | None = None):
        return subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, *args],
            cwd=self.workspace,
            env=self.env if env is None else env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def _events(self) -> list[dict]:
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text(encoding='utf-8').splitlines()]

    def test_cold_resume_tracks_sessions_and_flags_across_all_five_harnesses(self):
        # Arrange
        cases = (
            ('pi', 'pi', 'anthropic/claude-sonnet-4-5', 'high', '--session-id', 'pi-native-1'),
            ('claude_code', 'claude', 'claude-sonnet-4-5', 'medium', '--resume', 'claude-native-1'),
            ('codex', 'codex', 'gpt-5.4', 'xhigh', 'resume', 'codex-thread-1'),
            ('opencode', 'opencode', 'anthropic/claude-sonnet-4-5', None,
             '--session', 'oc-native-1'),
            ('antigravity', 'agy', 'gemini-3-pro', 'high', '--conversation', 'agy-conv-9001'),
        )
        for harness, binary, model, effort, resume_flag, expected_native in cases:
            with self.subTest(harness=harness):
                role_dir = self.agents / f'owner-{harness}'
                (role_dir / 'skills/feature-owner').mkdir(parents=True)
                (role_dir / 'AGENTS.md').write_text('# Owner\nOwn feature.\n', encoding='utf-8')
                (role_dir / 'skills/feature-owner/SKILL.md').write_text(
                    '---\nname: feature-owner\ndescription: Own\n---\n', encoding='utf-8',
                )
                (role_dir / 'agent.json').write_text(json.dumps({
                    'agent': {
                        'name': f'owner-{harness}',
                        'description': 'Own feature',
                        'agent_type': harness,
                        'model': model,
                        'effort': effort,
                        'cwd': '.',
                        'resources': {'skills': ['./skills']},
                    },
                    'roster': {'enabled': False, 'roles': []},
                }), encoding='utf-8')

                # Act
                fresh = self._run_launcher(
                    f'owner-{harness}', '--workspace', str(self.workspace),
                    env=dict(self.env, FACTORY_DEFAULT_EFFORT='high'),
                )
                calls = [e for e in self._events() if e.get('name') == binary]
                agent_session_id = calls[-1]['env']['FACTORY_AGENT_SESSION_ID']
                session_file = (
                    self.workspace / f'.factory/runtime/herdr/sessions/{agent_session_id}.json'
                )
                saved_record = json.loads(session_file.read_text(encoding='utf-8'))
                resumed = self._run_launcher(
                    f'owner-{harness}', '--workspace', str(self.workspace),
                    '--resume', agent_session_id,
                )
                resume_call = [e for e in self._events() if e.get('name') == binary][-1]

                # Assert
                self.assertEqual(fresh.returncode, 0, fresh.stderr)
                self.assertEqual(resumed.returncode, 0, resumed.stderr)
                self.assertEqual(stat.S_IMODE(session_file.stat().st_mode), 0o600)
                self.assertEqual(saved_record['agent_session_id'], agent_session_id)
                self.assertEqual(saved_record['harness'], harness)
                self.assertEqual(saved_record['hc_terminal_id'], 't-owner-1')
                self.assertEqual(saved_record['native_session_id'], expected_native)
                self.assertEqual(resume_call['env']['FACTORY_AGENT_SESSION_ID'], agent_session_id)
                self.assertIn(resume_flag, resume_call['args'])
                self.assertIn(expected_native, resume_call['args'])
                if harness == 'opencode':
                    self.assertNotIn('--effort', resume_call['args'])

    def test_claude_local_cwd_loads_agents_md_when_claude_md_absent_and_avoids_duplication(self):
        # Arrange: role dir without CLAUDE.md, then with CLAUDE.md bridge
        role_dir = self.agents / 'feature-owner'
        (role_dir / 'skills/feature-owner').mkdir(parents=True)
        (role_dir / 'AGENTS.md').write_text(
            '# Owner\nLOCAL_ROLE_GUIDANCE_TOKEN\n', encoding='utf-8',
        )
        skill = role_dir / 'skills/feature-owner/SKILL.md'
        skill.write_text('---\nname: feature-owner\ndescription: Own\n---\n', encoding='utf-8')
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code',
            'model': 'claude-sonnet-4-5',
            'effort': 'high',
            'cwd': '.',
        }), encoding='utf-8')

        # Act 1: no CLAUDE.md in role_dir -> --append-system-prompt includes AGENTS.md AND skill
        no_bridge = self._run_launcher('feature-owner', '--workspace', str(self.workspace))
        first_call = [e for e in self._events() if e.get('name') == 'claude'][-1]
        first_prompt = first_call['args'][first_call['args'].index('--append-system-prompt') + 1]

        # Act 2: CLAUDE.md present -> --append-system-prompt still includes skill, avoids AGENTS dup
        (role_dir / 'CLAUDE.md').write_text('@AGENTS.md\n', encoding='utf-8')
        with_bridge = self._run_launcher('feature-owner', '--workspace', str(self.workspace))
        second_call = [e for e in self._events() if e.get('name') == 'claude'][-1]
        second_prompt = second_call['args'][second_call['args'].index('--append-system-prompt') + 1]

        # Assert
        self.assertEqual(no_bridge.returncode, 0, no_bridge.stderr)
        self.assertEqual(with_bridge.returncode, 0, with_bridge.stderr)
        self.assertIn('LOCAL_ROLE_GUIDANCE_TOKEN', first_prompt)
        self.assertIn(str(skill), first_prompt)
        self.assertNotIn('LOCAL_ROLE_GUIDANCE_TOKEN', second_prompt)
        self.assertIn(str(skill), second_prompt)

    def test_resume_rejects_mismatched_harness_without_overwriting_session_file(self):
        # Arrange
        role_dir = self.agents / 'owner-switch'
        role_dir.mkdir(parents=True)
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'effort': 'high',
        }), encoding='utf-8')
        fresh = self._run_launcher('owner-switch', '--workspace', str(self.workspace))
        self.assertEqual(fresh.returncode, 0, fresh.stderr)
        sid = [e for e in self._events() if e.get('name') == 'claude'][-1]['env'][
            'FACTORY_AGENT_SESSION_ID'
        ]
        session_path = self.workspace / f'.factory/runtime/herdr/sessions/{sid}.json'
        before = json.loads(session_path.read_text(encoding='utf-8'))
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'codex', 'model': 'gpt-5.4', 'effort': 'high',
        }), encoding='utf-8')

        # Act
        mismatched = self._run_launcher(
            'owner-switch', '--workspace', str(self.workspace), '--resume', sid,
        )

        # Assert
        self.assertNotEqual(mismatched.returncode, 0)
        self.assertIn('harness', mismatched.stderr.lower())
        after = json.loads(session_path.read_text(encoding='utf-8'))
        self.assertEqual(after, before)
        self.assertEqual(after['harness'], 'claude_code')

    def test_opencode_plugin_ignores_child_subagent_sessions_and_preserves_root_session(self):
        # Arrange: custom opencode fake driving root session + child subagent with parentID
        _write_exe(
            self.bin_dir / 'opencode',
            '''#!/usr/bin/env python3
import json, os, shutil, subprocess, sys
cfg = json.loads(os.environ['OPENCODE_CONFIG_CONTENT'])
plugin_uri = cfg['plugin'][0]
node = shutil.which('node')
assert node
driver = f"""
const mod = await import({json.dumps('__URI__')}.replace('__URI__', {repr('')} + plugin_uri));
"""
'''.split('driver =')[0]
            + '''driver = (
    f'const mod = await import({json.dumps(plugin_uri)});\\n'
    'const plugin = await mod.default();\\n'
    'const send = (type, properties) => plugin.event({ event: { type, properties } });\\n'
    'await send("session.created", { info: { id: "oc-root-42" } });\\n'
    'await send("session.status", { sessionID: "oc-root-42", status: { type: "busy" } });\\n'
    'await send("session.created", { info: { id: "oc-child-99", parentID: "oc-root-42" } });\\n'
    'await send("message.updated", { info: { id: "m-child", sessionID: "oc-child-99", '
    'role: "assistant" } });\\n'
    'await send("message.part.updated", { part: { id: "p-child", messageID: "m-child", '
    'sessionID: "oc-child-99", type: "text", text: "Child subagent text", '
    'time: { end: 1 } } });\\n'
    'await send("session.idle", { sessionID: "oc-child-99" });\\n'
    'await send("message.updated", { info: { id: "m-root", sessionID: "oc-root-42", '
    'role: "assistant" } });\\n'
    'await send("message.part.updated", { part: { id: "p-root", messageID: "m-root", '
    'sessionID: "oc-root-42", type: "text", text: "Root final text", '
    'time: { end: 1 } } });\\n'
    'await send("session.idle", { sessionID: "oc-root-42" });\\n'
)
subprocess.run([node, '--input-type=module', '-e', driver], check=True)
if os.environ.get('FAKE_CLI_LOG'):
    with open(os.environ['FAKE_CLI_LOG'], 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({'name': 'opencode', 'env': dict(os.environ)}) + '\\n')
''',
        )
        role_dir = self.agents / 'oc-owner'
        role_dir.mkdir(parents=True)
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'opencode', 'model': 'anthropic/claude-sonnet-4-5',
        }), encoding='utf-8')
        events_file = self.root / 'oc-events.jsonl'

        # Act
        res = self._run_launcher(
            'oc-owner', '--workspace', str(self.workspace),
            '--events-file', str(events_file),
        )

        # Assert
        self.assertEqual(res.returncode, 0, res.stderr)
        sid = [e for e in self._events() if e.get('name') == 'opencode'][-1]['env'][
            'FACTORY_AGENT_SESSION_ID'
        ]
        saved = json.loads(
            (self.workspace / f'.factory/runtime/herdr/sessions/{sid}.json').read_text(
                encoding='utf-8',
            )
        )
        events = [
            json.loads(line) for line in events_file.read_text(encoding='utf-8').splitlines()
        ]
        self.assertEqual(saved['native_session_id'], 'oc-root-42')
        self.assertEqual([e['text'] for e in events if e['kind'] == 'text'], ['Root final text'])

    def test_resume_prefers_saved_cwd_over_role_cwd_and_refuses_unrecorded_codex_or_agy_id(self):
        # Arrange: role with default cwd='.' launched initially with explicit --cwd worktree
        worktree = self.root / 'feature-worktree'
        worktree.mkdir()
        role_dir = self.agents / 'claude-worker'
        role_dir.mkdir(parents=True)
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code',
            'model': 'claude-sonnet-4-5',
            'effort': 'high',
            'cwd': '.',
        }), encoding='utf-8')
        # Stub codex and agy that exit BEFORE firing any turn/hook
        _write_exe(
            self.bin_dir / 'codex',
            '#!/usr/bin/env python3\nimport json, os, sys\n'
            'open(os.environ["FAKE_CLI_LOG"], "a").write(json.dumps({'
            '"name": "codex", "env": dict(os.environ)}) + "\\n")\n',
        )
        _write_exe(
            self.bin_dir / 'agy',
            '#!/usr/bin/env python3\nimport json, os, sys\n'
            'open(os.environ["FAKE_CLI_LOG"], "a").write(json.dumps({'
            '"name": "agy", "env": dict(os.environ)}) + "\\n")\n',
        )
        for harness, binary, model in (('codex', 'codex', 'gpt-5.4'),
                                       ('antigravity', 'agy', 'gemini-3-pro')):
            early = self.agents / f'early-{harness}'
            early.mkdir(parents=True)
            (early / 'agent.json').write_text(json.dumps({
                'agent_type': harness, 'model': model, 'effort': 'high',
            }), encoding='utf-8')

        # Act
        fresh_claude = self._run_launcher(
            'claude-worker', '--workspace', str(self.workspace), '--cwd', str(worktree),
        )
        claude_sid = [e for e in self._events() if e.get('name') == 'claude'][-1]['env'][
            'FACTORY_AGENT_SESSION_ID'
        ]
        resumed_claude = self._run_launcher(
            'claude-worker', '--workspace', str(self.workspace), '--resume', claude_sid,
        )
        resumed_call = [e for e in self._events() if e.get('name') == 'claude'][-1]

        fresh_codex = self._run_launcher('early-codex', '--workspace', str(self.workspace))
        codex_sid = [e for e in self._events() if e.get('name') == 'codex'][-1]['env'][
            'FACTORY_AGENT_SESSION_ID'
        ]
        bad_codex_resume = self._run_launcher(
            'early-codex', '--workspace', str(self.workspace), '--resume', codex_sid,
        )

        fresh_agy = self._run_launcher('early-antigravity', '--workspace', str(self.workspace))
        agy_sid = [e for e in self._events() if e.get('name') == 'agy'][-1]['env'][
            'FACTORY_AGENT_SESSION_ID'
        ]
        bad_agy_resume = self._run_launcher(
            'early-antigravity', '--workspace', str(self.workspace), '--resume', agy_sid,
        )

        # Assert
        self.assertEqual(fresh_claude.returncode, 0, fresh_claude.stderr)
        self.assertEqual(resumed_claude.returncode, 0, resumed_claude.stderr)
        self.assertEqual(resumed_call['cwd'], str(worktree))
        self.assertEqual(fresh_codex.returncode, 0, fresh_codex.stderr)
        self.assertNotEqual(bad_codex_resume.returncode, 0)
        self.assertIn('no recorded native session id', bad_codex_resume.stderr.lower())
        self.assertEqual(fresh_agy.returncode, 0, fresh_agy.stderr)
        self.assertNotEqual(bad_agy_resume.returncode, 0)
        self.assertIn('no recorded native session id', bad_agy_resume.stderr.lower())

    def test_fake_hc_refuses_concurrent_resume_and_unparented_or_stale_terminal_launches(self):
        # Arrange: wire fake_hc into self.bin_dir with isolated XDG_RUNTIME_DIR & HC_SESSION
        runtime_dir = self.root / 'hc-runtime'
        runtime_dir.mkdir()
        hc_env = {
            **self.env,
            'XDG_RUNTIME_DIR': str(runtime_dir),
            'XDG_STATE_HOME': str(runtime_dir),
        }
        control = fake_hc.FakeHcControl(hc_env['HC_SESSION'], runtime_dir)
        self.addCleanup(control.stop_server)
        _write_exe(
            self.bin_dir / 'hc',
            f'#!{sys.executable}\nimport os, sys\n'
            f'os.execv({sys.executable!r}, [{sys.executable!r}, "-u", '
            f'{str(FAKE_HC_SCRIPT)!r}, *sys.argv[1:]])\n',
        )
        foreman_dir = self.agents / 'foreman'
        foreman_dir.mkdir(parents=True)
        (foreman_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'effort': 'high',
        }), encoding='utf-8')
        owner_dir = self.agents / 'feature-owner'
        owner_dir.mkdir(parents=True)
        (owner_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'effort': 'high',
            'can_delegate': False,
        }), encoding='utf-8')
        worker_dir = self.agents / 'worker'
        worker_dir.mkdir(parents=True)
        (worker_dir / 'agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'effort': 'high',
        }), encoding='utf-8')
        # Interactive fake claude that waits until stdin receives EXIT
        _write_exe(
            self.bin_dir / 'claude',
            '''#!/usr/bin/env python3
import json, os, subprocess, sys
from pathlib import Path
args = sys.argv[1:]
settings = json.loads(Path(args[args.index('--settings') + 1]).read_text(encoding='utf-8'))
cmd = settings['hooks']['SessionStart'][0]['hooks'][0]['command']
subprocess.run(cmd, shell=True, input=json.dumps({
    'hook_event_name': 'SessionStart', 'session_id': 'claude-live-1',
}), text=True, check=True)
if os.environ.get('FAKE_CLI_LOG'):
    with open(os.environ['FAKE_CLI_LOG'], 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({'name': 'claude', 'env': dict(os.environ)}) + '\\n')
print('READY:' + os.environ['FACTORY_AGENT_SESSION_ID'], flush=True)
for line in sys.stdin:
    if 'EXIT' in line:
        break
''',
        )
        launcher = herdr_role_launcher(self.workspace, sys.executable)

        async def _run_and_read(
            control_obj, client_obj, *, argv, cwd, env, name, parent=None, no_parent=False,
        ):
            params = {
                'argv': argv, 'cwd': str(cwd), 'env': env, 'name': name, 'wait': False,
            }
            if parent is not None:
                params['parent'] = parent
            if no_parent:
                params['no_parent'] = True
            control_obj.call('terminal.run', **params)
            info: dict = {}
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline:
                info = await client_obj.get_terminal(name)
                if info['state'] == 'finished':
                    break
                await asyncio.sleep(0.05)
            screen = control_obj.call('terminal.read', terminal=name, lines=20)['text']
            return info, screen

        async def exercise():
            async with HerdrClient(
                self.workspace, session=hc_env['HC_SESSION'], env=hc_env,
            ) as client:
                foreman_target = await client.run_terminal(
                    [str(launcher), 'foreman', '--root'],
                    str(foreman_dir),
                    env=hc_env,
                    name='foreman',
                    no_parent=True,
                )
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    if 'READY:' in await client.read_terminal(foreman_target, lines=20):
                        break
                    await asyncio.sleep(0.05)

                owner_target = await client.run_terminal(
                    [str(launcher), 'feature-owner'],
                    str(owner_dir),
                    env={k: v for k, v in hc_env.items() if k != 'HC_TERMINAL_ID'},
                    parent=foreman_target.terminal_id,
                    name='fo-live',
                )
                owner_screen = ''
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    owner_screen = await client.read_terminal(owner_target, lines=20)
                    if 'READY:' in owner_screen:
                        break
                    await asyncio.sleep(0.05)
                self.assertIn('READY:', owner_screen)
                owner_sid = [
                    line.split('READY:')[1].strip()
                    for line in owner_screen.splitlines()
                    if 'READY:' in line
                ][0]
                clean_env = {k: v for k, v in hc_env.items() if k != 'HC_TERMINAL_ID'}

                # 1. Concurrent --resume inside a valid parented hc terminal -> refused!
                concurrent_info, concurrent_screen = await _run_and_read(
                    control, client,
                    argv=[str(launcher), 'feature-owner', '--resume', owner_sid],
                    cwd=owner_dir, env=clean_env,
                    parent=foreman_target.terminal_id, name='fo-concurrent',
                )

                # 1b. Forged HC_TERMINAL_ID + forged FACTORY_AGENT_DEPTH=0 -> refused!
                forged = subprocess.run(
                    [str(launcher), 'feature-owner', '--resume', owner_sid],
                    cwd=self.workspace,
                    env=dict(hc_env, FACTORY_AGENT_DEPTH='0', HC_TERMINAL_ID='t999'),
                    capture_output=True, text=True, timeout=15,
                )

                # 1c. Child of can_delegate=False owner forging depth=0 & can_delegate=1 -> refused!
                bypass_info, bypass_screen = await _run_and_read(
                    control, client,
                    argv=[str(launcher), 'worker'],
                    cwd=worker_dir,
                    env={**hc_env, 'FACTORY_AGENT_DEPTH': '0', 'FACTORY_AGENT_CAN_DELEGATE': '1'},
                    parent=owner_target.terminal_id, name='worker-bypass',
                )

                # 1d. Unflagged foreman without --root inside initialized hc core -> refused!
                hijack_info, hijack_screen = await _run_and_read(
                    control, client,
                    argv=[str(launcher), 'foreman'],
                    cwd=foreman_dir, env=clean_env,
                    no_parent=True, name='foreman-hijack',
                )

                # 1e. Child hc terminal with --root -> refused!
                child_root_info, child_root_screen = await _run_and_read(
                    control, client,
                    argv=[str(launcher), 'foreman', '--root'],
                    cwd=foreman_dir, env=clean_env,
                    parent=foreman_target.terminal_id, name='foreman-child-root',
                )

                # 2. Unparented `terminal.run` (`no_parent=True`) without FACTORY_AGENT_DEPTH
                escape_info, escape_screen = await _run_and_read(
                    control, client,
                    argv=[str(launcher), 'feature-owner'],
                    cwd=owner_dir, env=clean_env,
                    no_parent=True, name='fo-escape',
                )

                # 3. Stale terminals/<parent>.json created_ms mismatch -> refused!
                foreman_policy_file = (
                    self.workspace
                    / f'.factory/runtime/herdr/terminals/{foreman_target.terminal_id}.json'
                )
                tampered = json.loads(foreman_policy_file.read_text(encoding='utf-8'))
                tampered['created_ms'] = tampered['created_ms'] - 99999
                foreman_policy_file.write_text(json.dumps(tampered), encoding='utf-8')
                foreman_policy_file.chmod(0o600)
                stale_info, stale_screen = await _run_and_read(
                    control, client,
                    argv=[str(launcher), 'feature-owner'],
                    cwd=owner_dir, env=clean_env,
                    parent=foreman_target.terminal_id, name='fo-stale',
                )

                await client.send_text(owner_target, 'EXIT')
                await client.send_text(foreman_target, 'EXIT')
                return (
                    concurrent_info, concurrent_screen, forged,
                    bypass_info, bypass_screen,
                    hijack_info, hijack_screen,
                    child_root_info, child_root_screen,
                    escape_info, escape_screen, stale_info, stale_screen,
                    owner_sid,
                )

        (
            concurrent_info, concurrent_screen, forged,
            bypass_info, bypass_screen,
            hijack_info, hijack_screen,
            child_root_info, child_root_screen,
            escape_info, escape_screen, stale_info, stale_screen,
            owner_sid,
        ) = asyncio.run(exercise())

        # Assert
        self.assertEqual(concurrent_info.get('state'), 'finished')
        self.assertNotEqual(concurrent_info.get('exit_code'), 0)
        self.assertIn('still live', concurrent_screen.lower())
        self.assertNotEqual(forged.returncode, 0)
        self.assertIn('refusing unparented child role launch', forged.stderr.lower())
        self.assertEqual(bypass_info.get('state'), 'finished')
        self.assertNotEqual(bypass_info.get('exit_code'), 0)
        self.assertIn('can_delegate=false', bypass_screen.lower())
        self.assertEqual(hijack_info.get('state'), 'finished')
        self.assertNotEqual(hijack_info.get('exit_code'), 0)
        self.assertIn('refusing unparented child role launch', hijack_screen.lower())
        self.assertEqual(child_root_info.get('state'), 'finished')
        self.assertNotEqual(child_root_info.get('exit_code'), 0)
        self.assertIn('child hc terminal', child_root_screen.lower())
        self.assertEqual(escape_info.get('state'), 'finished')
        self.assertNotEqual(escape_info.get('exit_code'), 0)
        self.assertIn('refusing unparented child role launch', escape_screen.lower())
        self.assertEqual(stale_info.get('state'), 'finished')
        self.assertNotEqual(stale_info.get('exit_code'), 0)
        self.assertIn('refusing unparented child role launch', stale_screen.lower())

        # 4. --resume when hc server is unreachable & saved_session has hc_core_id -> fail closed!
        control.stop_server()
        _write_exe(self.bin_dir / 'hc', '#!/bin/sh\nexit 1\n')
        no_tid_env = {k: v for k, v in hc_env.items() if k != 'HC_TERMINAL_ID'}
        uncertain_resume = subprocess.run(
            [str(launcher), 'feature-owner', '--resume', owner_sid],
            cwd=self.workspace,
            env={**no_tid_env, 'FACTORY_AGENT_DEPTH': '0'},
            capture_output=True, text=True, timeout=15,
        )
        self.assertNotEqual(uncertain_resume.returncode, 0)
        self.assertIn('liveness is uncertain', uncertain_resume.stderr.lower())


class HarnessCliInstallContractTests(ToolInstallerContract, unittest.TestCase):
    missing_on_bare_host = ('claude', 'codex', 'opencode', 'agy')

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name) / 'factory'
        self.workspace.mkdir()
        self.bin = Path(temporary.name) / 'bin'
        self.bin.mkdir()
        env = patch.dict(os.environ, {'PATH': str(self.bin)})
        env.start()
        self.addCleanup(env.stop)

    def installer(self):
        from forgetful_factory.agents.adapters.herdr.cli_install import HarnessCliInstall

        return HarnessCliInstall(self.workspace)

    def arrange_installed(self):
        for name in ('claude', 'codex', 'opencode', 'agy'):
            _write_exe(self.bin / name, '#!/bin/sh\nexit 0\n')

    def test_filters_and_deduplicates_selected_non_pi_harnesses(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.cli_install import HarnessCliInstall
        from forgetful_factory.cli.bootstrap import build_tools

        _write_exe(self.bin / 'codex', '#!/bin/sh\nexit 0\n')
        conn = ForgetfulConnection(database=str(self.workspace / 'forgetful.db'))
        herdr = RuntimeSettings(kind='herdr')

        # Act
        selected = HarnessCliInstall(self.workspace, ('pi', 'claude_code', 'codex', 'claude_code'))
        pi_only_tools = build_tools(self.workspace, conn, runtime=herdr, harnesses=('pi',))
        mixed_tools = build_tools(
            self.workspace, conn, runtime=herdr, harnesses=('pi', 'claude_code', 'antigravity'),
        )

        # Assert
        self.assertEqual(selected.absent(), ['claude'])
        self.assertEqual([type(t).__name__ for t in pi_only_tools],
                         ['PiInstall', 'HerdrInstall', 'ForgetfulInstall'])
        self.assertEqual([type(t).__name__ for t in mixed_tools],
                         ['PiInstall', 'HerdrInstall', 'ForgetfulInstall', 'HarnessCliInstall'])


class ValidateInitialAgentsMultiHarnessTests(unittest.TestCase):
    def test_tmux_default_rejects_non_pi_owners_and_herdr_mode_validates_harnesses(self):
        # Arrange
        claude_owner = InitialAgentChoices(
            'provider/model', 'high',
            feature_owner_agent_model='claude-sonnet-4-5',
            feature_owner_agent_effort='high',
            feature_owner_agent_harness='claude_code',
        )
        opencode_owner = InitialAgentChoices(
            'provider/model', 'high',
            feature_owner_agent_model='anthropic/claude-sonnet-4-5',
            feature_owner_agent_effort=None,
            feature_owner_agent_harness='opencode',
        )
        mismatched_research = InitialAgentChoices(
            'provider/model', 'high',
            feature_owner_agent_model='claude-sonnet-4-5',
            feature_owner_agent_effort='high',
            feature_owner_agent_harness='claude_code',
            research_agent_harness='codex',
        )
        opencode_with_effort = InitialAgentChoices(
            'provider/model', 'high',
            feature_owner_agent_model='anthropic/claude-sonnet-4-5',
            feature_owner_agent_effort='high',
            feature_owner_agent_harness='opencode',
        )

        # Act / Assert
        with self.assertRaisesRegex(FactoryError, 'must be pi'):
            validate_initial_agents(claude_owner)
        validate_initial_agents(claude_owner, allow_non_pi_owners=True)
        validate_initial_agents(opencode_owner, allow_non_pi_owners=True)
        with self.assertRaisesRegex(FactoryError, 'research.*model'):
            validate_initial_agents(mismatched_research, allow_non_pi_owners=True)
        with self.assertRaisesRegex(FactoryError, 'opencode'):
            validate_initial_agents(opencode_with_effort, allow_non_pi_owners=True)


class HerdrInitMultiHarnessCliTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.grill_skill = install_grill_skill(self.root)
        _write_exe(self.bin / 'hc', '#!/bin/sh\nexit 0\n')
        _write_exe(self.bin / 'tmux', '#!/bin/sh\nexit 0\n')
        _write_exe(self.bin / 'forgetful', COMMAND)
        _write_exe(self.bin / 'gh', INIT_GH)
        for name in ('pi', 'claude', 'codex', 'opencode', 'agy'):
            _write_exe(self.bin / name, FAKE_CLI)
        self.gh_state = self.root / 'gh-state.json'
        self.gh_state.write_text('{}', encoding='utf-8')
        self.pi_home = self.root / 'pi-home'
        self.pi_home.mkdir()
        self.env = {
            **os.environ,
            'PYTHONPATH': str(ROOT / 'src'),
            'PATH': f'{self.bin}{os.pathsep}{os.environ.get("PATH", "")}',
            'GH_STATE': str(self.gh_state),
            'PI_CODING_AGENT_DIR': str(self.pi_home),
            'XDG_STATE_HOME': str(self.root / 'state'),
            'FAKE_PI_MODELS': (
                'provider  model  context  max-out  thinking  images\n'
                'provider  model  128000  8192  yes  yes\n'
                'anthropic  claude-sonnet-4-5  200000  8192  yes  yes'
            ),
        }
        for key in ('PI_AGENT_SHELL_CHILD', 'PI_AGENT_SHELL_DEPTH', 'PI_AGENT_SHELL_MAX_DEPTH',
                    'FACTORY_AGENT_DEPTH'):
            self.env.pop(key, None)

    def _repo(self, name: str = 'app') -> Path:
        repo = self.root / name
        repo.mkdir()
        subprocess.run(['git', '-C', str(repo), 'init', '-q'], check=True)
        subprocess.run(
            ['git', '-C', str(repo), 'remote', 'add', 'origin', 'git@github.com:team/app.git'],
            check=True,
        )
        return repo

    def _init(self, cwd: Path, *args: str, stdin: str = '1\ny\n', runtime: str | None = 'herdr',
              planning_only: bool = True):
        cmd = [
            sys.executable, '-P', '-m', 'forgetful_factory', 'init',
            '--repo', '.', '--label', 'factory',
            '--foreman-model', 'provider/model', '--foreman-effort', 'high',
            '--forgetful-instance', 'local', '--forgetful-project', '12',
            '--share-pi-profile', '--grill-me-skill', str(self.grill_skill),
            *args,
        ]
        if runtime is not None:
            cmd.extend(['--runtime', runtime])
        if planning_only:
            cmd.append('--planning-only')
        return subprocess.run(cmd, cwd=cwd, env=self.env, input=stdin, capture_output=True,
                              text=True, timeout=20)

    def test_init_herdr_provisions_claude_owner_and_inherited_research_with_claude_md(self):
        # Arrange
        repo = self._repo()

        # Act
        res = self._init(
            repo,
            '--feature-owner-harness', 'claude_code',
            '--feature-owner-model', 'claude-sonnet-4-5',
            '--feature-owner-effort', 'high',
        )

        # Assert
        self.assertEqual(res.returncode, 0, res.stderr)
        agents = repo / '.factory/agents'
        owner_doc = read_definition(agents / 'feature-owner/agent.json')
        research_doc = read_definition(agents / 'research/agent.json')
        self.assertEqual(owner_doc['agent']['agent_type'], 'claude_code')
        self.assertEqual(owner_doc['agent']['model'], 'claude-sonnet-4-5')
        self.assertEqual(owner_doc['agent']['effort'], 'high')
        self.assertEqual(
            owner_doc['agent']['resources'],
            {'skills': ['./skills', str(self.grill_skill)]},
        )
        self.assertEqual(owner_doc['roster'], {'enabled': False, 'roles': []})
        self.assertEqual((agents / 'feature-owner/CLAUDE.md').read_text(encoding='utf-8'),
                         '@AGENTS.md\n')
        self.assertEqual(research_doc['agent']['agent_type'], 'claude_code')
        self.assertEqual(research_doc['agent']['model'], 'claude-sonnet-4-5')
        self.assertEqual(research_doc['agent']['effort'], 'high')
        self.assertEqual(research_doc['agent']['resources'], {'skills': ['./skills']})
        self.assertEqual((agents / 'research/CLAUDE.md').read_text(encoding='utf-8'),
                         '@AGENTS.md\n')

    def test_init_herdr_supports_opencode_effortless_and_independent_research_harness(self):
        # Arrange
        repo_a = self._repo('app-a')
        repo_b = self._repo('app-b')

        # Act
        res_a = self._init(
            repo_a,
            '--feature-owner-harness', 'opencode',
            '--feature-owner-model', 'anthropic/claude-sonnet-4-5',
            '--research-harness', 'codex',
            '--research-model', 'gpt-5.4',
            '--research-effort', 'xhigh',
        )
        res_b = self._init(
            repo_b,
            '--feature-owner-harness', 'antigravity',
            '--feature-owner-model', 'gemini-3-pro',
            '--feature-owner-effort', 'high',
            '--research-harness', 'opencode',
            '--research-model', 'openai/gpt-5',
        )

        # Assert
        self.assertEqual(res_a.returncode, 0, res_a.stderr)
        owner_a = read_definition(repo_a / '.factory/agents/feature-owner/agent.json')
        research_a = read_definition(repo_a / '.factory/agents/research/agent.json')
        self.assertEqual(owner_a['agent']['agent_type'], 'opencode')
        self.assertIsNone(owner_a['agent']['effort'])
        self.assertFalse((repo_a / '.factory/agents/feature-owner/CLAUDE.md').exists())
        self.assertEqual(research_a['agent']['agent_type'], 'codex')
        self.assertEqual(research_a['agent']['effort'], 'xhigh')

        self.assertEqual(res_b.returncode, 0, res_b.stderr)
        owner_b = read_definition(repo_b / '.factory/agents/feature-owner/agent.json')
        research_b = read_definition(repo_b / '.factory/agents/research/agent.json')
        self.assertEqual(owner_b['agent']['agent_type'], 'antigravity')
        self.assertEqual(owner_b['agent']['effort'], 'high')
        self.assertEqual(research_b['agent']['agent_type'], 'opencode')
        self.assertIsNone(research_b['agent']['effort'])

    def test_tmux_rejects_non_pi_owner_and_herdr_catches_missing_cli_or_bad_model(self):
        # Arrange
        repo_tmux = self._repo('tmux-repo')
        repo_missing = self._repo('missing-cli')
        repo_model = self._repo('bad-model')

        # Act 1: tmux rejects non-pi feature-owner and research
        tmux_owner = self._init(
            repo_tmux,
            '--feature-owner-harness', 'claude_code',
            '--feature-owner-model', 'claude-sonnet-4-5',
            '--feature-owner-effort', 'high',
            runtime='tmux',
        )
        tmux_research = self._init(
            repo_tmux,
            '--research-harness', 'claude_code',
            '--research-model', 'claude-sonnet-4-5',
            '--research-effort', 'high',
            runtime=None,
        )

        # Act 2: missing claude binary on isolated PATH
        import shutil
        isolated_bin = self.root / 'isolated-bin'
        isolated_bin.mkdir()
        for tool in ('hc', 'forgetful', 'gh', 'pi'):
            (isolated_bin / tool).symlink_to(self.bin / tool)
        for sys_tool in ('git', 'python3'):
            resolved = shutil.which(sys_tool)
            assert resolved is not None
            (isolated_bin / sys_tool).symlink_to(resolved)
        (self.bin / 'claude').unlink()
        orig_path = self.env['PATH']
        self.env['PATH'] = str(isolated_bin)
        try:
            missing_cli = self._init(
                repo_missing,
                '--feature-owner-harness', 'claude_code',
                '--feature-owner-model', 'claude-sonnet-4-5',
                '--feature-owner-effort', 'high',
                stdin='n\n',
            )
        finally:
            self.env['PATH'] = orig_path
        _write_exe(self.bin / 'claude', FAKE_CLI)

        # Act 3: unlisted model in native claude catalog
        bad_model = self._init(
            repo_model,
            '--feature-owner-harness', 'claude_code',
            '--feature-owner-model', 'not-a-real-claude-model',
            '--feature-owner-effort', 'high',
        )

        # Assert
        self.assertNotEqual(tmux_owner.returncode, 0)
        self.assertIn('--runtime herdr', tmux_owner.stderr)
        self.assertNotEqual(tmux_research.returncode, 0)
        self.assertIn('--runtime herdr', tmux_research.stderr)
        self.assertFalse((repo_tmux / '.factory').exists())

        self.assertNotEqual(missing_cli.returncode, 0)
        self.assertIn('Missing executables: claude', missing_cli.stdout)
        self.assertIn('declined', missing_cli.stderr)
        self.assertFalse((repo_missing / '.factory/factory.toml').exists())

        self.assertNotEqual(bad_model.returncode, 0)
        self.assertIn('Feature-owner model', bad_model.stderr)
        self.assertFalse((repo_model / '.factory/factory.toml').exists())
        self.assertEqual(json.loads(self.gh_state.read_text()).get('created', []), [])

    def test_interactive_herdr_wizard_selects_harnesses_models_and_skips_opencode_effort(self):
        # Arrange
        repo = self._repo('wizard')
        answers = '\n'.join((
            '1',            # Manual setup
            '4', '1',       # Feature-owner: 4=opencode, model 1 (no effort!)
            '3', '1', '3',  # Research: 3=claude_code (1=Inherit, 2=pi), model 1, high
            '4', '2',       # Implementation: 4=opencode, model 2 (no effort!)
            '2', '2', '3',  # Review: 2=claude_code, model 2 (claude-sonnet-4-5), effort 3=high
            '1', 'y',       # Definition of Done merge-only + confirm
        )) + '\n'

        # Act
        res = self._init(repo, planning_only=False, stdin=answers)

        # Assert
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn('Feature-owner harness choices:', res.stdout)
        self.assertIn('Research harness choices:', res.stdout)
        self.assertIn('Inherit Feature-owner', res.stdout)
        agents = repo / '.factory/agents'
        owner = read_definition(agents / 'feature-owner/agent.json')['agent']
        research = read_definition(agents / 'research/agent.json')['agent']
        impl = read_definition(agents / 'implementation/agent.json')['agent']
        review = read_definition(agents / 'review/agent.json')['agent']
        self.assertEqual((owner['agent_type'], owner['model'], owner['effort']),
                         ('opencode', 'anthropic/claude-sonnet-4-5', None))
        self.assertEqual((research['agent_type'], research['model'], research['effort']),
                         ('claude_code', 'claude-opus-4-6', 'high'))
        self.assertTrue((agents / 'research/CLAUDE.md').is_file())
        self.assertEqual((impl['agent_type'], impl['model'], impl['effort']),
                         ('opencode', 'openai/gpt-5', None))
        self.assertEqual((review['agent_type'], review['model'], review['effort']),
                         ('claude_code', 'claude-sonnet-4-5', 'high'))


LIVE_OWNER_DRIVER = r'''#!/usr/bin/env python3
import json
import os
import subprocess
import sys
from pathlib import Path

args = sys.argv[1:]
name = Path(sys.argv[0]).name
if name == 'claude' and '--input-format' in args:
    req = json.loads(sys.stdin.readline())
    print(json.dumps({
        'type': 'control_response',
        'response': {
            'subtype': 'success',
            'request_id': req['request_id'],
            'response': {'models': [{'value': 'claude-sonnet-4-5'}]},
        },
    }))
    sys.exit(0)
if name == 'opencode' and args == ['models']:
    print('anthropic/claude-sonnet-4-5\n')
    sys.exit(0)

if name == 'claude' and '--settings' in args:
    settings = json.loads(Path(args[args.index('--settings') + 1]).read_text(encoding='utf-8'))
    hook_cmd = settings['hooks']['SessionStart'][0]['hooks'][0]['command']
    subprocess.run(
        hook_cmd,
        shell=True,
        input=json.dumps({'hook_event_name': 'SessionStart', 'session_id': 'claude-owner-1'}),
        text=True,
        check=True,
    )

event_log = os.environ.get('OWNER_TRACE_LOG') or (
    str(Path(os.environ['FACTORY_WORKSPACE']) / '.factory/owner-trace.jsonl')
    if os.environ.get('FACTORY_WORKSPACE') else None
)
if event_log:
    with open(event_log, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({
            'role': os.environ.get('FACTORY_AGENT_ROLE'),
            'harness': name,
            'args': args,
            'depth': os.environ.get('FACTORY_AGENT_DEPTH'),
            'session_id': os.environ.get('FACTORY_AGENT_SESSION_ID'),
            'pi_session_id': os.environ.get('PI_SESSION_ID'),
            'hc_terminal_id': os.environ.get('HC_TERMINAL_ID'),
            'forgetful_project': os.environ.get('FACTORY_FORGETFUL_PROJECT_ID'),
            'cwd': os.getcwd(),
        }) + '\n')

if name == 'opencode':
    print('RESEARCH_OK:' + (os.environ.get('FACTORY_AGENT_SESSION_ID') or ''), flush=True)
    sys.exit(0)

if os.environ.get('FACTORY_AGENT_ROLE') == 'foreman':
    print('FOREMAN_READY', flush=True)
    for line in sys.stdin:
        cmd = line.strip()
        if cmd == 'EXIT':
            break
    sys.exit(0)


def _run_forgetful(*f_args):
    env = dict(os.environ, XDG_CONFIG_HOME=os.environ['FACTORY_FORGETFUL_CONFIG_DIR'])
    res = subprocess.run(
        [os.environ['FACTORY_FORGETFUL_EXECUTABLE'], *f_args],
        cwd=os.environ['FACTORY_FORGETFUL_DIR'],
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)


is_resume = '--resume' in args
agent_id = os.environ.get('FACTORY_AGENT_SESSION_ID') or os.environ.get('PI_SESSION_ID') or ''

if not is_resume:
    print(f'OWNER_READY:{agent_id}', flush=True)
    for line in sys.stdin:
        msg = line.strip()
        if msg.startswith('ISSUE:'):
            task_id = int(msg.split(':', 2)[1])
            task = _run_forgetful('call', 'get_task', '--args', json.dumps({'task_id': task_id}),
                                  '--json', '--local')
            _run_forgetful('call', 'claim_task', '--args', json.dumps({
                'task_id': task_id,
                'agent_id': agent_id,
                'version': task['version'],
            }), '--json', '--local')
            print(f'OWNER_CLAIMED:{agent_id}', flush=True)
            print(f'GRILL_Q:Clarify scope? sid={agent_id} hc={os.environ.get("HC_TERMINAL_ID")}',
                  flush=True)
        elif msg.startswith('ANSWER:'):
            print(f'ANSWERED:{msg}', flush=True)
            if msg.endswith(':RESEARCH'):
                subprocess.run(
                    ['hc', 'run', '--bg', '--name', 'res-42', '--',
                     os.environ['FACTORY_HERDR_LAUNCH'], 'research'],
                    capture_output=True, text=True, check=True,
                )
                subprocess.run(['hc', 'wait', 'res-42'], capture_output=True, text=True, check=True)
                subprocess.run(['hc', 'kill', 'res-42'], capture_output=True, text=True, check=True)
                subprocess.run(['hc', 'rm', 'res-42'], capture_output=True, text=True, check=True)
            break
else:
    print(f'RESUMED_READY:{agent_id}', flush=True)
    for line in sys.stdin:
        msg = line.strip()
        if msg.startswith('CHECK_RESUME:'):
            task_id = int(msg.split(':', 1)[1])
            task = _run_forgetful('call', 'get_task', '--args', json.dumps({'task_id': task_id}),
                                  '--json', '--local')
            assert task['assigned_agent'] == agent_id, (task, agent_id)
            print(f'RESUMED_OWNER_VERIFIED:{agent_id}:{task["assigned_agent"]}', flush=True)
        elif msg == 'EXIT':
            break
sys.exit(0)
'''


class SkillAndAdrGuidanceTests(unittest.TestCase):
    def test_skills_and_adr_document_session_id_live_hc_and_cold_resume_within_100_cols(self):
        # Arrange
        foreman_skill = resource_root() / 'foreman/skills/foreman/SKILL.md'
        owner_skill = resource_root() / 'feature-owner/skills/feature-owner/SKILL.md'
        adr = ROOT / 'docs/adrs/herdr-role-harnesses.md'

        # Act
        foreman_text = foreman_skill.read_text(encoding='utf-8')
        owner_text = owner_skill.read_text(encoding='utf-8')
        self.assertTrue(adr.is_file(), f'Missing ADR {adr}')
        adr_text = adr.read_text(encoding='utf-8')

        # Assert: <= 100 columns on every line
        for label, text in (('foreman', foreman_text), ('owner', owner_text), ('adr', adr_text)):
            for lineno, line in enumerate(text.splitlines(), 1):
                self.assertLessEqual(len(line), 100, f'{label}:{lineno} > 100 cols: {line!r}')

        # Assert: dual runtime guidance + ownership ID expression preserved & updated
        for text in (foreman_text, owner_text):
            self.assertIn('${FACTORY_AGENT_SESSION_ID:-$PI_SESSION_ID}', text)
            self.assertIn('HC_TERMINAL_ID', text)
            self.assertIn('FACTORY_HERDR_LAUNCH', text)
            self.assertIn('hc send', text)
        for snippet in ('hc get', 'hc run --bg', '--resume', 'subagent_roster', 'AgentShell'):
            self.assertIn(snippet, foreman_text)
        for snippet in ('hc wait', 'hc get', 'subagent_roster', 'claim_task'):
            self.assertIn(snippet, owner_text)
        for snippet in ('FACTORY_AGENT_SESSION_ID', 'CLAUDE.md', 'opencode', 'hc send', '--resume'):
            self.assertIn(snippet, adr_text)


class LiveAndColdResumeOwnershipTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.runtime_dir = self.root / 'xdg-runtime'
        self.state_dir = self.root / 'xdg-state'
        self.config_dir = self.root / 'xdg-config'
        for folder in (self.runtime_dir, self.state_dir, self.config_dir):
            folder.mkdir(mode=0o700)
        self.session = f'herdr-s2-{uuid.uuid4().hex[:10]}'
        self.grill_skill = install_grill_skill(self.root)
        self.plans_path = self.root / 'plans.json'
        self.trace_log = self.workspace / '.factory/owner-trace.jsonl'
        forgetful_script = (
            COMMAND.replace(
                "name = Path(sys.argv[0]).name\n",
                f"os.environ.setdefault('PLANNING_STATE', {str(self.plans_path)!r})\n"
                "name = Path(sys.argv[0]).name\n",
            ).replace(
                "        elif tool in ('get_plan', 'get_task', 'update_plan', 'update_task'):\n",
                "        elif tool == 'claim_task':\n"
                "            result = next(\n"
                "                r for r in state['tasks'] if r['id'] == values['task_id']\n"
                "            )\n"
                "            assert result['version'] == values['version'], (result, values)\n"
                "            result['assigned_agent'] = values['agent_id']\n"
                "            result['state'] = 'in_progress'\n"
                "            result['version'] += 1\n"
                "        elif tool in ('get_plan', 'get_task', 'update_plan', 'update_task'):\n",
            )
        )
        _write_exe(self.bin / 'forgetful', forgetful_script)
        _write_exe(self.bin / 'gh', INIT_GH)
        pi_catalog = COMMAND.replace(
            "elif name == 'pi' and args == ['mcp', 'list', '--json']:",
            "elif name == 'pi' and '--extension' in args:\n"
            f"    with open({str(self.trace_log)!r}, 'a', encoding='utf-8') as _log:\n"
            "        _log.write(json.dumps({\n"
            "            'role': os.environ.get('FACTORY_AGENT_ROLE'),\n"
            "            'harness': 'pi',\n"
            "            'args': args,\n"
            "            'depth': os.environ.get('FACTORY_AGENT_DEPTH'),\n"
            "            'session_id': os.environ.get('FACTORY_AGENT_SESSION_ID'),\n"
            "            'forgetful_project': os.environ.get('FACTORY_FORGETFUL_PROJECT_ID'),\n"
            "        }) + '\\n')\n"
            "    print('FOREMAN_READY', flush=True)\n"
            "    for _line in sys.stdin:\n"
            "        if _line.strip() == 'EXIT':\n"
            "            break\n"
            "    sys.exit(0)\n"
            "elif name == 'pi' and args == ['mcp', 'list', '--json']:",
        )
        _write_exe(self.bin / 'pi', pi_catalog)
        _write_exe(self.bin / 'claude', LIVE_OWNER_DRIVER)
        _write_exe(self.bin / 'opencode', LIVE_OWNER_DRIVER)
        self.hc_shim = _write_exe(
            self.bin / 'hc',
            f'#!{sys.executable}\n'
            'import os, sys\n'
            f'os.execv({sys.executable!r}, [{sys.executable!r}, "-u", {str(FAKE_HC_SCRIPT)!r}, '
            '*sys.argv[1:]])\n',
        )
        self.gh_state = self.root / 'gh-state.json'
        self.gh_state.write_text('{}', encoding='utf-8')
        self.pi_home = self.root / 'pi-home'
        self.pi_home.mkdir()
        self.env = {
            **os.environ,
            'PATH': f'{self.bin}{os.pathsep}{os.environ.get("PATH", "")}',
            'PYTHONPATH': str(ROOT / 'src'),
            'HOME': str(self.root),
            'XDG_RUNTIME_DIR': str(self.runtime_dir),
            'XDG_STATE_HOME': str(self.state_dir),
            'XDG_CONFIG_HOME': str(self.config_dir),
            'HC_SESSION': self.session,
            'GH_STATE': str(self.gh_state),
            'PI_CODING_AGENT_DIR': str(self.pi_home),
            'PLANNING_STATE': str(self.plans_path),
            'OWNER_TRACE_LOG': str(self.trace_log),
        }
        for key in ('PI_AGENT_SHELL_CHILD', 'PI_AGENT_SHELL_DEPTH', 'PI_AGENT_SHELL_MAX_DEPTH',
                    'FACTORY_AGENT_DEPTH', 'HC_TERMINAL_ID', 'HC_SOCKET'):
            self.env.pop(key, None)

        self.repo = self.workspace / 'app'
        self.repo.mkdir()
        subprocess.run(['git', '-C', str(self.repo), 'init', '-q'], check=True)
        subprocess.run(
            ['git', '-C', str(self.repo), 'remote', 'add', 'origin',
             'git@github.com:team/app.git'],
            check=True,
        )
        self.control = fake_hc.FakeHcControl(self.session, self.runtime_dir)
        self.addCleanup(self.control.stop_server)

    def _setup_factory_and_ownership_task(self) -> tuple[int, dict[str, str]]:
        init = subprocess.run(
            [
                sys.executable, '-P', '-m', 'forgetful_factory', 'init',
                '--workspace', str(self.workspace),
                '--repo', str(self.repo),
                '--label', 'factory',
                '--foreman-model', 'provider/model',
                '--foreman-effort', 'high',
                '--feature-owner-harness', 'claude_code',
                '--feature-owner-model', 'claude-sonnet-4-5',
                '--feature-owner-effort', 'high',
                '--research-harness', 'opencode',
                '--research-model', 'anthropic/claude-sonnet-4-5',
                '--forgetful-instance', 'local',
                '--forgetful-project', '12',
                '--share-pi-profile',
                '--planning-only',
                '--grill-me-skill', str(self.grill_skill),
                '--runtime', 'herdr',
            ],
            cwd=self.workspace,
            env=self.env,
            input='1\ny\n',
            capture_output=True,
            text=True,
            timeout=20,
        )
        self.assertEqual(init.returncode, 0, init.stderr)

        # Seed a scaffolded plan + "Feature ownership" task via Forgetful CLI
        f_env = {
            **self.env,
            'XDG_CONFIG_HOME': str(self.workspace / '.factory/cli-config'),
        }
        f_dir = self.workspace / '.factory/agents/foreman'
        plan = json.loads(subprocess.run(
            ['forgetful', 'call', 'create_plan', '--args', json.dumps({
                'project_id': 12,
                'title': 'Issue 42',
                'goal': 'Plan issue 42',
                'external_ref': 'github:team/app#42',
            }), '--json', '--local'],
            cwd=f_dir, env=f_env, capture_output=True, text=True, check=True,
        ).stdout)
        task = json.loads(subprocess.run(
            ['forgetful', 'call', 'create_task', '--args', json.dumps({
                'plan_id': plan['id'],
                'title': 'Feature ownership',
                'description': json.dumps({'kind': 'factory-ownership'}),
            }), '--json', '--local'],
            cwd=f_dir, env=f_env, capture_output=True, text=True, check=True,
        ).stdout)
        launcher = herdr_role_launcher(self.workspace, sys.executable)
        launch_env = {
            **self.env,
            'FACTORY_WORKSPACE': str(self.workspace),
            'FACTORY_HERDR_LAUNCH': str(launcher),
            'FACTORY_FORGETFUL_EXECUTABLE': str(self.bin / 'forgetful'),
            'FACTORY_FORGETFUL_DIR': str(f_dir),
            'FACTORY_FORGETFUL_CONFIG_DIR': str(self.workspace / '.factory/cli-config'),
            'FACTORY_FORGETFUL_PROJECT_ID': '12',
            'FACTORY_AGENT_DEPTH': '0',
            'OWNERSHIP_TASK_ID': str(task['id']),
        }
        return task['id'], launch_env

    def test_fake_hc_live_grill_me_clarification_and_cold_resume_ownership_continuity(self):
        # Arrange
        task_id, launch_env = self._setup_factory_and_ownership_task()
        launcher = launch_env['FACTORY_HERDR_LAUNCH']

        async def exercise():
            async with HerdrClient(
                self.workspace, session=self.session, env=self.env,
            ) as client:
                owner_target = await client.run_terminal(
                    [launcher, 'feature-owner'],
                    str(self.workspace / '.factory/agents/feature-owner'),
                    env=launch_env,
                    name='fo-42',
                )
                deadline = time.monotonic() + 5.0
                screen = ''
                while time.monotonic() < deadline:
                    screen = await client.read_terminal(owner_target, lines=50)
                    if 'OWNER_READY:' in screen:
                        break
                    await asyncio.sleep(0.05)
                self.assertIn('OWNER_READY:', screen)

                # Verify live before sending grill-me issue and answer
                live_info = await client.get_terminal('fo-42')
                self.assertEqual(live_info['state'], 'live')
                await client.send_text(owner_target, f'ISSUE:{task_id}:42')
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    screen = await client.read_terminal(owner_target, lines=50)
                    if 'GRILL_Q:' in screen:
                        break
                    await asyncio.sleep(0.05)
                self.assertIn('OWNER_CLAIMED:', screen)
                self.assertIn('GRILL_Q:', screen)

                # Still live -> send answer via live terminal
                await client.send_text(owner_target, 'ANSWER:Keep minimal')
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    info = await client.get_terminal(owner_target.terminal_id)
                    if info['state'] == 'finished':
                        break
                    await asyncio.sleep(0.05)
                self.assertEqual(info['state'], 'finished')

                trace_first = json.loads(
                    self.trace_log.read_text(encoding='utf-8').splitlines()[0]
                )
                saved_sid = trace_first['session_id']
                self.assertTrue(saved_sid)

                # Cold resume after confirmed exit
                resumed_target = await client.run_terminal(
                    [launcher, 'feature-owner', '--resume', saved_sid],
                    str(self.workspace / '.factory/agents/feature-owner'),
                    env=launch_env,
                    name='fo-42-resume',
                )
                deadline = time.monotonic() + 5.0
                resumed_screen = ''
                while time.monotonic() < deadline:
                    resumed_screen = await client.read_terminal(resumed_target, lines=50)
                    if 'RESUMED_READY:' in resumed_screen:
                        break
                    await asyncio.sleep(0.05)
                self.assertIn('RESUMED_READY:', resumed_screen)
                await client.send_text(resumed_target, f'CHECK_RESUME:{task_id}')
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    resumed_screen = await client.read_terminal(resumed_target, lines=50)
                    if 'RESUMED_OWNER_VERIFIED:' in resumed_screen:
                        break
                    await asyncio.sleep(0.05)
                await client.send_text(resumed_target, 'EXIT')
                return saved_sid, resumed_screen

        saved_sid, resumed_screen = asyncio.run(exercise())

        # Assert
        self.assertIn(f'RESUMED_OWNER_VERIFIED:{saved_sid}:{saved_sid}', resumed_screen)
        traces = [
            json.loads(line) for line in self.trace_log.read_text(encoding='utf-8').splitlines()
        ]
        self.assertEqual(len(traces), 2)
        self.assertEqual(traces[0]['session_id'], saved_sid)
        self.assertEqual(traces[1]['session_id'], saved_sid)
        self.assertIn('--resume', traces[1]['args'])
        self.assertIn('claude-owner-1', traces[1]['args'])
        self.assertNotIn('PI_SESSION_ID', traces[0]['pi_session_id'] or '')
        saved_task = json.loads(subprocess.run(
            ['forgetful', 'call', 'get_task', '--args', json.dumps({'task_id': task_id}),
             '--json', '--local'],
            cwd=self.workspace / '.factory/agents/foreman',
            env={**self.env, 'XDG_CONFIG_HOME': str(self.workspace / '.factory/cli-config')},
            capture_output=True, text=True, check=True,
        ).stdout)
        self.assertEqual(saved_task['assigned_agent'], saved_sid)

    @unittest.skipIf(REAL_HC is None, 'hc executable not found on PATH')
    def test_real_hc_cli_live_grill_me_research_and_cold_resume(self):
        # Arrange: swap hc shim for real hc binary with isolated HC_SESSION and XDG dirs
        self.hc_shim.unlink()
        self.hc_shim.symlink_to(REAL_HC)
        self.addCleanup(
            lambda: subprocess.run(
                [REAL_HC, 'server', 'stop'],
                env=self.env, capture_output=True, timeout=10, check=False,
            )
        )
        task_id, launch_env = self._setup_factory_and_ownership_task()
        launcher = launch_env['FACTORY_HERDR_LAUNCH']

        # Start root Foreman via HerdrClient so root-env.json & depth=0 are written realistically
        foreman_env = {k: v for k, v in launch_env.items() if k != 'FACTORY_AGENT_DEPTH'}
        foreman_target = HerdrClient(
            self.workspace, session=self.session, hc_executable=REAL_HC, env=self.env,
        ).run_terminal_sync(
            [launcher, 'foreman', '--root'],
            str(self.workspace / '.factory/agents/foreman'),
            env=foreman_env,
            name='foreman',
            no_parent=True,
            no_notify=True,
        )
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            f_screen = subprocess.run(
                [REAL_HC, 'read', foreman_target.terminal_id],
                env=self.env, capture_output=True, text=True,
            ).stdout
            if 'FOREMAN_READY' in f_screen:
                break
            time.sleep(0.1)
        self.assertIn('FOREMAN_READY', f_screen)

        # Act: start owner from Foreman terminal via real `hc run --bg`, wait, send grill-me
        subprocess.run(
            [REAL_HC, 'run', '--bg', '--parent', foreman_target.terminal_id,
             '--name', 'fo-42', '--', launcher, 'feature-owner'],
            cwd=self.workspace, env=self.env,
            capture_output=True, text=True, check=True,
        )
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            screen = subprocess.run(
                [REAL_HC, 'read', 'fo-42'], env=self.env, capture_output=True, text=True,
            ).stdout
            if 'OWNER_READY:' in screen:
                break
            time.sleep(0.1)
        self.assertIn('OWNER_READY:', screen)

        subprocess.run(
            [REAL_HC, 'send', 'fo-42', f'ISSUE:{task_id}:42'],
            env=self.env, check=True, capture_output=True, text=True,
        )
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            screen = subprocess.run(
                [REAL_HC, 'read', 'fo-42'], env=self.env, capture_output=True, text=True,
            ).stdout
            if 'GRILL_Q:' in screen:
                break
            time.sleep(0.1)
        self.assertIn('OWNER_CLAIMED:', screen)
        self.assertIn('GRILL_Q:', screen)

        state_live = json.loads(subprocess.run(
            [REAL_HC, 'get', '--json', 'fo-42'],
            env=self.env, capture_output=True, text=True, check=True,
        ).stdout)
        self.assertEqual(state_live['state'], 'live')

        subprocess.run(
            [REAL_HC, 'send', 'fo-42', 'ANSWER:Proceed:RESEARCH'],
            env=self.env, check=True, capture_output=True, text=True,
        )
        subprocess.run([REAL_HC, 'wait', 'fo-42'], env=self.env, check=True, timeout=15)
        state_done = json.loads(subprocess.run(
            [REAL_HC, 'get', '--json', 'fo-42'],
            env=self.env, capture_output=True, text=True, check=True,
        ).stdout)
        self.assertEqual(state_done['state'], 'finished')

        traces = [
            json.loads(line) for line in self.trace_log.read_text(encoding='utf-8').splitlines()
        ]
        owner_trace = next(t for t in traces if t['role'] == 'feature-owner')
        owner_sid = owner_trace['session_id']

        subprocess.run(
            [REAL_HC, 'run', '--bg', '--parent', foreman_target.terminal_id,
             '--name', 'fo-42-resume', '--',
             launcher, 'feature-owner', '--resume', owner_sid],
            cwd=self.workspace, env=self.env, capture_output=True, text=True, check=True,
        )
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            r_screen = subprocess.run(
                [REAL_HC, 'read', 'fo-42-resume'],
                env=self.env, capture_output=True, text=True,
            ).stdout
            if 'RESUMED_READY:' in r_screen:
                break
            time.sleep(0.1)
        self.assertIn('RESUMED_READY:', r_screen)
        subprocess.run(
            [REAL_HC, 'send', 'fo-42-resume', f'CHECK_RESUME:{task_id}'],
            env=self.env, check=True, capture_output=True, text=True,
        )
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            resumed_screen = subprocess.run(
                [REAL_HC, 'read', 'fo-42-resume'],
                env=self.env, capture_output=True, text=True,
            ).stdout
            if 'RESUMED_OWNER_VERIFIED:' in resumed_screen:
                break
            time.sleep(0.1)
        subprocess.run(
            [REAL_HC, 'send', 'fo-42-resume', 'EXIT'],
            env=self.env, check=True, capture_output=True, text=True,
        )
        subprocess.run([REAL_HC, 'wait', 'fo-42-resume'], env=self.env, check=True, timeout=15)
        subprocess.run(
            [REAL_HC, 'send', foreman_target.terminal_id, 'EXIT'],
            env=self.env, check=True, capture_output=True, text=True,
        )
        subprocess.run([REAL_HC, 'wait', foreman_target.terminal_id],
                       env=self.env, check=True, timeout=15)

        # Assert
        self.assertIn(f'RESUMED_OWNER_VERIFIED:{owner_sid}:{owner_sid}', resumed_screen)
        final_traces = [
            json.loads(line) for line in self.trace_log.read_text(encoding='utf-8').splitlines()
        ]
        self.assertEqual([t['role'] for t in final_traces],
                         ['foreman', 'feature-owner', 'research', 'feature-owner'])
        self.assertEqual(final_traces[0]['depth'], '0')
        self.assertEqual(final_traces[1]['depth'], '1')
        self.assertEqual(final_traces[2]['depth'], '2')
        self.assertEqual(final_traces[1]['forgetful_project'], '12')
        self.assertEqual(final_traces[2]['forgetful_project'], '12')
        self.assertEqual(final_traces[2]['harness'], 'opencode')
        self.assertNotIn('--effort', final_traces[2]['args'])
        self.assertIn('--resume', final_traces[3]['args'])
        self.assertIn('claude-owner-1', final_traces[3]['args'])


if __name__ == '__main__':
    unittest.main()
