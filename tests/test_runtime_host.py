"""The session host: the tmux adapter's promises, and the controller's host choice."""
import io
import json
import os
import select
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from dataclasses import asdict
from pathlib import Path
from unittest.mock import patch

from contracts.runtime import SessionHostContract
from contracts.tools import ToolInstallerContract

from forgetful_factory.agents.adapters.agentshell.launch import CONTROLLER, TMUX_HOST
from forgetful_factory.agents.model import AgentShellLifecycleDeadlines
from forgetful_factory.runtime.adapters.herdr import HerdrHost, HerdrInstall
from forgetful_factory.runtime.adapters.tmux import TmuxHost
from forgetful_factory.runtime.model import RuntimeSettings
from forgetful_factory.shared.errors import FactoryError


class TmuxHostContractTests(SessionHostContract, unittest.TestCase):
    target = {'socket_path': '/tmp/tmux-1000/default', 'pane_id': '%7', 'server_pid': 10,
              'server_started': 20, 'pane_pid': 30}

    def host(self):
        return TmuxHost()


class HerdrHostContractTests(SessionHostContract, unittest.TestCase):
    target = {'session': 'default', 'core_id': 'core-1', 'server_pid': 10,
              'terminal_id': 't1', 'created_ms': 20, 'terminal_pid': 30}

    def host(self):
        return HerdrHost()


class HerdrHostTests(unittest.TestCase):
    def test_spec_uses_defaults_or_configured_runtime_settings(self):
        # Arrange
        default_host = HerdrHost()
        configured = HerdrHost(RuntimeSettings(
            kind='herdr', session='dev', space='work', tab='main', ui_labels=False))

        # Act
        default_spec = default_host.spec()
        configured_spec = configured.spec()

        # Assert
        self.assertEqual(default_spec, {'kind': 'herdr', 'session': None, 'space': None,
                                        'tab': None, 'ui_labels': True})
        self.assertEqual(configured_spec, {'kind': 'herdr', 'session': 'dev', 'space': 'work',
                                           'tab': 'main', 'ui_labels': False})

    def test_how_to_attach_prefixes_non_default_session_only(self):
        # Arrange
        cases = [
            (None, 'hc attach t7'),
            (RuntimeSettings(kind='herdr', session='default'), 'hc attach t7'),
            (RuntimeSettings(kind='herdr', session='my dev'), "HC_SESSION='my dev' hc attach t7"),
        ]
        for settings, expected in cases:
            with self.subTest(settings=settings):
                # Act
                text = HerdrHost(settings).how_to_attach('t7')
                # Assert
                self.assertEqual(text, expected)

    def test_enter_non_tty_prints_non_default_session_and_skips_subprocess(self):
        # Arrange
        host = HerdrHost()
        target = {'terminal_id': 't1', 'session': 'team dev'}

        # Act
        with (redirect_stdout(io.StringIO()) as output,
              patch('sys.stdin', io.StringIO()),
              patch('subprocess.run') as run):
            host.enter(target)

        # Assert
        self.assertEqual(
            output.getvalue(),
            "Enter Foreman: HC_SESSION='team dev' hc attach t1 (detach with Ctrl+\\)\n")
        run.assert_not_called()

    def test_enter_guards_against_self_attach_in_same_terminal_and_session(self):
        # Arrange
        cases = [
            ({'HC_TERMINAL_ID': 't1'}, {'terminal_id': 't1'}),
            ({'HC_TERMINAL_ID': 't1', 'HC_SESSION': 'default'},
             {'terminal_id': 't1', 'session': 'default'}),
            ({'HC_TERMINAL_ID': 't1', 'HC_SESSION': 'dev'},
             {'terminal_id': 't1', 'session': 'dev'}),
        ]
        for env_vars, target in cases:
            with self.subTest(env=env_vars, target=target):
                fake_tty = io.StringIO()
                fake_tty.isatty = lambda: True
                with (patch.dict(os.environ, env_vars, clear=True),
                      patch('sys.stdin', fake_tty),
                      redirect_stdout(io.StringIO()) as output,
                      patch('subprocess.run') as run):
                    # Act
                    HerdrHost().enter(target)
                # Assert
                self.assertIn('already Foreman', output.getvalue())
                run.assert_not_called()

    def test_enter_attaches_when_session_differs_and_propagates_session_env(self):
        # Arrange
        fake_tty = io.StringIO()
        fake_tty.isatty = lambda: True
        target = {'terminal_id': 't1', 'session': 'dev'}

        # Act
        with (patch.dict(os.environ, {'HC_TERMINAL_ID': 't1', 'HC_SESSION': 'other'}, clear=True),
              patch('sys.stdin', fake_tty),
              redirect_stdout(io.StringIO()),
              patch('subprocess.run', return_value=subprocess.CompletedProcess([], 0)) as run):
            HerdrHost().enter(target)

        # Assert
        run.assert_called_once()
        args, kwargs = run.call_args
        self.assertEqual(args[0], ['hc', 'attach', 't1'])
        self.assertFalse(kwargs['check'])
        self.assertEqual(kwargs['env']['HC_SESSION'], 'dev')

    def test_enter_clears_foreign_session_for_default_and_raises_on_nonzero_exit(self):
        # Arrange
        fake_tty = io.StringIO()
        fake_tty.isatty = lambda: True
        target = {'terminal_id': 't2', 'session': 'default'}

        # Act / Assert
        with (patch.dict(os.environ, {'HC_SESSION': 'stale'}, clear=True),
              patch('sys.stdin', fake_tty),
              redirect_stdout(io.StringIO()),
              patch('subprocess.run', return_value=subprocess.CompletedProcess([], 1)) as run):
            with self.assertRaisesRegex(
                FactoryError, 'Could not enter Foreman; it remains alive. Use the printed command.'
            ):
                HerdrHost().enter(target)
        self.assertNotIn('HC_SESSION', run.call_args.kwargs['env'])


class HerdrInstallContractTests(ToolInstallerContract, unittest.TestCase):
    missing_on_bare_host = ('hc',)

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name) / 'factory'
        self.workspace.mkdir()
        self.bin = Path(directory.name) / 'bin'
        self.bin.mkdir()
        environment = patch.dict(os.environ, {'PATH': str(self.bin)})
        environment.start()
        self.addCleanup(environment.stop)

    def installer(self):
        return HerdrInstall(self.workspace)

    def arrange_installed(self):
        path = self.bin / 'hc'
        path.write_text('#!/bin/sh\nexit 0\n')
        path.chmod(0o755)

    def test_hc_requires_manual_reviewed_installation(self):
        # Arrange
        tool = self.installer()

        # Act / Assert
        self.assertIsNone(tool.describe('hc'))
        with self.assertRaisesRegex(FactoryError, 'No reviewed automatic installer'):
            tool.install('hc')


class ControllerHostTests(unittest.TestCase):
    def frame(self, **changes):
        frame = {'cwd': '/', 'model': 'fixture/model', 'effort': 'high',
                 'session_name': 'host-check', 'resources': {}, 'prompt': None,
                 'deadlines': asdict(AgentShellLifecycleDeadlines()), 'host': {'kind': 'tmux'}}
        frame.update(changes)
        return {key: value for key, value in frame.items() if value is not ...}

    def reply(self, frame):
        # Act: keep stdin open until the controller replies, avoiding an EOF race.
        with subprocess.Popen([sys.executable, '-u', str(CONTROLLER)], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                process.stdin.write(json.dumps(frame) + '\n')
                process.stdin.flush()
                self.assertTrue(select.select([process.stdout], [], [], 10)[0])
                reply = json.loads(process.stdout.readline())
                remaining, errors = process.communicate(timeout=10)
            finally:
                if process.poll() is None:
                    process.kill()
        self.assertEqual((process.returncode, remaining), (1, ''), errors)
        self.assertNotIn('Traceback', errors)
        return reply

    def test_an_unknown_host_kind_is_refused_before_a_session_opens(self):
        reply = self.reply(self.frame(host={'kind': 'herdr'}))
        self.assertEqual(reply, {'kind': 'error', 'message':
                                 "Unsupported Foreman host 'herdr'; AgentShell supports "
                                 'interactive sessions on tmux only.'})

    def test_a_launch_without_a_host_is_invalid(self):
        for host in (..., None, {}, {'kind': 7}):
            with self.subTest(host=host):
                reply = self.reply(self.frame(host=host))
                self.assertEqual(reply, {'kind': 'error',
                                         'message': 'Invalid Foreman launch configuration.'})


class ControllerPreflightTests(unittest.TestCase):
    """The preflight proves the controller and its host checks can load, as before the split."""

    def run_python(self, args, *, path=None):
        env = {key: value for key, value in os.environ.items()
               if key not in ('PYTHONDONTWRITEBYTECODE', 'PYTHONPATH')}
        if path is not None:
            env['PYTHONPATH'] = path
        return subprocess.run([sys.executable, *args], env=env, capture_output=True, text=True,
                              timeout=30)

    def test_preflight_fails_when_the_host_checks_cannot_load(self):
        # Arrange: an interpreter without ctypes, which the tmux pane checks need.
        with tempfile.TemporaryDirectory() as temporary:
            Path(temporary, 'ctypes.py').write_text("raise ImportError('No ctypes here.')\n")
            # Act
            result = self.run_python(['-u', str(CONTROLLER), '--check'], path=temporary)
        # Assert
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertNotIn('Factory AgentShell ready', result.stdout)

    def test_launch_fails_at_start_when_the_host_checks_cannot_load(self):
        # Arrange: as preflight, but a plain launch (a watcher's terminal runs no preflight).
        with tempfile.TemporaryDirectory() as temporary:
            Path(temporary, 'ctypes.py').write_text("raise ImportError('No ctypes here.')\n")
            env = {key: value for key, value in os.environ.items() if key != 'PYTHONPATH'}
            # Act
            result = subprocess.run([sys.executable, '-u', str(CONTROLLER)],
                                    env=dict(env, PYTHONPATH=temporary), capture_output=True,
                                    text=True, timeout=30,
                                    input=json.dumps(ControllerHostTests.frame(self)) + '\n')
        # Assert: the old controller stopped on import, before any protocol reply.
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, '')
        self.assertIn('Traceback', result.stderr)

    def test_loading_the_host_checks_writes_no_bytecode_beside_them(self):
        # Arrange: a copy of the controller and its host file, as installed together.
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            for name in (CONTROLLER.name, TMUX_HOST.name):
                shutil.copy(CONTROLLER.with_name(name), folder / name)
            # Act
            result = self.run_python(['-c', 'import runpy, sys; runpy.run_path(sys.argv[1], '
                                      "run_name='controller')['load_host']('tmux')",
                                      str(folder / CONTROLLER.name)])
            # Assert: the old controller ran as one script and left no cache files.
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(sorted(path.name for path in folder.iterdir()),
                             sorted((CONTROLLER.name, TMUX_HOST.name)))

    def test_modules_the_host_checks_import_still_cache_as_before(self):
        # Arrange: a pure-Python ctypes stand-in, which the old controller imported and cached.
        with tempfile.TemporaryDirectory() as temporary:
            stand_in = Path(temporary, 'ctypes')
            stand_in.mkdir()
            (stand_in / '__init__.py').write_text('')
            # Act
            result = self.run_python(['-c', 'import runpy, sys; runpy.run_path(sys.argv[1], '
                                      "run_name='controller')['load_host']('tmux')",
                                      str(CONTROLLER)], path=temporary)
            # Assert
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((stand_in / '__pycache__').is_dir())
