"""Tests for runtime settings, TOML persistence, bootstrap wiring, and init --runtime."""
import sys
import tempfile
import tomllib
import unittest
from dataclasses import FrozenInstanceError
from pathlib import Path
from unittest.mock import patch

from test_configuration import VALID
from test_init import INIT_SETTINGS, InitFixture

from forgetful_factory.agents.adapters.agentshell.runtime_install import AgentShellRuntimeInstall
from forgetful_factory.agents.adapters.herdr.owner import HerdrForemanOwner
from forgetful_factory.agents.adapters.herdr.terminal import HerdrForemanTerminal
from forgetful_factory.agents.adapters.pi.runtime_install import PiInstall
from forgetful_factory.cli.bootstrap import (
    DEFAULT_RUNTIME,
    RUNTIMES,
    build_channel,
    build_host,
    build_owner,
    build_start_foreman,
    build_tools,
    build_watch_status,
    build_watcher,
    loaded_runtime,
    select_runtime,
)
from forgetful_factory.configuration import load_configuration
from forgetful_factory.factory.adapters.toml_configuration import TomlConfigurationStore
from forgetful_factory.factory.model.configuration import FactoryConfiguration, validate
from forgetful_factory.planning.adapters.forgetful.install import ForgetfulInstall
from forgetful_factory.planning.model import ForgetfulConnection
from forgetful_factory.runtime.adapters.herdr import HerdrHost, HerdrInstall
from forgetful_factory.runtime.adapters.tmux import TmuxHost, TmuxInstall
from forgetful_factory.runtime.model import RuntimeSettings, runtime_from_mapping
from forgetful_factory.shared.errors import FactoryError


class RuntimeSettingsTests(unittest.TestCase):
    def test_settings_are_frozen_with_expected_defaults(self):
        # Arrange
        settings = RuntimeSettings(kind='herdr')

        # Act / Assert
        self.assertEqual((settings.kind, settings.session, settings.space, settings.tab,
                          settings.ui_labels), ('herdr', None, None, None, True))
        with self.assertRaises(FrozenInstanceError):
            settings.kind = 'tmux'

    def test_validate_accepts_valid_settings_and_rejects_invalid_fields(self):
        # Arrange
        valid = RuntimeSettings(kind='herdr', session='dev', space='work', tab='main',
                                ui_labels=False)
        invalid_cases = [
            RuntimeSettings(kind=''),
            RuntimeSettings(kind='   '),
            RuntimeSettings(kind='a\x00b'),
            RuntimeSettings(kind=123),  # type: ignore[arg-type]
            RuntimeSettings(kind='herdr', session='  '),
            RuntimeSettings(kind='herdr', space=''),
            RuntimeSettings(kind='herdr', tab='a\x00b'),
            RuntimeSettings(kind='herdr', session=9),  # type: ignore[arg-type]
            RuntimeSettings(kind='herdr', ui_labels='false'),  # type: ignore[arg-type]
            RuntimeSettings(kind='herdr', ui_labels=1),  # type: ignore[arg-type]
            RuntimeSettings(kind='herdr', ui_labels=None),  # type: ignore[arg-type]
        ]

        # Act / Assert
        valid.validate()
        for case in invalid_cases:
            with self.subTest(case=case), self.assertRaises(FactoryError):
                case.validate()

    def test_runtime_from_mapping_accepts_none_string_and_table_and_rejects_bad_values(self):
        # Arrange / Act / Assert
        self.assertIsNone(runtime_from_mapping(None))
        self.assertEqual(runtime_from_mapping('herdr'), RuntimeSettings(kind='herdr'))
        self.assertEqual(
            runtime_from_mapping({'kind': 'herdr', 'session': 'dev', 'space': 'sp',
                                  'tab': 'tb', 'ui_labels': False}),
            RuntimeSettings(kind='herdr', session='dev', space='sp', tab='tb', ui_labels=False),
        )
        for bad in (' ', 42, True, ['herdr'], {'session': 'dev'},
                    {'kind': 'herdr', 'unknown': 1}, {'kind': 'herdr', 'ui_labels': 0}):
            with self.subTest(bad=bad), self.assertRaises(FactoryError):
                runtime_from_mapping(bad)


class RuntimeConfigurationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        (self.workspace / '.factory').mkdir()

    def load(self, top='', section=''):
        (self.workspace / '.factory/factory.toml').write_text(top + VALID + '\n' + section)
        return load_configuration(self.workspace)

    def test_omitted_runtime_loads_none_and_saves_without_runtime_section(self):
        # Arrange
        config = self.load()
        path = self.workspace / '.factory/factory.toml'
        path.unlink()

        # Act
        TomlConfigurationStore(self.workspace).save(config)

        # Assert
        self.assertIsNone(config.runtime)
        self.assertNotIn('[runtime]', path.read_text())
        self.assertEqual(load_configuration(self.workspace), config)

    def test_string_shorthand_and_runtime_table_load_and_roundtrip(self):
        # Arrange
        shorthand = self.load(top='runtime = "herdr"\n')
        table = self.load(section='[runtime]\nkind = "herdr"\nsession = "s"\n'
                                  'space = "sp"\ntab = "tb"\nui_labels = false\n')

        # Act / Assert
        self.assertEqual(shorthand.runtime, RuntimeSettings(kind='herdr'))
        self.assertEqual(table.runtime, RuntimeSettings(
            kind='herdr', session='s', space='sp', tab='tb', ui_labels=False))
        (self.workspace / '.factory/factory.toml').unlink()
        TomlConfigurationStore(self.workspace).save(table)
        saved_text = (self.workspace / '.factory/factory.toml').read_text()
        self.assertEqual(tomllib.loads(saved_text)['runtime'], {
            'kind': 'herdr', 'session': 's', 'space': 'sp', 'tab': 'tb', 'ui_labels': False,
        })
        self.assertEqual(load_configuration(self.workspace), table)

    def test_minimal_runtime_table_omits_default_optional_fields_on_save(self):
        # Arrange
        config = self.load(top='runtime = "herdr"\n')
        (self.workspace / '.factory/factory.toml').unlink()

        # Act
        TomlConfigurationStore(self.workspace).save(config)

        # Assert
        saved_text = (self.workspace / '.factory/factory.toml').read_text()
        self.assertEqual(tomllib.loads(saved_text)['runtime'], {'kind': 'herdr'})

    def test_invalid_runtime_settings_are_rejected(self):
        # Arrange
        bad_configs = [
            ('runtime = 7\n', ''),
            ('runtime = " "\n', ''),
            ('', '[runtime]\nkind = ""\n'),
            ('', '[runtime]\nsession = "only-session"\n'),
            ('', '[runtime]\nkind = "herdr"\nui_labels = "false"\n'),
            ('', '[runtime]\nkind = "herdr"\nextra = 1\n'),
        ]

        # Act / Assert
        for top, section in bad_configs:
            with self.subTest(top=top, section=section), self.assertRaises(FactoryError):
                self.load(top=top, section=section)
        with self.assertRaises(FactoryError):
            validate(FactoryConfiguration(
                ('factory',), 'agents/foreman/agent.json', (),
                runtime=RuntimeSettings(kind=' '),
            ))


class RuntimeBootstrapTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        self.connection = ForgetfulConnection(database=str(self.workspace / 'forgetful.db'))

    def test_runtime_registry_and_select_runtime_resolve_supported_kinds_or_fail(self):
        # Arrange / Act / Assert
        self.assertEqual(DEFAULT_RUNTIME, 'tmux')
        self.assertEqual(RUNTIMES, {'tmux': (TmuxHost, TmuxInstall),
                                    'herdr': (HerdrHost, HerdrInstall)})
        self.assertEqual(select_runtime(None), (TmuxHost, TmuxInstall))
        self.assertEqual(select_runtime(RuntimeSettings(kind='tmux')), (TmuxHost, TmuxInstall))
        self.assertEqual(select_runtime(RuntimeSettings(kind='herdr')), (HerdrHost, HerdrInstall))
        with self.assertRaisesRegex(FactoryError, "Unsupported runtime 'other'"):
            select_runtime(RuntimeSettings(kind='other'))

    def test_builders_support_default_none_and_herdr_settings(self):
        # Arrange
        settings = RuntimeSettings(kind='herdr', session='s1', space='sp1', tab='tb1',
                                   ui_labels=False)

        # Act
        default_host = build_host()
        herdr_host = build_host(settings)
        herdr_channel = build_channel(settings)
        default_tools = build_tools(self.workspace, self.connection)
        herdr_tools = build_tools(self.workspace, self.connection, runtime=settings)

        # Assert
        self.assertIsInstance(default_host, TmuxHost)
        self.assertIsInstance(herdr_host, HerdrHost)
        self.assertEqual(herdr_host.spec(), {'kind': 'herdr', 'session': 's1',
                                             'space': 'sp1', 'tab': 'tb1', 'ui_labels': False})
        self.assertIsInstance(herdr_channel.host, HerdrHost)
        self.assertEqual(herdr_channel.host.spec(), herdr_host.spec())
        herdr_owner = build_owner(self.workspace, sys.executable, runtime=settings)
        self.assertIsInstance(herdr_owner, HerdrForemanOwner)
        self.assertEqual(herdr_owner.host.spec(), herdr_host.spec())
        self.assertEqual([type(tool) for tool in default_tools],
                         [PiInstall, TmuxInstall, ForgetfulInstall, AgentShellRuntimeInstall])
        self.assertEqual([type(tool) for tool in herdr_tools],
                         [PiInstall, HerdrInstall, ForgetfulInstall])

    def test_loaded_runtime_recovers_herdr_and_wires_herdr_owner_and_terminal(self):
        # Arrange
        (self.workspace / '.factory').mkdir()
        (self.workspace / '.factory/factory.toml').write_text(
            VALID + '\n[forgetful]\ninstance = "local"\ndatabase = "/tmp/f.db"\n'
            '[runtime]\nkind = "herdr"\nsession = "s2"\n')
        config = load_configuration(self.workspace)

        # Act
        self.assertEqual(loaded_runtime(self.workspace),
                         RuntimeSettings(kind='herdr', session='s2'))
        watch_status = build_watch_status(self.workspace, sys.executable)
        start_foreman = build_start_foreman(self.workspace, sys.executable)
        with (patch('forgetful_factory.cli.bootstrap.select_ticketing'),
              patch('forgetful_factory.cli.bootstrap.prepare_foreman_launch',
                    return_value=(type('P', (), {'managed_memory_notice': lambda self: None})(),
                                  {}, {'cwd': str(self.workspace), 'model': 'm', 'effort': 'high',
                                       'resources': {}}))):
            watcher = build_watcher(sys.executable, config, self.workspace)

        # Assert
        self.assertIsInstance(watch_status.owner, HerdrForemanOwner)
        self.assertEqual(watch_status.team.runtime_kind, 'herdr')
        self.assertIsInstance(start_foreman.owner, HerdrForemanOwner)
        self.assertIsInstance(start_foreman.channel.host, HerdrHost)
        self.assertIsInstance(watcher.relay.terminal, HerdrForemanTerminal)
        self.assertEqual(watcher.relay.terminal.host.spec(), {
            'kind': 'herdr', 'session': 's2', 'space': None, 'tab': None, 'ui_labels': True,
        })

        # Even if an unrelated field in factory.toml is invalid, loaded_runtime still detects herdr,
        # while a typo inside `[runtime]` fails loudly instead of falling back to tmux!
        (self.workspace / '.factory/factory.toml').write_text(
            'unknown_top = 1\n[runtime]\nkind = "herdr"\nsession = "s3"\n')
        self.assertEqual(loaded_runtime(self.workspace),
                         RuntimeSettings(kind='herdr', session='s3'))
        (self.workspace / '.factory/factory.toml').write_text(
            '[runtime]\nkind = "herdr"\nsesion = "typo"\n')
        with self.assertRaises(FactoryError):
            loaded_runtime(self.workspace)
        with self.assertRaises(FactoryError):
            build_start_foreman(self.workspace, sys.executable)
        # watch --status still degrades gracefully to report incomplete setup.
        self.assertEqual(build_watch_status(self.workspace, sys.executable).report()['setup'],
                         'incomplete')


class InitRuntimeFlagTests(InitFixture):
    def add_hc(self):
        path = self.bin / 'hc'
        path.write_text('#!/bin/sh\nexit 0\n')
        path.chmod(0o755)

    def test_init_runtime_herdr_persists_runtime_without_tmux_or_agentshell_runtime(self):
        # Arrange
        repo = self.repo()
        self.add_hc()
        (self.bin / 'tmux').unlink()

        # Act
        result = self.run_cli(repo, '--repo', '.', *INIT_SETTINGS, '--runtime', 'herdr',
                              role_defaults=False)

        # Assert
        self.assertEqual(result.returncode, 0, result.stderr)
        config = load_configuration(repo)
        self.assertEqual(config.runtime, RuntimeSettings(kind='herdr'))
        saved = tomllib.loads((repo / '.factory/factory.toml').read_text())
        self.assertEqual(saved['runtime'], {'kind': 'herdr'})
        self.assertFalse((repo / '.factory/resources/agentshell/python/.venv').exists())

    def test_init_runtime_herdr_requires_hc_when_missing_from_path(self):
        # Arrange
        repo = self.repo()
        for name in ('git', 'python3'):
            target = self.bin / name
            if not target.exists():
                import shutil
                target.symlink_to(shutil.which(name))
        self.env['PATH'] = str(self.bin)

        # Act
        result = self.run_cli(repo, '--repo', '.', *INIT_SETTINGS, '--runtime', 'herdr',
                              role_defaults=False, input='n\n')

        # Assert
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Missing executables: hc', result.stdout)
        self.assertIn('declined', result.stderr)
        self.assertFalse((repo / '.factory/factory.toml').exists())

    def test_init_runtime_tmux_omits_runtime_section_and_keeps_default_none(self):
        # Arrange
        repo = self.repo()

        # Act
        result = self.run_cli(repo, '--repo', '.', *INIT_SETTINGS, '--runtime', 'tmux')

        # Assert
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNone(load_configuration(repo).runtime)
        self.assertNotIn('[runtime]', (repo / '.factory/factory.toml').read_text())

    def test_finalize_preserves_herdr_runtime_and_refuses_conflicting_runtime_flag(self):
        # Arrange
        repo = self.repo()
        self.add_hc()
        (self.bin / 'tmux').unlink()
        self.env['PROFILE_FAIL'] = 'forgetful'
        incomplete = self.run_cli(repo, '--repo', '.', *INIT_SETTINGS, '--runtime', 'herdr',
                                  role_defaults=False)
        self.assertNotEqual(incomplete.returncode, 0)
        del self.env['PROFILE_FAIL']
        before = (repo / '.factory/factory.toml').read_bytes()

        # Act
        conflict = self.run_cli(repo, '--finalize', '--runtime', 'tmux', role_defaults=False)
        finalized = self.run_cli(repo, '--finalize', role_defaults=False)

        # Assert
        self.assertNotEqual(conflict.returncode, 0)
        self.assertIn('--runtime', conflict.stderr)
        self.assertEqual((repo / '.factory/factory.toml').read_bytes(), before)
        self.assertEqual(finalized.returncode, 0, finalized.stderr)
        self.assertEqual(load_configuration(repo).runtime, RuntimeSettings(kind='herdr'))

