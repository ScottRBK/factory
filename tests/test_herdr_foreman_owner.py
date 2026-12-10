"""Tests for HerdrForemanTerminal, HerdrForemanOwner, and Herdr composition wiring."""
import inspect
import io
import json
import os
import select
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

import fake_hc
from contracts.agents import AgentTeamContract, PersistentForemanContract
from profile_support import COMMAND
from test_init import GH as INIT_GH
from test_init import install_grill_skill

from forgetful_factory.agents.adapters.agentshell.borrowed_terminal import (
    BorrowedForemanTerminal,
)
from forgetful_factory.agents.adapters.agentshell.owner_client import _reply, request
from forgetful_factory.agents.adapters.herdr.client import HerdrClient, validate_herdr_target
from forgetful_factory.agents.adapters.herdr.launcher import herdr_role_launcher
from forgetful_factory.agents.adapters.herdr.supervision import close_pidfd, open_pidfd
from forgetful_factory.agents.adapters.pi.agent_team import PiAgentTeam
from forgetful_factory.agents.adapters.pi.coordinator_profiles import CoordinatorProfiles
from forgetful_factory.agents.adapters.pi.role_resources import bundled_files, plan_update
from forgetful_factory.agents.model import AgentShellLifecycleDeadlines, ForemanReply
from forgetful_factory.channels.adapters.terminal import TerminalChannel
from forgetful_factory.cli.bootstrap import prepare_foreman_launch
from forgetful_factory.configuration import load_configuration
from forgetful_factory.planning.model import ForgetfulConnection
from forgetful_factory.runtime.adapters.herdr import HerdrHost
from forgetful_factory.runtime.model import RuntimeSettings
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resources import resource_root

FAKE_HC_SCRIPT = Path(inspect.getsourcefile(fake_hc)).resolve()
ROOT = Path(__file__).resolve().parents[1]

FAKE_HERDR_PI = r'''
elif name == 'pi' and '--extension' in args:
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
                'hidden_env': os.environ.get('FACTORY_HIDDEN_ENV'),
                'has_discord_token': 'DISCORD_BOT_TOKEN' in os.environ,
                'has_custom_secret': 'CUSTOM_DISCORD_TOKEN' in os.environ,
                'roster': os.environ.get('PI_AGENTSHELL_ROSTER_FILE'),
                'foreman_file': os.environ.get('FACTORY_FOREMAN_AGENT_FILE'),
                'agent_depth': os.environ.get('FACTORY_AGENT_DEPTH'),
                'hc_terminal_id': os.environ.get('HC_TERMINAL_ID'),
            }) + '\n')
    if os.environ.get('FAKE_PI_EXIT_EARLY'):
        sys.exit(int(os.environ.get('FAKE_PI_EXIT_CODE', '3')))
    if os.environ.get('FAKE_PI_NO_READY'):
        import signal
        signal.pause()
    events_file = os.environ.get('FACTORY_HERDR_EVENTS_FILE')
    sys.stdout.write('\x1b]7501;state=idle:app=pi\x1b\\')
    sys.stdout.flush()
    if events_file:
        with open(events_file, 'a', encoding='utf-8') as stream:
            stream.write(json.dumps({'kind': 'ready', 'session_id': 'fake-pi-session'}) + '\n')
    for raw in sys.stdin:
        text = raw.rstrip('\r\n')
        if log_path:
            with open(log_path, 'a', encoding='utf-8') as stream:
                stream.write(json.dumps({'kind': 'input', 'text': text}) + '\n')
        if 'EXIT_FAKE' in text:
            sys.exit(0)
        if events_file:
            if text == 'SET_WORKING':
                sys.stdout.write('\x1b]7501;state=working:app=pi\x1b\\')
                sys.stdout.flush()
                record = None
            elif text == 'EMIT_COMPACT_IDLE':
                sys.stdout.write('\x1b]7501;state=idle:app=pi\x1b\\')
                sys.stdout.flush()
                record = {'kind': 'compact_needed', 'tokens': 310000, 'limit': 300000,
                          'step_index': 5}
            elif text == 'EMIT_COMPACT_BUSY':
                sys.stdout.write('\x1b]7501;state=working:app=pi\x1b\\')
                sys.stdout.flush()
                record = {'kind': 'compact_needed', 'tokens': 310000, 'limit': 300000,
                          'step_index': 6}
            elif text.startswith('TURN_ERROR:'):
                record = {'kind': 'turn_error', 'error': text.split(':', 1)[1]}
            elif text.startswith('REPLY:'):
                record = {'kind': 'text', 'text': text.split(':', 1)[1]}
            elif os.environ.get('FAKE_PI_ECHO'):
                record = {'kind': 'text', 'text': f'Echo: {text}'}
            else:
                record = None
            if record is not None:
                with open(events_file, 'a', encoding='utf-8') as stream:
                    stream.write(json.dumps(record) + '\n')
    sys.exit(0)
'''


def _frame(payload: dict) -> io.BytesIO:
    return io.BytesIO((json.dumps(payload) + '\n').encode('utf-8'))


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


class HerdrLifecycleFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.runtime_dir = self.root / 'xdg-runtime'
        self.runtime_dir.mkdir(mode=0o700)
        self.state_dir = self.root / 'xdg-state'
        self.state_dir.mkdir(mode=0o700)
        self.config_dir = self.root / 'xdg-config'
        self.config_dir.mkdir(mode=0o700)
        self.pi_home = self.root / 'pi-home'
        self.pi_home.mkdir()
        self.grill_skill = install_grill_skill(self.root)
        self.session = f'herdr-test-{uuid.uuid4().hex[:10]}'

        _write_hc_shim(self.bin)
        pi_code = COMMAND.replace(
            "elif name == 'pi' and args == ['mcp', 'list', '--json']:",
            FAKE_HERDR_PI + "\nelif name == 'pi' and args == ['mcp', 'list', '--json']:",
        )
        (self.bin / 'pi').write_text(pi_code, encoding='utf-8')
        (self.bin / 'pi').chmod(0o755)
        (self.bin / 'forgetful').write_text(COMMAND, encoding='utf-8')
        (self.bin / 'forgetful').chmod(0o755)
        (self.bin / 'gh').write_text(INIT_GH.replace(
            "    if endpoint.endswith('/labels'):",
            "    if endpoint.endswith('/comments') and '/issues/' in endpoint:\n"
            "        print(json.dumps([state.get('comments', [])]))\n"
            "        sys.exit(0)\n"
            "    if endpoint.endswith('/issues'):\n"
            "        source_key = '/'.join(endpoint.split('/')[1:3])\n"
            "        print(json.dumps([state.get('sources', {}).get(source_key, [[]])[0]]))\n"
            "        sys.exit(0)\n"
            "    if endpoint.endswith('/labels'):",
        ), encoding='utf-8')
        (self.bin / 'gh').chmod(0o755)
        self.gh_state = self.root / 'gh-state.json'
        self.gh_state.write_text('{}', encoding='utf-8')
        self.pi_log = self.root / 'pi-events.jsonl'
        self.env = {
            **os.environ,
            'PATH': os.pathsep.join((str(self.bin), os.environ.get('PATH', ''))),
            'PYTHONPATH': str(ROOT / 'src'),
            'HOME': str(self.root),
            'XDG_RUNTIME_DIR': str(self.runtime_dir),
            'XDG_STATE_HOME': str(self.state_dir),
            'XDG_CONFIG_HOME': str(self.config_dir),
            'HC_SESSION': self.session,
            'GH_STATE': str(self.gh_state),
            'PI_CODING_AGENT_DIR': str(self.pi_home),
            'FAKE_PI_LOG': str(self.pi_log),
            'PLANNING_STATE': str(self.root / 'plans.json'),
        }
        for key in (
            'PI_AGENT_SHELL_CHILD',
            'PI_AGENT_SHELL_DEPTH',
            'PI_AGENT_SHELL_MAX_DEPTH',
            'FACTORY_AGENT_DEPTH',
            'FACTORY_AGENT_ROLE',
            'FACTORY_AGENT_CAN_DELEGATE',
            'HC_TERMINAL_ID',
        ):
            self.env.pop(key, None)

        self.control = fake_hc.FakeHcControl(self.session, self.runtime_dir)
        self.addCleanup(self.control.stop_server)

    def create_git_repo(self, target: Path | None = None, name: str = 'app') -> Path:
        repo = target or (self.workspace / name)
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

    def write_foreman_role(self, workspace: Path | None = None) -> Path:
        target_ws = workspace or self.workspace
        role_dir = target_ws / '.factory/agents/foreman'
        role_dir.mkdir(parents=True, exist_ok=True)
        (role_dir / 'AGENTS.md').write_text('# Foreman\nCoordinate.\n', encoding='utf-8')
        (role_dir / 'agent.json').write_text(json.dumps({
            'agent': {
                'name': 'foreman',
                'description': 'Coordinate factory',
                'agent_type': 'pi',
                'model': 'provider/model',
                'effort': 'high',
                'cwd': '.',
                'resources': {
                    'skills': ['./skills'],
                    'extensions': [],
                    'plugins': [],
                    'packages': [],
                    'mcp_servers': [],
                    'inherit_personal_resources': False,
                    'inherit_project_resources': False,
                    'include_instruction_files': True,
                    'include_home_system_prompt': False,
                },
            },
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        skill = role_dir / 'skills/foreman/SKILL.md'
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text('---\nname: foreman\ndescription: Foreman\n---\n', encoding='utf-8')
        herdr_role_launcher(target_ws, sys.executable)
        return role_dir

    def pi_records(self) -> list[dict]:  # NOSONAR(S5899)
        if not self.pi_log.exists():
            return []
        return [json.loads(line) for line in self.pi_log.read_text(encoding='utf-8').splitlines()]

    def cleanup_owner_and_target(self, owner) -> None:
        state = owner.saved() or {}
        target = state.get('target')
        try:
            live = owner.status()
            pid = live.get('owner_pid')
            if pid:
                try:
                    os.kill(pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    try:
                        os.kill(pid, 0)
                    except ProcessLookupError:
                        break
                    time.sleep(0.05)
        except FactoryError:
            pass
        if isinstance(target, dict) and 'terminal_pid' in target:
            try:
                os.killpg(target['terminal_pid'], signal.SIGKILL)
            except OSError:
                pass


class DualTargetOwnerClientTests(unittest.TestCase):
    def test_reply_accepts_tmux_and_herdr_targets_and_rejects_malformed_shapes(self):
        # Arrange
        tmux_target = {
            'socket_path': '/tmp/tmux-1000/default',
            'pane_id': '%12',
            'server_pid': 101,
            'server_started': 202,
            'pane_pid': 303,
        }
        herdr_target = {
            'session': 'default',
            'core_id': 'core-abc',
            'server_pid': 101,
            'terminal_id': 't1',
            'created_ms': 1700000000000,
            'terminal_pid': 404,
        }
        base = {'run_id': 'run-1', 'foreman': 'ready', 'watcher': 'stopped'}
        bad_targets = [
            {},
            {**herdr_target, 'extra': 1},
            {**herdr_target, 'terminal_pid': True},
            {**herdr_target, 'terminal_id': ''},
            {**herdr_target, 'created_ms': 0},
            {**tmux_target, 'pane_pid': 0},
        ]

        # Act
        tmux_reply = _reply(_frame({**base, 'target': tmux_target}))
        herdr_reply = _reply(_frame({**base, 'target': herdr_target}))

        # Assert
        self.assertEqual(tmux_reply['target'], tmux_target)
        self.assertEqual(herdr_reply['target'], herdr_target)
        for bad in bad_targets:
            with self.subTest(bad=bad), self.assertRaises(FactoryError):
                _reply(_frame({**base, 'target': bad}))


class RoleResourcesExclusionTests(unittest.TestCase):
    def test_bundled_files_and_plan_update_can_exclude_agentshell(self):
        # Arrange
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary) / 'resources'
            directory.mkdir()
            all_files = bundled_files()
            herdr_files = bundled_files(include_agentshell=False)
            for member, data in herdr_files.items():
                target = directory / member
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)

            # Act
            update_without = plan_update(directory, include_agentshell=False)
            update_with = plan_update(directory, include_agentshell=True)

            # Assert
            self.assertTrue(any(k.startswith('agentshell/') for k in all_files))
            self.assertFalse(any(k.startswith('agentshell/') for k in herdr_files))
            self.assertTrue(any(k.startswith('hide-tools/') for k in herdr_files))
            self.assertEqual(update_without.add, ())
            self.assertEqual(update_without.replace, ())
            self.assertEqual(update_without.edited, ())
            self.assertTrue(any(k.startswith('agentshell/') for k in update_with.add))


class HerdrForemanTerminalTests(HerdrLifecycleFixture):
    def _build_terminal(
        self,
        *,
        settings: RuntimeSettings | None = None,
        replies: bool = False,
        env_overrides: dict[str, str] | None = None,
        deadlines: AgentShellLifecycleDeadlines | None = None,
    ):
        from forgetful_factory.agents.adapters.herdr.terminal import HerdrForemanTerminal

        host = HerdrHost(settings or RuntimeSettings(kind='herdr', session=self.session))
        env = dict(self.env)
        if env_overrides:
            env.update(env_overrides)
        return HerdrForemanTerminal(
            self.workspace,
            sys.executable,
            environment=env,
            deadlines=deadlines or AgentShellLifecycleDeadlines(),
            host=host,
            channel=TerminalChannel(host),
            replies=replies,
        )

    def test_startup_hint_includes_hc_attach_command(self):
        # Arrange
        default_term = self._build_terminal(settings=RuntimeSettings(kind='herdr'))
        scoped_term = self._build_terminal(
            settings=RuntimeSettings(kind='herdr', session='team-dev'),
        )

        # Act
        default_hint = default_term.startup_hint()
        scoped_hint = scoped_term.startup_hint()

        # Assert
        self.assertIn('Watcher owns Foreman and closes it on stop. Attach during startup: ',
                      default_hint)
        self.assertIn(f'hc attach {default_term.session_name}', default_hint)
        self.assertIn(f'HC_SESSION=team-dev hc attach {scoped_term.session_name}', scoped_hint)

    def test_start_send_wait_replies_labels_and_close_lifecycle(self):
        # Arrange
        self.write_foreman_role()
        terminal = self._build_terminal(
            settings=RuntimeSettings(
                kind='herdr', session=self.session, space='my-space', tab='my-tab',
            ),
            replies=True,
        )
        self.addCleanup(terminal.close)

        # Act
        terminal.start()
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        info = client.get_terminal_sync(terminal.target.terminal_id)
        terminal.send('REPLY:Hello from Foreman')
        terminal.send('TURN_ERROR:Turn exploded')
        collected: list[ForemanReply] = []
        deadline = time.monotonic() + 5.0
        while len(collected) < 2 and time.monotonic() < deadline:
            collected.extend(terminal.wait(0.05))
        events_dir = terminal.events_dir
        terminal_id = terminal.target.terminal_id
        terminal.close()

        # Assert: wait() drains and truncates events.jsonl cleanly via verified fd
        self.assertEqual(info['labels'], {
            'factory.workspace': str(self.workspace),
            'factory.role': 'foreman',
            'herdr.space': 'my-space',
            'herdr.tab': 'my-tab',
        })
        self.assertEqual(collected, [
            ForemanReply('Hello from Foreman', None),
            ForemanReply('', 'Turn exploded'),
        ])
        self.assertFalse(events_dir.exists())
        removed = self.control.requests()
        self.assertTrue(any(r['method'] == 'terminal.kill'
                            and r['params']['terminal'] == terminal_id for r in removed))
        self.assertTrue(any(r['method'] == 'terminal.rm'
                            and r['params']['terminal'] == terminal_id for r in removed))

    def test_wait_truncates_events_log_and_send_rpc_timeout_scales_for_draft_grace(self):
        # Arrange
        from forgetful_factory.agents.adapters.herdr.supervision import send_rpc_timeout

        self.assertEqual(send_rpc_timeout(10.0), 70.0)
        self.assertEqual(send_rpc_timeout(0.5), 0.5)
        self.write_foreman_role()
        terminal = self._build_terminal(replies=True)
        self.addCleanup(terminal.close)
        terminal.start()
        terminal.send('REPLY:Truncate check')

        # Act
        collected: list[ForemanReply] = []
        deadline = time.monotonic() + 5.0
        while not collected and time.monotonic() < deadline:
            collected.extend(terminal.wait(0.05))

        # Assert
        self.assertEqual(collected, [ForemanReply('Truncate check', None)])
        self.assertIsNotNone(terminal.events_path)
        self.assertEqual(terminal.events_path.stat().st_size, 0)
        terminal.close()

    def test_send_surfaces_blocked_error_and_wait_detects_terminal_exit(self):
        # Arrange
        self.write_foreman_role()
        terminal = self._build_terminal(replies=False)
        self.addCleanup(terminal.close)
        terminal.start()
        self.control.set_status(terminal.target.terminal_id, 'blocked', app='pi')

        # Act / Assert: blocked send fails clearly without losing session
        with self.assertRaisesRegex(FactoryError, 'blocked'):
            terminal.send('should fail while blocked')
        self.control.set_status(terminal.target.terminal_id, 'idle', app='pi')
        terminal.send('EXIT_FAKE')

        with self.assertRaisesRegex(FactoryError, 'exited'):
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline:
                terminal.wait(0.1)

    def test_startup_timeout_cleans_up_terminal_and_raises_with_attach_guidance(self):
        # Arrange
        self.write_foreman_role()
        deadlines = AgentShellLifecycleDeadlines(parent_ready=0.4, controller_close=4.0)
        terminal = self._build_terminal(
            env_overrides={'FAKE_PI_NO_READY': '1'},
            deadlines=deadlines,
        )
        self.addCleanup(terminal.close)

        # Act / Assert
        with self.assertRaisesRegex(FactoryError, 'hc attach'):
            terminal.start()
        requests = self.control.requests()
        self.assertTrue(any(r['method'] == 'terminal.kill' for r in requests))
        self.assertTrue(any(r['method'] == 'terminal.rm' for r in requests))

    def test_close_refuses_to_kill_recycled_terminal_and_invalid_input_not_uncertain(self):
        # Arrange
        self.write_foreman_role()
        terminal = self._build_terminal()
        terminal.start()
        original_target = terminal.target
        assert original_target is not None
        real_pid = original_target.terminal_pid
        def _kill_if_alive() -> None:
            try:
                os.kill(real_pid, signal.SIGKILL)
            except ProcessLookupError:
                pass

        self.addCleanup(_kill_if_alive)

        # Act 1: control character rejected pre-RPC without claiming uncertain delivery
        with self.assertRaisesRegex(FactoryError, 'rejected before send'):
            terminal.send('bad\rcontrol')

        # Act 2: recycle address t1 to a different created_ms; close() must NOT kill or rm t1!
        self.control.recycle_terminal(
            original_target.terminal_id, created_ms=original_target.created_ms + 5000,
        )
        self.control.clear_requests()
        with self.assertRaisesRegex(FactoryError, 'identity changed'):
            terminal.close()
        methods = [r['method'] for r in self.control.requests()]

        # Assert
        self.assertNotIn('terminal.kill', methods)
        self.assertNotIn('terminal.rm', methods)
        # Restore created_ms and clean up real child in fake_hc
        self.control.recycle_terminal(
            original_target.terminal_id, created_ms=original_target.created_ms,
        )
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        client.kill_terminal_sync(original_target.terminal_id)
        client.remove_terminal_sync(original_target.terminal_id)

    def test_close_raises_on_cleanup_failure_for_watch_status(self):
        # Arrange
        self.write_foreman_role()
        deadlines = AgentShellLifecycleDeadlines(controller_close=0.5)
        terminal = self._build_terminal(deadlines=deadlines)
        terminal.start()
        terminal_id = terminal.target.terminal_id
        self.control.enqueue_raw_reply(line='not-json\n')
        self.addCleanup(
            lambda: shutil.rmtree(self.workspace / '.factory/runtime/herdr', ignore_errors=True)
        )

        # Act / Assert
        with self.assertRaises(FactoryError):
            terminal.close()
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        client.kill_terminal_sync(terminal_id)
        client.remove_terminal_sync(terminal_id)

    def test_compact_needed_event_sends_compact_when_idle_and_skips_when_busy(self):
        # Arrange
        self.write_foreman_role()
        terminal = self._build_terminal(replies=True)
        terminal.start()
        self.addCleanup(terminal.close)

        # Act 1: trigger compact_needed while idle
        terminal.send('EMIT_COMPACT_IDLE')
        replies_idle = terminal.wait(0.6)

        # Assert 1: /compact sent and no spurious reply forwarded to Discord
        self.assertEqual(replies_idle, [])
        inputs = [r['text'] for r in self.pi_records() if r.get('kind') == 'input']
        self.assertIn('/compact', inputs)
        send_reqs = [
            r['params'] for r in self.control.requests()
            if r['method'] == 'terminal.send' and r['params'].get('text') == '/compact'
        ]
        self.assertTrue(send_reqs)
        self.assertEqual(send_reqs[0].get('if'), 'idle')

        # Act 2: set working, confirm observed by hc, then trigger compact_needed -> skipped cleanly
        compact_count_before = inputs.count('/compact')
        compact_rpcs_before = len(send_reqs)
        terminal.send('SET_WORKING')
        assert terminal.target is not None
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        deadline = time.monotonic() + 3.0
        while time.monotonic() < deadline:
            info = client.get_terminal_sync(terminal.target.terminal_id)
            if (info.get('status') or {}).get('state') == 'working':
                break
            time.sleep(0.02)
        terminal.send('EMIT_COMPACT_BUSY')
        replies_busy = terminal.wait(0.4)

        # Assert 2: RPC was attempted with if='idle' and rejected cleanly; no second /compact input
        self.assertEqual(replies_busy, [])
        compact_rpcs_after = [
            r['params'] for r in self.control.requests()
            if r['method'] == 'terminal.send' and r['params'].get('text') == '/compact'
        ]
        self.assertEqual(len(compact_rpcs_after), compact_rpcs_before + 1)
        self.assertEqual(compact_rpcs_after[-1].get('if'), 'idle')
        inputs_after = [r['text'] for r in self.pi_records() if r.get('kind') == 'input']
        self.assertEqual(inputs_after.count('/compact'), compact_count_before)


class HerdrForemanOwnerContractTests(PersistentForemanContract, unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name).resolve()
        self.runtime = self.workspace / '.factory/runtime/foreman'

    def owner(self):
        from forgetful_factory.agents.adapters.herdr.owner import HerdrForemanOwner

        return HerdrForemanOwner(self.workspace, 'python3', host=HerdrHost())

    def save_unreadable_record(self):
        self.runtime.mkdir(parents=True, mode=0o700)
        (self.runtime / 'owner.json').write_text('{unreadable', encoding='utf-8')

    def save_silent_owner(self, foreman: str):
        self.runtime.mkdir(parents=True, mode=0o700)
        (self.runtime / 'owner.json').write_text(json.dumps({
            'workspace': str(self.workspace),
            'run_id': 'run',
            'foreman': foreman,
            'watcher': 'stopped',
            'target': None,
        }), encoding='utf-8')


class HerdrForemanOwnerTests(HerdrLifecycleFixture):
    def _build_owner(
        self,
        *,
        settings: RuntimeSettings | None = None,
        deadlines: AgentShellLifecycleDeadlines | None = None,
    ):
        from forgetful_factory.agents.adapters.herdr.owner import HerdrForemanOwner

        host = HerdrHost(settings or RuntimeSettings(kind='herdr', session=self.session))
        return HerdrForemanOwner(
            self.workspace,
            sys.executable,
            deadlines or AgentShellLifecycleDeadlines(),
            host=host,
        )

    def _launch_payload(self, role_dir: Path) -> dict:
        return {
            'cwd': str(role_dir),
            'model': 'provider/model',
            'effort': 'high',
            'resources': {},
            'session_name': f'factory-foreman-{uuid.uuid4().hex[:12]}',
            'prompt': None,
        }

    def test_owner_preflight_requires_hc_before_spawning(self):
        # Arrange
        self.write_foreman_role()
        owner = self._build_owner()
        missing_path = self.root / 'empty-bin'
        missing_path.mkdir()
        env = dict(self.env, PATH=str(missing_path))

        # Act / Assert
        with self.assertRaisesRegex(FactoryError, 'hc'):
            owner.start(env, self._launch_payload(self.workspace / '.factory/agents/foreman'))
        self.assertIsNone(owner.saved())

    def test_owner_start_status_report_and_survives_hc_server_restart(self):
        # Arrange
        role_dir = self.write_foreman_role()
        owner = self._build_owner()
        self.addCleanup(self.cleanup_owner_and_target, owner)

        # Act
        started = owner.start(self.env, self._launch_payload(role_dir))
        live_status = owner.status()
        live_report = owner.report()
        target = validate_herdr_target(started['target'])
        new_server_pid = self.control.restart_server()
        time.sleep(1.3)
        after_restart = owner.status()

        # Assert
        self.assertEqual(started['foreman'], 'ready')
        self.assertEqual(started['watcher'], 'stopped')
        self.assertEqual(live_status['owner_pid'] > 0, True)
        self.assertEqual(live_report['observation'], 'live')
        self.assertEqual(live_report['foreman'], 'ready')
        self.assertEqual(after_restart['foreman'], 'ready')
        self.assertEqual(after_restart['target'], target.to_dict())
        self.assertNotEqual(new_server_pid, target.server_pid)
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        client.send_text_sync(target, 'After restart ping')
        deadline = time.monotonic() + 3.0
        while time.monotonic() < deadline:
            inputs = [r for r in self.pi_records() if r.get('kind') == 'input']
            if any(r['text'] == 'After restart ping' for r in inputs):
                break
            time.sleep(0.05)
        self.assertTrue(any(r.get('kind') == 'input' and r['text'] == 'After restart ping'
                            for r in self.pi_records()))

    def test_owner_reports_error_when_foreman_exits_before_ready(self):
        # Arrange
        role_dir = self.write_foreman_role()
        owner = self._build_owner(deadlines=AgentShellLifecycleDeadlines(owner_ready=5.0))
        env = dict(self.env, FAKE_PI_EXIT_EARLY='1')

        # Act / Assert: handover fails with FactoryError rather than succeeding with 'stopped'.
        with self.assertRaisesRegex(FactoryError, 'exited before startup readiness'):
            owner.start(env, self._launch_payload(role_dir))
        saved = owner.saved()
        self.assertIsNotNone(saved)
        self.assertEqual(saved['foreman'], 'stopped')

    def test_owner_records_stopped_when_foreman_finishes_cleanly(self):
        # Arrange
        role_dir = self.write_foreman_role()
        owner = self._build_owner()
        self.addCleanup(self.cleanup_owner_and_target, owner)
        started = owner.start(self.env, self._launch_payload(role_dir))
        target = validate_herdr_target(started['target'])
        owner_pid = owner.status()['owner_pid']
        owner_fd = open_pidfd(owner_pid)
        self.addCleanup(close_pidfd, owner_fd)

        # Act
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        client.send_text_sync(target, 'EXIT_FAKE')
        ready = select.select([owner_fd], [], [], 10.0)[0]

        # Assert
        self.assertTrue(ready, 'Owner daemon did not exit after Foreman finished')
        saved = owner.saved()
        self.assertIsNotNone(saved)
        self.assertEqual(saved['foreman'], 'stopped')
        report = owner.report()
        self.assertEqual(report['observation'], 'saved')
        self.assertNotIn('recovery', report)
        with self.assertRaises(FactoryError):
            client.get_terminal_sync(target.terminal_id)

    def test_owner_latches_unknown_without_killing_when_hc_stops_or_identity_changes(self):
        # Arrange: Case 1 — hc becomes unreachable while Foreman process remains alive
        role_dir = self.write_foreman_role()
        owner = self._build_owner()
        self.addCleanup(self.cleanup_owner_and_target, owner)
        started = owner.start(self.env, self._launch_payload(role_dir))
        target = validate_herdr_target(started['target'])
        owner_fd = open_pidfd(owner.status()['owner_pid'])
        self.addCleanup(close_pidfd, owner_fd)
        hc_shim = self.bin / 'hc'
        orig_hc = hc_shim.read_text(encoding='utf-8')
        self.addCleanup(lambda: hc_shim.write_text(orig_hc, encoding='utf-8'))

        # Act: make new hc connect calls fail, then drop active server connections
        hc_shim.write_text('#!/bin/sh\necho "hc unreachable" >&2\nexit 1\n', encoding='utf-8')
        self.control.restart_server()
        ready = select.select([owner_fd], [], [], 10.0)[0]

        # Assert: owner latches unknown, does not kill or replace the live Foreman
        self.assertTrue(ready, 'Owner did not exit when hc became unreachable')
        saved = owner.saved()
        self.assertEqual(saved['foreman'], 'unknown')
        self.assertTrue(saved.get('warning'))
        os.kill(target.terminal_pid, 0)
        hc_shim.write_text(orig_hc, encoding='utf-8')
        hc_shim.chmod(0o755)
        self.control.clear_requests()

        # Arrange: Case 2 — terminal identity mismatch (recycled created_ms)
        ws2 = self.root / 'ws2'
        ws2.mkdir()
        role2 = self.write_foreman_role(ws2)
        from forgetful_factory.agents.adapters.herdr.owner import HerdrForemanOwner

        owner2 = HerdrForemanOwner(
            ws2,
            sys.executable,
            host=HerdrHost(RuntimeSettings(kind='herdr', session=self.session)),
        )
        self.addCleanup(self.cleanup_owner_and_target, owner2)
        started2 = owner2.start(self.env, self._launch_payload(role2))
        target2 = validate_herdr_target(started2['target'])
        owner2_fd = open_pidfd(owner2.status()['owner_pid'])
        self.addCleanup(close_pidfd, owner2_fd)

        # Act
        self.control.clear_requests()
        self.control.recycle_terminal(target2.terminal_id, created_ms=target2.created_ms + 99)
        ready2 = select.select([owner2_fd], [], [], 10.0)[0]

        # Assert: owner latches unknown and leaves mismatched terminal untouched
        self.assertTrue(ready2, 'Owner did not exit after terminal identity mismatch')
        saved2 = owner2.saved()
        self.assertEqual(saved2['foreman'], 'unknown')
        self.assertTrue(saved2.get('warning'))
        os.kill(target2.terminal_pid, 0)
        methods = [r['method'] for r in self.control.requests()]
        self.assertNotIn('terminal.kill', methods)
        self.assertNotIn('terminal.rm', methods)
        self.assertNotIn('terminal.run', methods)

        # Arrange: Case 3 — stop_server kills daemon & terminal; pidfd cannot confirm finished
        ws3 = self.root / 'ws3'
        ws3.mkdir()
        role3 = self.write_foreman_role(ws3)
        owner3 = HerdrForemanOwner(
            ws3,
            sys.executable,
            host=HerdrHost(RuntimeSettings(kind='herdr', session=self.session)),
        )
        self.addCleanup(self.cleanup_owner_and_target, owner3)
        started3 = owner3.start(self.env, self._launch_payload(role3))
        owner3_fd = open_pidfd(owner3.status()['owner_pid'])
        self.addCleanup(close_pidfd, owner3_fd)
        self.assertTrue(started3['foreman'] == 'ready')

        # Act
        self.control.stop_server()
        ready3 = select.select([owner3_fd], [], [], 10.0)[0]

        # Assert
        self.assertTrue(ready3, 'Owner did not exit after hc daemon stopped')
        saved3 = owner3.saved()
        self.assertEqual(saved3['foreman'], 'unknown')
        self.assertTrue(saved3.get('warning'))

    def test_owner_latches_unknown_when_pidfd_open_is_unavailable(self):
        # Arrange: inject sitecustomize disabling os.pidfd_open inside daemon subprocess
        role_dir = self.write_foreman_role()
        owner = self._build_owner()
        self.addCleanup(self.cleanup_owner_and_target, owner)
        hook_dir = self.root / 'no-pidfd-hook'
        hook_dir.mkdir()
        (hook_dir / 'sitecustomize.py').write_text(
            'import ctypes, os\n'
            'if hasattr(os, "pidfd_open"):\n'
            '    delattr(os, "pidfd_open")\n'
            'orig_cdll = ctypes.CDLL\n'
            'class PatchedCDLL:\n'
            '    def __init__(self, *args, **kwargs):\n'
            '        self._inner = orig_cdll(*args, **kwargs)\n'
            '    def __getattr__(self, name):\n'
            '        if name == "pidfd_open":\n'
            '            def fail(*_a, **_kw):\n'
            '                ctypes.set_errno(38)\n'
            '                return -1\n'
            '            return fail\n'
            '        return getattr(self._inner, name)\n'
            'ctypes.CDLL = PatchedCDLL\n',
            encoding='utf-8',
        )
        env = dict(
            self.env,
            PYTHONPATH=os.pathsep.join((str(hook_dir), self.env['PYTHONPATH'])),
        )

        # Act
        started = owner.start(env, self._launch_payload(role_dir))

        # Assert
        self.assertEqual(started['foreman'], 'unknown')
        self.assertIn('uncertain', started.get('warning', ''))
        with self.assertRaisesRegex(FactoryError, 'not ready'):
            request(self.workspace, 'start', existing=False, interval=1.0)

    def test_owner_pre_adoption_disconnect_cleans_up_terminal_and_records_stopped(self):
        # Arrange
        role_dir = self.write_foreman_role()
        owner = self._build_owner()
        self.addCleanup(self.cleanup_owner_and_target, owner)
        parent, child = socket.socketpair()
        self.addCleanup(parent.close)
        proc = subprocess.Popen(
            [
                sys.executable, '-P', '-m', 'forgetful_factory.agents.adapters.herdr.owner',
                str(self.workspace), sys.executable, str(child.fileno()),
            ],
            pass_fds=(child.fileno(),),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=self.env,
        )
        child.close()
        launch = {
            **self._launch_payload(role_dir),
            'host': HerdrHost(RuntimeSettings(kind='herdr', session=self.session)).spec(),
            'deadlines': {
                'controller_ready': 30, 'controller_send': 10, 'controller_close': 8,
                'parent_ready': 35, 'owner_watcher_start': 30, 'owner_watcher_stop': 5,
                'owner_ready': 35, 'owner_controller_close': 20,
                'owner_pre_adoption_cleanup': 45,
            },
        }
        parent.settimeout(15)
        parent.sendall((json.dumps(launch) + '\n').encode('utf-8'))
        with parent.makefile('rb') as stream:
            handover = json.loads(stream.readline().decode('utf-8'))
        self.assertEqual(handover['foreman'], 'ready')
        terminal_id = handover['target']['terminal_id']

        # Act: disconnect without sending adopt\n
        parent.close()
        proc.communicate(timeout=15)

        # Assert
        self.assertEqual(proc.returncode, 0)
        saved = owner.saved()
        self.assertEqual(saved['foreman'], 'stopped')
        requests = self.control.requests()
        self.assertTrue(any(r['method'] == 'terminal.kill'
                            and r['params']['terminal'] == terminal_id for r in requests))
        self.assertTrue(any(r['method'] == 'terminal.rm'
                            and r['params']['terminal'] == terminal_id for r in requests))

    def test_borrowed_watcher_protocol_and_delivery_error_latch(self):
        # Arrange: initialize a real herdr factory so managed watch --start works end-to-end
        repo = self.create_git_repo()
        init = subprocess.run(
            [
                sys.executable, '-m', 'forgetful_factory', 'init',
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
            ],
            cwd=self.workspace,
            env=self.env,
            input='1\ny\n',
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(init.returncode, 0, init.stderr)
        owner = self._build_owner()
        self.addCleanup(self.cleanup_owner_and_target, owner)
        started = owner.start(
            self.env,
            self._launch_payload(self.workspace / '.factory/agents/foreman'),
        )
        target = validate_herdr_target(started['target'])

        # Act: start managed watcher via control socket, verify running, then stop
        watching = request(self.workspace, 'start', existing=False, interval=0.2)
        self.assertEqual(watching['watcher'], 'running')
        stopped = request(self.workspace, 'stop')
        self.assertEqual(stopped['watcher'], 'stopped')

        # Now verify 'blocked' stops watcher WITHOUT latching delivery uncertain
        self.control.set_send_error(
            target.terminal_id, 'blocked', message='blocked on dialog', once=True,
        )
        self.gh_state.write_text(json.dumps({
            'sources': {'team/app': [[{
                'number': 1, 'title': 'Issue 1', 'body': 'Body', 'state': 'open',
                'html_url': 'https://github.com/team/app/issues/1',
                'updated_at': '2026-01-01T00:00:00Z',
                'labels': [{'name': 'factory'}],
            }]]},
        }))
        started_blocked = request(self.workspace, 'start', existing=True, interval=0.2)
        self.assertEqual(started_blocked['watcher'], 'running')
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            current = owner.status()
            if current['watcher'] != 'running':
                break
            time.sleep(0.1)
        after_blocked = owner.status()
        self.assertEqual(after_blocked['foreman'], 'ready')
        self.assertEqual(after_blocked['watcher'], 'failed')
        self.assertNotIn('delivery uncertain', after_blocked.get('warning', ''))
        self.assertEqual(after_blocked['target'], target.to_dict())

        # Genuine uncertain transport failure DOES latch delivery uncertain and blocks restarts
        self.control.set_send_error(
            target.terminal_id, 'transport', message='socket dropped mid-send', once=True,
        )
        self.gh_state.write_text(json.dumps({
            'sources': {'team/app': [[{
                'number': 2, 'title': 'Issue 2', 'body': 'Body', 'state': 'open',
                'html_url': 'https://github.com/team/app/issues/2',
                'updated_at': '2026-01-02T00:00:00Z',
                'labels': [{'name': 'factory'}],
            }]]},
        }))
        started_fail = request(self.workspace, 'start', existing=True, interval=0.2)
        self.assertEqual(started_fail['watcher'], 'running')
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            current = owner.status()
            if current['watcher'] != 'running':
                break
            time.sleep(0.1)
        after_err = owner.status()

        # Assert
        self.assertEqual(after_err['foreman'], 'ready')
        self.assertEqual(after_err['watcher'], 'failed')
        self.assertIn('delivery uncertain', after_err.get('warning', ''))
        self.assertEqual(after_err['target'], target.to_dict())
        with self.assertRaisesRegex(FactoryError, 'delivery uncertain'):
            request(self.workspace, 'start', existing=False, interval=1.0)
        # BorrowedForemanTerminal type check sanity
        self.assertTrue(callable(BorrowedForemanTerminal.send))

    def test_owner_subscribe_loop_refuses_spoofed_finished_on_core_mismatch(self):
        # Arrange
        import asyncio
        from unittest.mock import AsyncMock

        from forgetful_factory.agents.adapters.herdr.owner import HerdrOwnerDaemon

        async def exercise():
            foreman_dir = self.workspace / '.factory/runtime/foreman'
            foreman_dir.mkdir(parents=True, mode=0o700)
            daemon = HerdrOwnerDaemon(
                self.workspace, sys.executable, foreman_dir,
            )
            daemon.ready.set_result(None)
            target = validate_herdr_target({
                'session': self.session,
                'core_id': 'original-core',
                'server_pid': 100,
                'terminal_id': 't1',
                'created_ms': 12345,
                'terminal_pid': os.getpid(),
            })

            async def spoofed_stream(**_kwargs):
                yield {'type': 'finished', 'terminal': 't1', 'seq': 1, 'data': {}}

            class StubClient:
                subscribe_events = staticmethod(spoofed_stream)
                server_status = AsyncMock(
                    return_value={'core': {'id': 'replaced-core'}, 'pid': 200},
                )
                get_terminal = AsyncMock(return_value={
                    'address': 't1', 'created_ms': 12345, 'pid': os.getpid(), 'state': 'finished',
                })
                verify_target = AsyncMock(side_effect=FactoryError('unexpected'))

            from forgetful_factory.agents.adapters.herdr.client import HerdrError

            StubClient.verify_target = AsyncMock(side_effect=HerdrError('core mismatch'))
            daemon.client = StubClient()
            await daemon._subscribe_loop(target)
            return daemon

        daemon = asyncio.run(exercise())
        self.assertEqual(daemon.state['foreman'], 'unknown')
        self.assertFalse(daemon._finished_confirmed.is_set())

    def test_client_run_terminal_skips_kill_on_core_mismatch_during_validation(self):
        # Arrange
        import asyncio
        from unittest.mock import AsyncMock

        async def exercise():
            client = HerdrClient(self.workspace, session=self.session, env=self.env)
            calls = {'status': 0}

            async def fake_status():
                calls['status'] += 1
                core = 'core-1' if calls['status'] == 1 else 'core-2'
                return {'core': {'id': core}, 'pid': 100}

            client.server_status = fake_status
            client._rpc = AsyncMock(return_value={'address': 't1', 'created_ms': 999})
            client.get_terminal = AsyncMock(return_value={'address': 't1', 'state': 'live'})
            client.kill_terminal = AsyncMock()
            client.remove_terminal = AsyncMock()
            with self.assertRaisesRegex(FactoryError, 'core identity changed'):
                await client.run_terminal(['echo'], self.workspace)
            client.kill_terminal.assert_not_called()
            client.remove_terminal.assert_not_called()

        asyncio.run(exercise())

    def test_owner_sends_compact_when_idle_and_survives_busy_compact_skip(self):
        # Arrange
        role_dir = self.write_foreman_role()
        owner = self._build_owner()
        started = owner.start(self.env, self._launch_payload(role_dir))
        self.addCleanup(self.cleanup_owner_and_target, owner)
        self.assertEqual(started['foreman'], 'ready')

        # Act 1: ask Foreman to emit compact_needed while idle, via fake_hc send
        tid = started['target']['terminal_id']
        client = HerdrClient(self.workspace, session=self.session, env=self.env)
        client.send_text_sync(validate_herdr_target(started['target']), 'EMIT_COMPACT_IDLE')
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            inputs = [r['text'] for r in self.pi_records() if r.get('kind') == 'input']
            if '/compact' in inputs:
                break
            time.sleep(0.05)

        # Assert 1: owner daemon sent /compact with if='idle'
        inputs = [r['text'] for r in self.pi_records() if r.get('kind') == 'input']
        self.assertIn('/compact', inputs)
        send_reqs = [
            r['params'] for r in self.control.requests()
            if r['method'] == 'terminal.send' and r['params'].get('text') == '/compact'
        ]
        self.assertTrue(send_reqs)
        self.assertEqual(send_reqs[0].get('if'), 'idle')

        # Act 2: mark working, confirm observed, then emit compact_needed -> wait for observed RPC
        count_before = inputs.count('/compact')
        rpcs_before = len(send_reqs)
        target_obj = validate_herdr_target(started['target'])
        client.send_text_sync(target_obj, 'SET_WORKING')
        deadline = time.monotonic() + 3.0
        while time.monotonic() < deadline:
            info = client.get_terminal_sync(tid)
            if (info.get('status') or {}).get('state') == 'working':
                break
            time.sleep(0.02)
        client.send_text_sync(target_obj, 'EMIT_COMPACT_BUSY')
        deadline = time.monotonic() + 5.0
        compact_rpcs_after: list[dict] = []
        while time.monotonic() < deadline:
            compact_rpcs_after = [
                r['params'] for r in self.control.requests()
                if r['method'] == 'terminal.send' and r['params'].get('text') == '/compact'
            ]
            if len(compact_rpcs_after) > rpcs_before:
                break
            time.sleep(0.05)

        # Assert 2: second RPC with if='idle' was attempted & skipped without warning or input
        self.assertEqual(len(compact_rpcs_after), rpcs_before + 1)
        self.assertEqual(compact_rpcs_after[-1].get('if'), 'idle')
        status = owner.status()
        self.assertEqual(status['foreman'], 'ready')
        self.assertNotIn('warning', status)
        inputs_after = [r['text'] for r in self.pi_records() if r.get('kind') == 'input']
        self.assertEqual(inputs_after.count('/compact'), count_before)

    def test_owner_startup_batch_preserves_compact_and_relay_preempts_delayed_compact(self):
        # Arrange: exercises ready+compact_needed in one batch and preemption by watcher relay.
        import asyncio
        from unittest.mock import AsyncMock

        from forgetful_factory.agents.adapters.herdr.owner import HerdrOwnerDaemon
        from forgetful_factory.agents.adapters.herdr.supervision import EventLogTailer

        async def exercise() -> tuple[bool, list[str], bool]:
            daemon = HerdrOwnerDaemon(self.workspace, sys.executable, self.root)
            events_path = self.root / 'batch-events.jsonl'
            events_path.write_text(
                json.dumps({'kind': 'ready', 'session_id': 's1'}) + '\n'
                + json.dumps({'kind': 'compact_needed', 'tokens': 310000}) + '\n',
                encoding='utf-8',
            )
            fd = os.open(events_path, os.O_RDONLY)
            try:
                daemon._tailer = EventLogTailer(fd)
                became_ready = daemon._poll_owner_ready_event()
            finally:
                daemon._tailer.close()
                daemon._tailer = None
            pending_after_batch = daemon._pending_compact

            # Simulate a slow compaction send that must be preempted immediately by _relay_request.
            daemon.state['foreman'] = 'ready'
            daemon.target = validate_herdr_target({
                'session': self.session, 'core_id': 'c1', 'server_pid': os.getpid(),
                'terminal_id': 't1', 'created_ms': 1000, 'terminal_pid': os.getpid(),
            })
            delivered: list[str] = []

            async def fake_send(_target, text):
                delivered.append(text)

            stub_send = type('StubSend', (), {'send_text': AsyncMock(side_effect=fake_send)})
            daemon.send_client = stub_send()
            started_compact = asyncio.Event()

            async def slow_compact() -> None:
                async with daemon.delivery:
                    started_compact.set()
                    await asyncio.sleep(30.0)

            compact_task = asyncio.create_task(slow_compact())
            daemon._compact_task = compact_task
            await started_compact.wait()
            await asyncio.wait_for(
                daemon._relay_request({'operation': 'send', 'text': 'watcher alert'}),
                timeout=2.0,
            )
            preempted = compact_task.cancelled() and daemon._compact_task is None
            return became_ready and pending_after_batch, delivered, preempted

        batch_ok, delivered, cancelled = asyncio.run(exercise())
        self.assertTrue(batch_ok)
        self.assertTrue(cancelled)
        self.assertEqual(delivered, ['watcher alert'])


class HerdrAgentTeamContractTests(AgentTeamContract, unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name) / 'factory'
        self.workspace.mkdir()
        self.home = str(Path(directory.name) / 'native pi')
        Path(self.home).mkdir()

    def team(self):
        return PiAgentTeam(
            self.workspace,
            role_environment=lambda connection, home: dict(os.environ),
            missing_tools=lambda connection: [],
            runtime_kind='herdr',
        )


class HerdrCompositionAndCliTests(HerdrLifecycleFixture):
    def _cli(self, *args: str, input_text: str | None = None,
             env_extra: dict[str, str] | None = None) -> subprocess.CompletedProcess:
        env = dict(self.env)
        if env_extra:
            env.update(env_extra)
        return subprocess.run(
            [sys.executable, '-m', 'forgetful_factory', *args],
            cwd=self.workspace,
            env=env,
            input=input_text,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def _init_herdr(self, repo: Path, *extra: str) -> subprocess.CompletedProcess:
        return self._cli(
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
            *extra,
            input_text='1\ny\n' if '--assisted' not in extra else None,
        )

    def test_init_herdr_provisions_delegation_without_agentshell_or_pi_depth_file(self):
        # Arrange: deliberately omit extensions/agentshell.json from Pi home
        repo = self.create_git_repo()
        self.assertFalse((self.pi_home / 'extensions/agentshell.json').exists())
        self.env['PROFILE_LOG'] = str(self.root / 'profile-calls.jsonl')

        # Act
        result = self._init_herdr(repo)

        # Assert
        self.assertEqual(result.returncode, 0, result.stderr)
        expected_skill = (
            resource_root() / 'herdr/skills/herdr-delegation/SKILL.md'
        ).read_text(encoding='utf-8')
        agents = self.workspace / '.factory/agents'
        for role in ('foreman', 'feature-owner'):
            self.assertEqual(
                (agents / role / 'skills/herdr-delegation/SKILL.md').read_text(encoding='utf-8'),
                expected_skill,
            )
            doc = json.loads((agents / role / 'agent.json').read_text(encoding='utf-8'))
            self.assertEqual(doc['roster'], {'enabled': False, 'roles': []})
            self.assertNotIn(
                '../../resources/agentshell/extensions/agentshell.ts',
                doc['agent']['resources']['extensions'],
            )
        research = json.loads((agents / 'research/agent.json').read_text(encoding='utf-8'))
        self.assertEqual(research['roster'], {'enabled': False, 'roles': []})
        self.assertFalse((self.workspace / '.factory/resources/agentshell').exists())

        # prepare_foreman_launch sets FACTORY_HERDR_LAUNCH & FACTORY_HIDDEN_ENV, omits roster
        config = load_configuration(self.workspace)
        conn = ForgetfulConnection(database=str(self.workspace / '.factory/data/forgetful.db'))
        with patch.dict(os.environ, self.env, clear=True):
            team, launch_env, launch = prepare_foreman_launch(config, self.workspace)
            self.assertEqual(team.runtime_kind, 'herdr')
            self.assertEqual(
                launch_env['FACTORY_HERDR_LAUNCH'],
                str((self.workspace / '.factory/runtime/herdr/launch-role').absolute()),
            )
            self.assertIn('DISCORD_BOT_TOKEN', launch_env['FACTORY_HIDDEN_ENV'])
            self.assertNotIn('PI_AGENTSHELL_ROSTER_FILE', launch_env)
            self.assertIn('cwd', launch)

            # list_models uses list_native_models directly (pi --no-approve --list-models)
            models = team.list_models(conn, cwd=self.workspace)
            self.assertEqual(models, ['provider/model'])

            # selected_launch requires herdr-delegation skill on herdr
            delegation_skill = agents / 'foreman/skills/herdr-delegation/SKILL.md'
            delegation_skill.unlink()
            with self.assertRaisesRegex(FactoryError, 'herdr-delegation'):
                team.selected_launch(config.foreman_agent_file, conn)

        # validate_depth enforces FACTORY_AGENT_DEPTH on herdr
        with patch.dict(os.environ, {'FACTORY_AGENT_DEPTH': '1'}):
            with self.assertRaisesRegex(FactoryError, 'Factory subagent'):
                CoordinatorProfiles(self.workspace, runtime_kind='herdr').validate_depth(
                    str(self.pi_home),
                )

    def test_assisted_init_foreman_attach_and_standalone_foreman_on_herdr(self):
        # Arrange
        repo = self.create_git_repo()
        result = self._init_herdr(repo, '--assisted')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f'Enter Foreman: HC_SESSION={self.session} hc attach ', result.stdout)
        self.assertIn('Setup is incomplete', result.stdout)

        # Act / Assert: status, attach, finalize, watch --start/--stop, exit, relaunch foreman
        status_proc = self._cli('watch', '--workspace', str(self.workspace), '--status')
        self.assertEqual(status_proc.returncode, 0, status_proc.stderr)
        status = json.loads(status_proc.stdout)
        self.assertEqual(status['foreman'], 'ready')
        self.assertEqual(status['setup'], 'incomplete')
        target = validate_herdr_target(status['target'])
        self.addCleanup(
            lambda: self._kill_owner_if_alive(self._cli(
                'watch', '--workspace', str(self.workspace), '--status',
            )),
        )

        attach_proc = self._cli('foreman', '--workspace', str(self.workspace), '--attach')
        self.assertEqual(attach_proc.returncode, 0, attach_proc.stderr)
        self.assertIn(
            f'Enter Foreman: HC_SESSION={self.session} hc attach {target.terminal_id}',
            attach_proc.stdout,
        )

        launches = [r for r in self.pi_records() if r.get('kind') == 'launch']
        self.assertTrue(launches)
        self.assertIsNone(launches[0]['roster'])
        self.assertTrue(launches[0]['herdr_launch'].endswith('/launch-role'))

        fin = self._cli(
            'init', '--workspace', str(self.workspace), '--finalize', '--delegated-work-stopped',
            input_text='1\ny\n',
        )
        self.assertEqual(fin.returncode, 0, fin.stderr)
        start_w = self._cli(
            'watch', '--workspace', str(self.workspace), '--start', '--new-only',
            '--interval', '0.1',
        )
        self.assertEqual(start_w.returncode, 0, start_w.stderr)
        self.assertEqual(json.loads(start_w.stdout)['watcher'], 'running')
        stop_w = self._cli('watch', '--workspace', str(self.workspace), '--stop')
        self.assertEqual(stop_w.returncode, 0, stop_w.stderr)
        self.assertEqual(json.loads(stop_w.stdout)['watcher'], 'stopped')

        owner_fd = open_pidfd(status['owner_pid'])
        self.addCleanup(close_pidfd, owner_fd)
        HerdrClient(self.workspace, env=self.env).send_text_sync(target, 'EXIT_FAKE')
        self.assertTrue(select.select([owner_fd], [], [], 10.0)[0])

        relaunch = self._cli('foreman', '--workspace', str(self.workspace))
        self.assertEqual(relaunch.returncode, 0, relaunch.stderr)
        relaunch_status = json.loads(
            self._cli('watch', '--workspace', str(self.workspace), '--status').stdout,
        )
        self.assertEqual(relaunch_status['foreman'], 'ready')
        self.assertNotEqual(relaunch_status['target']['terminal_id'], target.terminal_id)
        HerdrClient(self.workspace, env=self.env).send_text_sync(
            validate_herdr_target(relaunch_status['target']), 'EXIT_FAKE',
        )

    @staticmethod
    def _kill_owner_if_alive(status_proc: subprocess.CompletedProcess) -> None:
        if status_proc.returncode != 0:
            return
        data = json.loads(status_proc.stdout)
        pid = data.get('owner_pid')
        if pid:
            try:
                os.kill(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    def test_plain_watch_end_to_end_uses_herdr_terminal_and_hides_secrets(self):
        # Arrange
        repo = self.create_git_repo()
        init = self._init_herdr(repo)
        self.assertEqual(init.returncode, 0, init.stderr)
        self.gh_state.write_text(json.dumps({
            'sources': {'team/app': [[{
                'number': 11,
                'title': 'Herdr issue',
                'body': 'Verify watch',
                'state': 'open',
                'html_url': 'https://github.com/team/app/issues/11',
                'updated_at': '2026-01-01T00:00:00Z',
                'labels': [{'name': 'factory'}],
            }]]},
        }), encoding='utf-8')
        env = dict(self.env, DISCORD_BOT_TOKEN='secret-discord-token')
        watcher = subprocess.Popen(
            [
                sys.executable, '-m', 'forgetful_factory', 'watch',
                '--workspace', str(self.workspace), '--existing', '--interval', '0.1',
            ],
            cwd=self.workspace,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self.addCleanup(lambda: watcher.kill() if watcher.poll() is None else None)

        # Act: wait for issue submission + live plain watch status
        live_status = None
        deadline = time.monotonic() + 15.0
        while time.monotonic() < deadline:
            inputs = [r for r in self.pi_records() if r.get('kind') == 'input']
            if inputs:
                st = self._cli('watch', '--workspace', str(self.workspace), '--status')
                if st.returncode == 0:
                    candidate = json.loads(st.stdout)
                    if candidate.get('observation') == 'live':
                        live_status = candidate
                        break
            if watcher.poll() is not None:
                break
            time.sleep(0.05)

        self.assertIsNotNone(live_status, 'Plain watch never reached live ready + submission')
        watcher.send_signal(signal.SIGINT)
        stdout, stderr = watcher.communicate(timeout=15)

        # Assert
        self.assertEqual(live_status['source'], 'plain_watch')
        self.assertEqual(live_status['foreman'], 'ready')
        self.assertIn('Watcher owns Foreman and closes it on stop.', stdout)
        launches = [r for r in self.pi_records() if r.get('kind') == 'launch']
        self.assertTrue(launches)
        self.assertFalse(launches[0]['has_discord_token'])
        self.assertIn('Herdr issue', ' '.join(
            r['text'] for r in self.pi_records() if r.get('kind') == 'input'
        ))
        requests = self.control.requests()
        self.assertTrue(any(r['method'] == 'terminal.kill' for r in requests))
        self.assertTrue(any(r['method'] == 'terminal.rm' for r in requests))
        self.assertNotIn('Traceback', stderr)

    def test_update_cli_on_herdr_workspace_skips_agentshell_and_refreshes_launcher(self):
        # Arrange
        repo = self.create_git_repo()
        init = self._init_herdr(repo)
        self.assertEqual(init.returncode, 0, init.stderr)
        self.assertFalse((self.workspace / '.factory/resources/pi-forgetful').exists())
        self.assertFalse((self.workspace / '.factory/agents/foreman/forgetful.json').exists())
        for role in ('foreman', 'feature-owner'):
            self.assertTrue(
                (self.workspace / f'.factory/agents/{role}/skills/forgetful-memory/SKILL.md')
                .is_file()
            )
        missing_member = 'hide-tools/index.ts'
        (self.workspace / '.factory/resources' / missing_member).unlink()
        launcher_path = self.workspace / '.factory/runtime/herdr/launch-role'
        launcher_path.unlink(missing_ok=True)
        log_path = self.root / 'uv-install.jsonl'
        self.env['PROFILE_INSTALL_LOG'] = str(log_path)

        # Act
        dry = self._cli('update', '--workspace', str(self.workspace), '--dry-run')
        applied = self._cli('update', '--workspace', str(self.workspace))

        # Assert
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn(f'add      {missing_member}', dry.stdout)
        self.assertNotIn('agentshell/', dry.stdout)
        self.assertNotIn('pi-forgetful/', dry.stdout)
        self.assertEqual(applied.returncode, 0, applied.stderr)
        self.assertFalse((self.workspace / '.factory/resources/agentshell').exists())
        self.assertFalse((self.workspace / '.factory/resources/pi-forgetful').exists())
        self.assertTrue(launcher_path.is_file())
        self.assertFalse(log_path.exists())


if __name__ == '__main__':
    unittest.main()
