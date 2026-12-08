"""Tests for Stage 4: provider-neutral AgentTeam, zero-Pi herdr, and multi-harness Foreman."""
import contextlib
import json
import os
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
from profile_support import COMMAND, install_grill_skill
from test_herdr_launcher import FAKE_CLI
from test_init import GH as INIT_GH

from forgetful_factory.agents.adapters.agentshell.foreman_runtime import factory_launcher
from forgetful_factory.agents.adapters.herdr.cli_install import HarnessCliInstall
from forgetful_factory.agents.adapters.herdr.client import HerdrClient
from forgetful_factory.agents.adapters.herdr.terminal import HerdrForemanTerminal
from forgetful_factory.agents.adapters.pi.agent_definitions import (
    configured_workspace_harnesses,
    foreman_launch,
    read_definition,
)
from forgetful_factory.agents.adapters.pi.agent_team import PiAgentTeam
from forgetful_factory.agents.adapters.pi.coordinator_profiles import CoordinatorProfiles
from forgetful_factory.agents.adapters.pi.runtime_install import PiInstall
from forgetful_factory.agents.model import InitialAgentChoices, validate_initial_agents
from forgetful_factory.channels.adapters.terminal import TerminalChannel
from forgetful_factory.channels.model import ChatMessage, Delivery, DiscordSettings
from forgetful_factory.cli.bootstrap import build_tools, build_watcher, prepare_foreman_launch
from forgetful_factory.cli.deadlines import DeadlinePolicy
from forgetful_factory.configuration import load_configuration
from forgetful_factory.factory.adapters.toml_configuration import TomlConfigurationStore
from forgetful_factory.factory.model.configuration import FactoryConfiguration
from forgetful_factory.planning.adapters.forgetful.connection import role_environment
from forgetful_factory.planning.adapters.forgetful.install import ForgetfulInstall
from forgetful_factory.planning.model import ForgetfulConnection
from forgetful_factory.runtime.adapters.herdr import HerdrHost, HerdrInstall
from forgetful_factory.runtime.adapters.tmux import TmuxInstall
from forgetful_factory.runtime.model import RuntimeSettings
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resources import resource_root
from forgetful_factory.shared.watch_stop import watch_stop_scope

ROOT = Path(__file__).resolve().parents[1]
FAKE_HC_SCRIPT = Path(fake_hc.__file__).resolve()
REAL_HC = shutil.which('hc')
LAUNCHER_MODULE = 'forgetful_factory.agents.adapters.herdr.launcher'


def _write_exe(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding='utf-8')
    path.chmod(0o755)
    return path


class ZeroPiCompositionAndPortTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        _write_exe(self.bin / 'hc', '#!/bin/sh\nexit 0\n')
        _write_exe(self.bin / 'forgetful', '#!/bin/sh\nexit 0\n')
        _write_exe(self.bin / 'claude', FAKE_CLI)
        _write_exe(self.bin / 'codex', FAKE_CLI)
        _write_exe(self.bin / 'opencode', FAKE_CLI)
        self.connection = ForgetfulConnection(database=str(self.workspace / '.factory/f.db'))
        self.herdr = RuntimeSettings(kind='herdr')

    def _isolated_path(self) -> str:
        isolated = self.root / 'no-pi-bin'
        isolated.mkdir(exist_ok=True)
        for name in ('hc', 'forgetful', 'claude', 'codex', 'opencode'):
            target = isolated / name
            if not target.exists():
                target.symlink_to(self.bin / name)
        for sys_tool in ('git', 'python3', 'sh'):
            resolved = shutil.which(sys_tool)
            if resolved:
                target = isolated / sys_tool
                if not target.exists():
                    target.symlink_to(resolved)
        return str(isolated)

    def test_agent_team_port_uses_provider_neutral_methods(self):
        # Arrange
        import re

        from forgetful_factory.agents import ports

        port_source = Path(ports.__file__).read_text(encoding='utf-8')
        # Act / Assert
        self.assertEqual(re.findall(r'\bpi\b', port_source, re.IGNORECASE), [])
        for method in ('choose_shared_profile', 'save_profile_choice', 'shared_profile',
                       'uses_shared_profile', 'list_models'):
            self.assertTrue(hasattr(ports.AgentTeam, method), method)
            self.assertTrue(hasattr(PiAgentTeam, method), method)

    def test_configured_workspace_harnesses_and_build_tools_omit_pi_for_zero_pi_herdr(self):
        # Arrange: empty workspace keeps PiInstall default; explicit non-Pi drops it.
        empty_tools = build_tools(self.workspace, self.connection, runtime=self.herdr)
        explicit_tools = build_tools(
            self.workspace, self.connection, runtime=self.herdr, harnesses=('claude_code',),
        )
        mixed_tools = build_tools(
            self.workspace, self.connection, runtime=self.herdr,
            harnesses=('claude_code', 'pi'),
        )
        tmux_tools = build_tools(
            self.workspace, self.connection, runtime=None, harnesses=('claude_code',),
        )

        # Write non-Pi role files plus a folder-only specialist without agent.json
        agents = self.workspace / '.factory/agents'
        (agents / 'foreman').mkdir(parents=True)
        (agents / 'foreman/agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'effort': 'high',
        }), encoding='utf-8')
        (agents / 'feature-owner').mkdir()
        (agents / 'feature-owner/agent.json').write_text(json.dumps({
            'agent': {'name': 'feature-owner', 'description': 'Own', 'agent_type': 'codex',
                      'model': 'gpt-5.4', 'effort': 'high'},
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        (agents / 'security-auditor').mkdir()
        (agents / 'security-auditor/AGENTS.md').write_text('# Auditor\n', encoding='utf-8')

        # Act
        discovered = configured_workspace_harnesses(self.workspace)
        disk_tools = build_tools(self.workspace, self.connection, runtime=self.herdr)

        # Assert
        self.assertEqual(
            [type(t) for t in empty_tools], [PiInstall, HerdrInstall, ForgetfulInstall],
        )
        self.assertEqual(
            [type(t) for t in explicit_tools],
            [HerdrInstall, ForgetfulInstall, HarnessCliInstall],
        )
        self.assertEqual(
            [type(t) for t in mixed_tools],
            [PiInstall, HerdrInstall, ForgetfulInstall, HarnessCliInstall],
        )
        self.assertIs(type(tmux_tools[0]), PiInstall)
        self.assertIs(type(tmux_tools[1]), TmuxInstall)
        self.assertEqual(set(discovered), {'claude_code', 'codex'})
        self.assertEqual(
            [type(t) for t in disk_tools],
            [HerdrInstall, ForgetfulInstall, HarnessCliInstall],
        )

        # Also discovers a relocated or symlinked agent.json
        custom_def = self.workspace / '.factory/custom/foreman.json'
        custom_def.parent.mkdir(parents=True)
        custom_def.write_text(json.dumps({
            'agent_type': 'pi', 'model': 'provider/model', 'effort': 'high',
        }), encoding='utf-8')
        symlink_role = agents / 'linked-pi'
        symlink_role.mkdir()
        (symlink_role / 'agent.json').symlink_to(custom_def)
        self.assertIn('pi', configured_workspace_harnesses(self.workspace))
        (symlink_role / 'agent.json').unlink()
        (self.workspace / '.factory/factory.toml').write_text(
            'foreman_agent_file = "custom/foreman.json"\n', encoding='utf-8',
        )
        with_custom = configured_workspace_harnesses(self.workspace)
        self.assertIn('pi', with_custom)
        self.assertIs(type(build_tools(self.workspace, self.connection, runtime=self.herdr)[0]),
                      PiInstall)

    def test_zero_pi_team_lists_models_and_checks_setup_without_pi_profile_or_binary(self):
        # Arrange: zero-Pi herdr workspace with pi/node/npm completely absent from PATH
        env = {'PATH': self._isolated_path(), 'HOME': str(self.root / 'empty-home')}
        agents = self.workspace / '.factory/agents'
        (agents / 'foreman').mkdir(parents=True)
        (agents / 'foreman/agent.json').write_text(json.dumps({
            'agent_type': 'claude_code', 'model': 'claude-sonnet-4-5', 'effort': 'high',
        }), encoding='utf-8')
        (agents / 'feature-owner').mkdir()
        (agents / 'feature-owner/agent.json').write_text(json.dumps({
            'agent_type': 'opencode', 'model': 'anthropic/claude-sonnet-4-5',
        }), encoding='utf-8')

        team = PiAgentTeam(
            self.workspace,
            role_environment=lambda conn, home: role_environment(self.workspace, conn, home),
            missing_tools=lambda conn: [],
            runtime_kind='herdr',
        )
        team.prepare_setup_guidance()
        team.prepare()

        # Act / Assert
        with patch.dict(os.environ, env, clear=True):
            self.assertFalse(team.uses_shared_profile())
            self.assertFalse(team.uses_pi_profile())
            self.assertTrue(team.uses_shared_profile(harnesses=('pi',)))
            models = team.list_models(self.connection, harness='claude_code', cwd=self.workspace)
            self.assertEqual(models, ['claude-opus-4-6', 'claude-sonnet-4-5'])
            with self.assertRaises(FactoryError):
                team.list_models(self.connection, harness='pi', cwd=self.workspace)
            self.assertFalse((self.workspace / '.factory/pi-profile.json').exists())
            config = FactoryConfiguration(
                ('factory',),
                str(agents / 'foreman/agent.json'),
                (),
                self.connection,
                runtime=self.herdr,
            )
            # validate_setup succeeds without pi-profile.json on zero-Pi herdr
            team.validate_setup(self.connection)
            self.assertIsNone(team.optional_shared_profile())
            # When a role uses pi, missing pi-profile.json is rejected
            (agents / 'feature-owner/agent.json').write_text(json.dumps({
                'agent_type': 'pi', 'model': 'provider/model', 'effort': 'high',
            }), encoding='utf-8')
            self.assertTrue(team.uses_shared_profile())
            with self.assertRaises(FactoryError):
                team.validate_setup(self.connection)
            with self.assertRaises(FactoryError):
                prepare_foreman_launch(config, self.workspace, complete=False)

    def test_retired_pi_profile_pointing_to_deleted_dir_does_not_block_zero_pi_herdr(self):
        # Arrange: zero-Pi herdr factory with a leftover pi-profile.json to a deleted Pi home
        env = {'PATH': self._isolated_path(), 'HOME': str(self.root / 'empty-home')}
        grill_skill = self.root / 'grill-me/SKILL.md'
        grill_skill.parent.mkdir(parents=True, exist_ok=True)
        grill_skill.write_text(
            '---\nname: grill-me\ndescription: Ask clarifying questions.\n---\n',
            encoding='utf-8',
        )
        team = PiAgentTeam(
            self.workspace,
            role_environment=lambda conn, home: role_environment(self.workspace, conn, home),
            missing_tools=lambda conn: [],
            runtime_kind='herdr',
        )
        choices = InitialAgentChoices(
            'claude-sonnet-4-5', 'high',
            foreman_agent_harness='claude_code',
            feature_owner_agent_harness='opencode',
            feature_owner_agent_model='anthropic/claude-sonnet-4-5',
            feature_owner_agent_effort=None,
            grill_me_skill=str(grill_skill),
        )
        with patch.dict(os.environ, env, clear=True):
            team.prepare_setup_guidance()
            team.prepare()
            team.prepare_roles(
                choices, execution_enabled=False, repositories=(), connection=self.connection,
            )
            deleted_pi_home = self.root / 'deleted-pi-agent'
            (self.workspace / '.factory/pi-profile.json').write_text(json.dumps({
                'agent_directory': str(deleted_pi_home),
                'shared_profile_consent': True,
            }), encoding='utf-8')
            foreman_file = self.workspace / '.factory/agents/foreman/agent.json'
            config = FactoryConfiguration(
                ('factory',), str(foreman_file), (), self.connection, runtime=self.herdr,
            )

            # Act / Assert
            self.assertFalse(team.uses_shared_profile())
            self.assertFalse(team.uses_pi_profile())
            self.assertIsNone(team.optional_shared_profile())
            models = team.list_models(self.connection, harness='claude_code', cwd=self.workspace)
            self.assertEqual(models, ['claude-opus-4-6', 'claude-sonnet-4-5'])
            launch = team.selected_launch(str(foreman_file), self.connection)
            self.assertEqual(launch['agent_type'], 'claude_code')
            team.validate_setup(self.connection)
            _, _, prepared_launch = prepare_foreman_launch(config, self.workspace, complete=False)
            self.assertEqual(prepared_launch['agent_type'], 'claude_code')

    def test_flat_foreman_agent_json_supported_on_herdr_and_rejected_on_tmux(self):
        # Arrange
        env = {'PATH': self._isolated_path(), 'HOME': str(self.root / 'empty-home')}
        grill_skill = self.root / 'grill-me/SKILL.md'
        grill_skill.parent.mkdir(parents=True, exist_ok=True)
        grill_skill.write_text(
            '---\nname: grill-me\ndescription: Ask clarifying questions.\n---\n',
            encoding='utf-8',
        )
        team = PiAgentTeam(
            self.workspace,
            role_environment=lambda conn, home: role_environment(self.workspace, conn, home),
            missing_tools=lambda conn: [],
            runtime_kind='herdr',
        )
        choices = InitialAgentChoices(
            'gpt-5.4', 'high',
            foreman_agent_harness='codex',
            feature_owner_agent_harness='codex',
            feature_owner_agent_model='gpt-5.4',
            feature_owner_agent_effort='high',
            grill_me_skill=str(grill_skill),
        )
        with patch.dict(os.environ, env, clear=True):
            team.prepare_setup_guidance()
            team.prepare()
            team.prepare_roles(
                choices, execution_enabled=False, repositories=(), connection=self.connection,
            )
            foreman_file = self.workspace / '.factory/agents/foreman/agent.json'
            foreman_file.write_text(json.dumps({
                'agent_type': 'codex',
                'model': 'gpt-5.4',
                'effort': 'high',
                'cwd': '.',
                'resources': {'skills': ['./skills']},
            }), encoding='utf-8')

            # Act / Assert: flat agent.json works on herdr (both foreman_launch & selected_launch)
            herdr_launch = foreman_launch(foreman_file, runtime_kind='herdr')
            self.assertEqual(herdr_launch['agent_type'], 'codex')
            self.assertEqual(herdr_launch['model'], 'gpt-5.4')
            selected = team.selected_launch(str(foreman_file), self.connection)
            self.assertEqual(selected['agent_type'], 'codex')

            # Flat Pi agent.json works on herdr, still rejected on tmux
            pi_flat = self.workspace / '.factory/agents/foreman/flat-pi.json'
            pi_flat.write_text(json.dumps({
                'agent_type': 'pi',
                'model': 'provider/model',
                'effort': 'high',
                'cwd': '.',
                'resources': {'skills': ['./skills']},
            }), encoding='utf-8')
            self.assertEqual(foreman_launch(pi_flat, runtime_kind='herdr')['agent_type'], 'pi')
            with self.assertRaisesRegex(FactoryError, 'Expected exactly agent and roster'):
                foreman_launch(pi_flat, runtime_kind='tmux')

            # Unknown fields in flat agent.json remain rejected on herdr
            bad_flat = self.workspace / '.factory/agents/foreman/bad-flat.json'
            bad_flat.write_text(json.dumps({
                'agent_type': 'codex',
                'model': 'gpt-5.4',
                'effort': 'high',
                'unknown_field': True,
            }), encoding='utf-8')
            with self.assertRaisesRegex(FactoryError, 'Invalid agent fields'):
                foreman_launch(bad_flat, runtime_kind='herdr')

    def test_factory_launcher_uses_python_safe_path_flag(self):
        # Act
        launcher = factory_launcher(self.workspace, sys.executable)

        # Assert
        self.assertIn('-P -m forgetful_factory "$@"', launcher.read_text(encoding='utf-8'))


class MultiHarnessForemanPackagingTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        _write_exe(self.bin / 'hc', '#!/bin/sh\nexit 0\n')
        _write_exe(self.bin / 'forgetful', '#!/bin/sh\nexit 0\n')
        for name in ('claude', 'codex', 'opencode', 'agy'):
            _write_exe(self.bin / name, FAKE_CLI)
        self.grill_skill = self.root / 'grill-me/SKILL.md'
        self.grill_skill.parent.mkdir(parents=True)
        self.grill_skill.write_text(
            '---\nname: grill-me\ndescription: Ask clarifying questions.\n---\n',
            encoding='utf-8',
        )
        self.connection = ForgetfulConnection(database=str(self.workspace / '.factory/f.db'))

    def _no_pi_env(self, extra: dict[str, str] | None = None) -> dict[str, str]:
        isolated = self.root / 'no-pi-bin'
        isolated.mkdir(exist_ok=True)
        for name in ('hc', 'forgetful', 'claude', 'codex', 'opencode', 'agy'):
            target = isolated / name
            if not target.exists():
                target.symlink_to(self.bin / name)
        for sys_tool in ('git', 'python3', 'sh', 'node'):
            resolved = shutil.which(sys_tool)
            if resolved:
                target = isolated / sys_tool
                if not target.exists():
                    target.symlink_to(resolved)
        env = {'PATH': str(isolated), 'HOME': str(self.root / 'empty-home')}
        if extra:
            env.update(extra)
        return env

    def test_foreman_choices_validation_and_foreman_launch_across_harnesses(self):
        # Arrange
        claude_foreman = InitialAgentChoices(
            'claude-sonnet-4-5', 'high',
            foreman_agent_harness='claude_code',
            feature_owner_agent_harness='claude_code',
            feature_owner_agent_model='claude-sonnet-4-5',
            feature_owner_agent_effort='high',
        )
        opencode_foreman = InitialAgentChoices(
            'anthropic/claude-sonnet-4-5', None,
            foreman_agent_harness='opencode',
            feature_owner_agent_harness='opencode',
            feature_owner_agent_model='anthropic/claude-sonnet-4-5',
            feature_owner_agent_effort=None,
        )
        opencode_with_effort = InitialAgentChoices(
            'anthropic/claude-sonnet-4-5', 'high',
            foreman_agent_harness='opencode',
            feature_owner_agent_harness='opencode',
            feature_owner_agent_model='anthropic/claude-sonnet-4-5',
        )
        agy_foreman = InitialAgentChoices(
            'gemini-3-pro', 'high',
            foreman_agent_harness='antigravity',
            feature_owner_agent_harness='antigravity',
            feature_owner_agent_model='gemini-3-pro',
            feature_owner_agent_effort='high',
        )
        unsupported_foreman = InitialAgentChoices(
            'cursor-model', 'high',
            foreman_agent_harness='cursor',
            feature_owner_agent_harness='codex',
            feature_owner_agent_model='gpt-5.4',
            feature_owner_agent_effort='high',
        )
        differing_owner_no_model = InitialAgentChoices(
            'claude-sonnet-4-5', 'high',
            foreman_agent_harness='claude_code',
            feature_owner_agent_harness='codex',
            feature_owner_agent_effort='high',
        )

        # Act / Assert: model validation
        with self.assertRaisesRegex(FactoryError, 'must be pi'):
            validate_initial_agents(claude_foreman)
        validate_initial_agents(claude_foreman, allow_non_pi_owners=True)
        validate_initial_agents(opencode_foreman, allow_non_pi_owners=True)
        validate_initial_agents(agy_foreman, allow_non_pi_owners=True)
        with self.assertRaisesRegex(FactoryError, 'Foreman effort is unsupported for opencode'):
            validate_initial_agents(opencode_with_effort, allow_non_pi_owners=True)
        with self.assertRaisesRegex(FactoryError, 'claude_code'):
            validate_initial_agents(unsupported_foreman, allow_non_pi_owners=True)
        with self.assertRaisesRegex(FactoryError, 'differs from Foreman'):
            validate_initial_agents(differing_owner_no_model, allow_non_pi_owners=True)

        # Act / Assert: foreman_launch and HerdrForemanTerminal kwargs
        agent_dir = self.workspace / '.factory/agents/foreman'
        agent_dir.mkdir(parents=True)
        agent_file = agent_dir / 'agent.json'
        agent_file.write_text(json.dumps({
            'agent': {
                'name': 'foreman', 'description': 'Lead', 'agent_type': 'claude_code',
                'model': 'claude-sonnet-4-5', 'effort': 'high', 'cwd': '.',
                'resources': {'skills': []},
            },
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        with self.assertRaisesRegex(FactoryError, 'native Pi'):
            foreman_launch(agent_file, runtime_kind='tmux')
        herdr_launch = foreman_launch(agent_file, runtime_kind='herdr')
        self.assertEqual(herdr_launch['agent_type'], 'claude_code')
        host = HerdrHost(RuntimeSettings(kind='herdr'))
        terminal = HerdrForemanTerminal(
            self.workspace, sys.executable, **herdr_launch, host=host,
            channel=TerminalChannel(host),
        )
        self.assertEqual(terminal.workspace, self.workspace)

        agent_file.write_text(json.dumps({
            'agent': {
                'name': 'foreman', 'description': 'Lead', 'agent_type': 'antigravity',
                'model': 'gemini-3-pro', 'effort': 'high', 'cwd': '.',
                'resources': {'skills': []},
            },
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        agy_launch = foreman_launch(agent_file, runtime_kind='herdr')
        self.assertEqual(agy_launch['agent_type'], 'antigravity')

        agent_file.write_text(json.dumps({
            'agent': {
                'name': 'foreman', 'description': 'Lead', 'agent_type': 'cursor',
                'model': 'cursor-pro', 'effort': 'high', 'cwd': '.',
            },
            'roster': {'enabled': False, 'roles': []},
        }), encoding='utf-8')
        with self.assertRaisesRegex(FactoryError, 'pi, claude_code, codex, opencode, antigravity'):
            foreman_launch(agent_file, runtime_kind='herdr')

    def test_coordinator_profiles_and_selected_launch_package_non_pi_foreman_harnesses(self):
        # Arrange / Act / Assert
        cases = (
            ('claude_code', 'claude-sonnet-4-5', 'high'),
            ('codex', 'gpt-5.4', 'xhigh'),
            ('opencode', 'anthropic/claude-sonnet-4-5', None),
            ('antigravity', 'gemini-3-pro', 'high'),
        )
        for harness, model, effort in cases:
            with self.subTest(harness=harness):
                ws = self.root / f'ws-{harness}'
                ws.mkdir()
                team = PiAgentTeam(
                    ws,
                    role_environment=lambda conn, home: role_environment(ws, conn, home),
                    missing_tools=lambda conn: [],
                    runtime_kind='herdr',
                )
                choices = InitialAgentChoices(
                    model, effort,
                    foreman_agent_harness=harness,
                    feature_owner_agent_harness=harness,
                    feature_owner_agent_model=model,
                    feature_owner_agent_effort=effort,
                    grill_me_skill=str(self.grill_skill),
                )
                with patch.dict(os.environ, self._no_pi_env(), clear=True):
                    team.prepare_setup_guidance()
                    team.prepare()
                    team.prepare_roles(choices, execution_enabled=False, repositories=(),
                                       connection=self.connection)
                    foreman_dir = ws / '.factory/agents/foreman'
                    agent_file = foreman_dir / 'agent.json'
                    launch = team.selected_launch(str(agent_file), self.connection)

                    self.assertEqual(launch['agent_type'], harness)
                    self.assertEqual(launch['effort'], effort)
                    self.assertTrue((foreman_dir / 'AGENTS.md').is_file())
                    self.assertTrue((foreman_dir / 'APPEND_SYSTEM.md').is_file())
                    for skill_name in ('foreman', 'factory-maintenance', 'herdr-delegation',
                                       'forgetful-memory'):
                        self.assertTrue(
                            (foreman_dir / 'skills' / skill_name / 'SKILL.md').is_file(),
                        )

                    if harness == 'claude_code':
                        self.assertEqual(
                            (foreman_dir / 'CLAUDE.md').read_text(encoding='utf-8'),
                            '@AGENTS.md\n@APPEND_SYSTEM.md\n',
                        )
                        plugin_dir = foreman_dir / 'plugin'
                        manifest = json.loads(
                            (plugin_dir / '.claude-plugin/plugin.json').read_text(encoding='utf-8'),
                        )
                        self.assertEqual(manifest['name'], 'forgetful-factory-foreman')
                        for skill_name in ('foreman', 'factory-maintenance', 'herdr-delegation',
                                           'forgetful-memory'):
                            self.assertTrue(
                                (plugin_dir / 'skills' / skill_name / 'SKILL.md').is_file(),
                            )
                        self.assertEqual(launch['resources']['plugins'], [str(plugin_dir)])
                        self.assertTrue((plugin_dir / 'skills').is_symlink())

                        # Editing skills/foreman/SKILL.md immediately updates plugin/skills
                        edited_skill = foreman_dir / 'skills/foreman/SKILL.md'
                        edited_skill.write_text(
                            edited_skill.read_text(encoding='utf-8') + '\n# LIVE_EDIT\n',
                            encoding='utf-8',
                        )
                        self.assertIn(
                            '# LIVE_EDIT',
                            (plugin_dir / 'skills/foreman/SKILL.md').read_text(encoding='utf-8'),
                        )
                        team.selected_launch(str(agent_file), self.connection)

                        # Missing @AGENTS.md or @APPEND_SYSTEM.md in CLAUDE.md fails preflight
                        (foreman_dir / 'CLAUDE.md').write_text('custom notes\n', encoding='utf-8')
                        with self.assertRaisesRegex(FactoryError, '@AGENTS.md'):
                            team.selected_launch(str(agent_file), self.connection)
                        (foreman_dir / 'CLAUDE.md').unlink()
                        with self.assertRaisesRegex(FactoryError, 'CLAUDE.md'):
                            team.selected_launch(str(agent_file), self.connection)
                        (foreman_dir / 'CLAUDE.md').write_text(
                            '@AGENTS.md\n@APPEND_SYSTEM.md\n', encoding='utf-8',
                        )

                        # Stale non-symlinked plugin skill copy is rejected by selected_launch
                        (plugin_dir / 'skills').unlink()
                        for sname in ('foreman', 'factory-maintenance', 'herdr-delegation'):
                            sdest = plugin_dir / 'skills' / sname / 'SKILL.md'
                            sdest.parent.mkdir(parents=True, exist_ok=True)
                            sdest.write_text('stale copy\n', encoding='utf-8')
                        with self.assertRaisesRegex(FactoryError, 'differs from'):
                            team.selected_launch(str(agent_file), self.connection)

                        (plugin_dir / '.claude-plugin/plugin.json').unlink()
                        with self.assertRaisesRegex(FactoryError, 'plugin'):
                            team.selected_launch(str(agent_file), self.connection)
                    else:
                        saved = json.loads(agent_file.read_text(encoding='utf-8'))
                        self.assertEqual(saved['agent']['resources'], {'skills': ['./skills']})
                        # Missing AGENTS.md or APPEND_SYSTEM.md must fail selected_launch
                        (foreman_dir / 'APPEND_SYSTEM.md').unlink()
                        with self.assertRaisesRegex(FactoryError, 'APPEND_SYSTEM.md'):
                            team.selected_launch(str(agent_file), self.connection)

    def test_launcher_forwards_append_system_without_duplicating_claude_md(self):
        # Arrange
        cases = (
            ('claude_code', 'claude-sonnet-4-5', 'high'),
            ('codex', 'gpt-5.4', 'xhigh'),
            ('opencode', 'anthropic/claude-sonnet-4-5', None),
        )
        for harness, model, effort in cases:
            with self.subTest(harness=harness):
                ws = self.root / f'launch-{harness}'
                ws.mkdir()
                team = PiAgentTeam(
                    ws,
                    role_environment=lambda conn, home: role_environment(ws, conn, home),
                    missing_tools=lambda conn: [],
                    runtime_kind='herdr',
                )
                choices = InitialAgentChoices(
                    model, effort,
                    foreman_agent_harness=harness,
                    feature_owner_agent_harness=harness,
                    feature_owner_agent_model=model,
                    feature_owner_agent_effort=effort,
                    grill_me_skill=str(self.grill_skill),
                )
                team.prepare_setup_guidance()
                team.prepare()
                with patch.dict(os.environ, self._no_pi_env(), clear=True):
                    team.prepare_roles(choices, execution_enabled=False, repositories=(),
                                       connection=self.connection)
                foreman_dir = ws / '.factory/agents/foreman'
                append_file = foreman_dir / 'APPEND_SYSTEM.md'
                append_file.write_text('CUSTOM_APPEND_SYSTEM_SENTINEL\n', encoding='utf-8')
                log_path = self.root / f'cli-{harness}.jsonl'
                env = self._no_pi_env({
                    'PYTHONPATH': str(Path(__file__).resolve().parents[1] / 'src'),
                    'FAKE_CLI_LOG': str(log_path),
                    'HC_TERMINAL_ID': 't1',
                })

                # Act
                res = subprocess.run(
                    [sys.executable, '-m', LAUNCHER_MODULE, 'foreman',
                     '--workspace', str(ws), '--root'],
                    cwd=foreman_dir, env=env, capture_output=True, text=True, timeout=30,
                )

                # Assert
                self.assertEqual(res.returncode, 0, res.stderr)
                call = [
                    e for e in (json.loads(line) for line in log_path.read_text().splitlines())
                    if 'name' in e
                ][-1]
                if harness == 'claude_code':
                    self.assertIn('--plugin-dir', call['args'])
                    self.assertIn(str(foreman_dir / 'plugin'), call['args'])
                    prompt_arg = call['args'][call['args'].index('--append-system-prompt') + 1]
                    self.assertIn('Read these selected skills before work:', prompt_arg)
                    self.assertNotIn('CUSTOM_APPEND_SYSTEM_SENTINEL', prompt_arg)
                    # When CLAUDE.md lacks @APPEND_SYSTEM.md, APPEND_SYSTEM.md IS forwarded
                    (foreman_dir / 'CLAUDE.md').write_text('@AGENTS.md\n', encoding='utf-8')
                    res2 = subprocess.run(
                        [sys.executable, '-m', LAUNCHER_MODULE, 'foreman',
                         '--workspace', str(ws), '--root'],
                        cwd=foreman_dir, env=env, capture_output=True, text=True, timeout=30,
                    )
                    self.assertEqual(res2.returncode, 0, res2.stderr)
                    call2 = [
                        e for e in (json.loads(line) for line in log_path.read_text().splitlines())
                        if 'name' in e
                    ][-1]
                    prompt_arg2 = call2['args'][call2['args'].index('--append-system-prompt') + 1]
                    self.assertIn('CUSTOM_APPEND_SYSTEM_SENTINEL', prompt_arg2)
                    # When CLAUDE.md also lacks @AGENTS.md, AGENTS.md IS forwarded too
                    (foreman_dir / 'CLAUDE.md').write_text('custom notes\n', encoding='utf-8')
                    res3 = subprocess.run(
                        [sys.executable, '-m', LAUNCHER_MODULE, 'foreman',
                         '--workspace', str(ws), '--root'],
                        cwd=foreman_dir, env=env, capture_output=True, text=True, timeout=30,
                    )
                    self.assertEqual(res3.returncode, 0, res3.stderr)
                    call3 = [
                        e for e in (json.loads(line) for line in log_path.read_text().splitlines())
                        if 'name' in e
                    ][-1]
                    prompt_arg3 = call3['args'][call3['args'].index('--append-system-prompt') + 1]
                    self.assertIn('# Factory Foreman', prompt_arg3)
                    self.assertIn('CUSTOM_APPEND_SYSTEM_SENTINEL', prompt_arg3)
                elif harness == 'codex':
                    dev_inst = next(
                        a.split('=', 1)[1] for a in call['args']
                        if a.startswith('developer_instructions=')
                    )
                    self.assertIn('CUSTOM_APPEND_SYSTEM_SENTINEL', json.loads(dev_inst))
                    self.assertIn('Read these selected skills before work:', json.loads(dev_inst))
                elif harness == 'opencode':
                    cfg = json.loads(call['env']['OPENCODE_CONFIG_CONTENT'])
                    self.assertIn(str(append_file.absolute()), cfg.get('instructions', []))
                    self.assertIn(str(foreman_dir / 'skills'), cfg['skills']['paths'])


class _FakeChatChannel:
    name = 'discord'

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._changed = threading.Condition(self._lock)
        self.inbound: list[ChatMessage] = []
        self.posted: list[str] = []
        self.marked: list[tuple[str, Delivery]] = []

    def start(self) -> None:
        return

    def online(self) -> None:
        return

    def close(self, _reason: str) -> None:
        return

    def receive(self) -> list[ChatMessage]:
        with self._lock:
            items = list(self.inbound)
            self.inbound.clear()
            return items

    def post(self, text: str) -> None:
        with self._lock:
            self.posted.append(text)
            self._changed.notify_all()

    def mark(self, message_id: str, delivery: Delivery) -> None:
        with self._lock:
            self.marked.append((message_id, delivery))
            self._changed.notify_all()

    def snapshot(self) -> tuple[list[str], list[tuple[str, Delivery]]]:
        with self._lock:
            return list(self.posted), list(self.marked)


class ZeroPiInitCliTests(unittest.TestCase):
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
        for name in ('claude', 'codex', 'opencode', 'agy'):
            _write_exe(self.bin / name, FAKE_CLI)
        for sys_tool in ('git', 'python3', 'sh'):
            resolved = shutil.which(sys_tool)
            assert resolved is not None
            (self.bin / sys_tool).symlink_to(resolved)
        self.gh_state = self.root / 'gh-state.json'
        self.gh_state.write_text('{}', encoding='utf-8')
        # Zero pi/node/npm on PATH and no ~/.pi directory
        self.env = {
            'PATH': str(self.bin),
            'PYTHONPATH': str(ROOT / 'src'),
            'HOME': str(self.root / 'empty-home'),
            'GH_STATE': str(self.gh_state),
            'XDG_STATE_HOME': str(self.root / 'state'),
        }
        (self.root / 'empty-home').mkdir()

    def _repo(self, name: str = 'app') -> Path:
        repo = self.root / name
        repo.mkdir()
        subprocess.run(['git', '-C', str(repo), 'init', '-q'], check=True)
        subprocess.run(
            ['git', '-C', str(repo), 'remote', 'add', 'origin', 'git@github.com:team/app.git'],
            check=True,
        )
        return repo

    def _run_init(
        self,
        repo: Path,
        *args: str,
        stdin: str = '1\ny\n',
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable, '-P', '-m', 'forgetful_factory', 'init',
                '--workspace', str(repo),
                '--repo', str(repo),
                '--label', 'factory',
                '--forgetful-instance', 'local',
                '--forgetful-project', '12',
                '--grill-me-skill', str(self.grill_skill),
                *args,
            ],
            cwd=repo,
            env=env or self.env,
            input=stdin,
            capture_output=True,
            text=True,
            timeout=25,
        )

    def test_tmux_rejects_non_pi_foreman_while_herdr_accepts_antigravity_foreman(self):
        # Arrange
        repo_tmux = self._repo('tmux-foreman')
        repo_agy = self._repo('agy-foreman')
        repo_bad = self._repo('bad-foreman')

        # Act
        tmux_res = self._run_init(
            repo_tmux, '--runtime', 'tmux', '--foreman-harness', 'claude_code',
            '--foreman-model', 'claude-sonnet-4-5', '--foreman-effort', 'high', '--planning-only',
        )
        agy_res = self._run_init(
            repo_agy, '--runtime', 'herdr', '--foreman-harness', 'antigravity',
            '--foreman-model', 'gemini-3-pro', '--foreman-effort', 'high', '--planning-only',
        )
        bad_res = self._run_init(
            repo_bad, '--runtime', 'herdr', '--foreman-harness', 'cursor',
            '--foreman-model', 'cursor-pro', '--foreman-effort', 'high', '--planning-only',
        )

        # Assert
        self.assertNotEqual(tmux_res.returncode, 0)
        self.assertIn('--runtime herdr', tmux_res.stderr)
        self.assertEqual(agy_res.returncode, 0, agy_res.stderr)
        foreman_json = json.loads(
            (repo_agy / '.factory/agents/foreman/agent.json').read_text(encoding='utf-8')
        )
        self.assertEqual(foreman_json['agent']['agent_type'], 'antigravity')
        self.assertFalse((repo_agy / '.factory/pi-profile.json').exists())
        self.assertNotEqual(bad_res.returncode, 0)
        self.assertIn('antigravity', bad_res.stderr)

    def test_zero_pi_init_claude_codex_and_opencode_with_no_pi_node_or_npm_on_path(self):
        # Arrange
        repo_claude = self._repo('app-claude')
        repo_codex = self._repo('app-codex')
        repo_oc = self._repo('app-opencode')
        repo_oc_err = self._repo('app-opencode-err')

        # Act
        res_claude = self._run_init(
            repo_claude, '--runtime', 'herdr',
            '--foreman-harness', 'claude_code', '--foreman-model', 'claude-sonnet-4-5',
            '--foreman-effort', 'high', '--planning-only',
        )
        res_codex = self._run_init(
            repo_codex, '--runtime', 'herdr',
            '--foreman-harness', 'codex', '--foreman-model', 'gpt-5.4',
            '--foreman-effort', 'xhigh', '--planning-only',
        )
        res_oc = self._run_init(
            repo_oc, '--runtime', 'herdr',
            '--foreman-harness', 'opencode', '--foreman-model', 'anthropic/claude-sonnet-4-5',
            '--planning-only',
        )
        res_oc_err = self._run_init(
            repo_oc_err, '--runtime', 'herdr',
            '--foreman-harness', 'opencode', '--foreman-model', 'anthropic/claude-sonnet-4-5',
            '--foreman-effort', 'high', '--planning-only',
        )

        # Assert
        self.assertEqual(res_claude.returncode, 0, res_claude.stderr)
        self.assertEqual(res_codex.returncode, 0, res_codex.stderr)
        self.assertEqual(res_oc.returncode, 0, res_oc.stderr)
        self.assertNotEqual(res_oc_err.returncode, 0)
        self.assertIn('effort is unsupported for opencode', res_oc_err.stderr)

        for repo in (repo_claude, repo_codex, repo_oc):
            self.assertFalse((repo / '.factory/pi-profile.json').exists())
            self.assertTrue((repo / '.factory/setup-complete.json').is_file())
            self.assertNotIn('Use this Pi profile?', res_claude.stdout)

        foreman_claude = repo_claude / '.factory/agents/foreman'
        self.assertEqual(
            (foreman_claude / 'CLAUDE.md').read_text(encoding='utf-8'),
            '@AGENTS.md\n@APPEND_SYSTEM.md\n',
        )
        self.assertTrue((foreman_claude / 'plugin/.claude-plugin/plugin.json').is_file())
        cfg_claude = load_configuration(repo_claude)
        conn = ForgetfulConnection(database=str(repo_claude / '.factory/data/forgetful.db'))
        team = PiAgentTeam(
            repo_claude,
            role_environment=lambda c, h: role_environment(repo_claude, c, h),
            missing_tools=lambda c: [],
            runtime_kind='herdr',
        )
        with patch.dict(os.environ, self.env, clear=True):
            launch = team.selected_launch(cfg_claude.foreman_agent_file, conn)
        self.assertEqual(launch['agent_type'], 'claude_code')
        self.assertEqual(launch['resources']['plugins'], [str(foreman_claude / 'plugin')])

        foreman_oc = read_definition(repo_oc / '.factory/agents/foreman/agent.json')['agent']
        self.assertEqual(foreman_oc['agent_type'], 'opencode')
        self.assertIsNone(foreman_oc['effort'])
        owner_oc = read_definition(repo_oc / '.factory/agents/feature-owner/agent.json')['agent']
        self.assertEqual(owner_oc['agent_type'], 'opencode')
        self.assertIsNone(owner_oc['effort'])

        foreman_codex = read_definition(repo_codex / '.factory/agents/foreman/agent.json')['agent']
        self.assertEqual((foreman_codex['agent_type'], foreman_codex['effort']), ('codex', 'xhigh'))

    def test_interactive_herdr_non_pi_wizard_skips_pi_and_mixed_setup_requires_pi(self):
        # Arrange 1: interactive non-Pi Foreman wizard without pi/node/npm on PATH
        repo = self._repo('wizard-zero-pi')
        answers = '\n'.join((
            '2',            # Foreman harness: 2=claude_code
            '2',            # Foreman model: 2=claude-sonnet-4-5
            '3',            # Foreman effort: 3=high
            '1',            # Setup route: 1=Manual
            '3', '1', '5',  # Feature-owner: 3=codex, model 1 (gpt-5.3-codex), effort 5=high
            '1',            # Research: 1=Inherit Feature-owner
            '4', '1',       # Implementation: 4=opencode, model 1 (no effort)
            '2', '2', '3',  # Review: 2=claude_code, model 2 (claude-sonnet-4-5), effort 3=high
            '1', 'y',       # Definition of Done: merge + confirm
        )) + '\n'

        # Act 1
        wizard_res = self._run_init(repo, '--runtime', 'herdr', stdin=answers)

        # Assert 1
        self.assertEqual(wizard_res.returncode, 0, wizard_res.stderr)
        self.assertIn('Foreman harness choices:', wizard_res.stdout)
        self.assertNotIn('Use this Pi profile?', wizard_res.stdout)
        self.assertFalse((repo / '.factory/pi-profile.json').exists())
        foreman = read_definition(repo / '.factory/agents/foreman/agent.json')['agent']
        owner = read_definition(repo / '.factory/agents/feature-owner/agent.json')['agent']
        self.assertEqual((foreman['agent_type'], foreman['model']),
                         ('claude_code', 'claude-sonnet-4-5'))
        self.assertEqual((owner['agent_type'], owner['effort']), ('codex', 'high'))

        # Arrange 2: mixed flags (--foreman-harness claude_code --feature-owner-harness pi)
        # require Pi consent and Pi binary
        repo_declined = self._repo('mixed-declined')
        declined = self._run_init(
            repo_declined, '--runtime', 'herdr',
            '--foreman-harness', 'claude_code', '--foreman-model', 'claude-sonnet-4-5',
            '--foreman-effort', 'high',
            '--feature-owner-harness', 'pi', '--feature-owner-model', 'provider/model',
            '--feature-owner-effort', 'high', '--planning-only',
            stdin='n\n',
        )
        self.assertNotEqual(declined.returncode, 0)
        self.assertIn('Shared Pi profile consent declined', declined.stderr)

        # Act 2: with pi present and consent given, mixed setup succeeds and saves pi-profile.json
        mixed_bin = self.root / 'mixed-bin'
        mixed_bin.mkdir()
        for item in self.bin.iterdir():
            (mixed_bin / item.name).symlink_to(item)
        _write_exe(mixed_bin / 'pi', COMMAND)
        pi_home = self.root / 'pi-home'
        pi_home.mkdir()
        mixed_env = dict(self.env, PATH=str(mixed_bin), PI_CODING_AGENT_DIR=str(pi_home))
        repo_mixed = self._repo('mixed-ok')
        mixed_answers = '\n'.join((
            '2',            # Foreman harness: 2=claude_code
            '2',            # Foreman model: 2=claude-sonnet-4-5
            '3',            # Foreman effort: 3=high
            '1',            # Manual
            '1',            # Feature-owner harness: 1=pi -> lazy Pi consent!
            'y',            # Accept Pi profile consent
            '1', '5',       # Feature-owner Pi model 1, effort 5=high
            '1',            # Research: Inherit Feature-owner
            '4', '1',       # Implementation: opencode model 1
            '3', '1', '5',  # Review: codex model 1 effort 5=high
            '1', 'y',       # DoD merge + confirm
        )) + '\n'
        mixed_res = self._run_init(
            repo_mixed, '--runtime', 'herdr', stdin=mixed_answers, env=mixed_env,
        )
        self.assertEqual(mixed_res.returncode, 0, mixed_res.stderr)
        self.assertIn('Use this Pi profile?', mixed_res.stdout)
        self.assertTrue((repo_mixed / '.factory/pi-profile.json').is_file())


class ForemanMaintenanceGuidanceTests(unittest.TestCase):
    def test_foreman_agents_and_maintenance_skill_document_herdr_harnesses_and_reload(self):
        # Arrange
        agents_path = resource_root() / 'foreman/AGENTS.md'
        skill_path = resource_root() / 'foreman/skills/factory-maintenance/SKILL.md'

        # Act
        agents_text = agents_path.read_text(encoding='utf-8')
        skill_text = skill_path.read_text(encoding='utf-8')

        # Assert: <= 100 columns
        for label, path, text in (('AGENTS.md', agents_path, agents_text),
                                  ('SKILL.md', skill_path, skill_text)):
            for lineno, line in enumerate(text.splitlines(), 1):
                self.assertLessEqual(
                    len(line), 100, f'{label}:{lineno} exceeds 100 cols: {line!r}',
                )

        # Assert: setup contract kept + multi-harness / reload guidance accurate
        self.assertIn(
            'Setup is incomplete until first init validation', agents_text.split('\n\n')[1],
        )
        self.assertIn('hc run', agents_text)
        self.assertIn('/reload', agents_text)
        for token in ('claude_code', 'codex', 'opencode', 'antigravity', '.factory/agents/<name>/',
                      '/reload', 'hc run', '--plugin-dir'):
            self.assertIn(token, skill_text)

    def test_legacy_foreman_agents_paragraph_passes_prepare_setup_guidance(self):
        # Arrange: pre-Stage-4 tmux Foreman AGENTS.md paragraph 1 (byte-for-byte compatible)
        legacy_p1 = (
            'Check saved setup with `"$FACTORY_COMMAND" watch --status '
            '--workspace "$FACTORY_WORKSPACE"`.\n'
            '`FACTORY_COMMAND` is one path that runs this Factory. Always pass the exported '
            'workspace; the\n'
            'Foreman role cwd is not the workspace.\n'
            'Setup is incomplete until first init validation or explicit `init --finalize` '
            'succeeds. The\n'
            'complete starter roster is already present. While incomplete, do not dispatch '
            'feature owners or\n'
            'ad-hoc subagents, restore plans, scaffold issues or start watching. Help finish '
            'configuration using\n'
            'the maintenance skill. Python refuses watching until first setup completes; these\n'
            'instructions do not sandbox tools or prevent dispatch.\n'
            'After finalization, have the user run `/reload` while idle before dispatching in '
            'this conversation.'
        )
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp)
            foreman_agents = workspace / '.factory/agents/foreman/AGENTS.md'
            foreman_agents.parent.mkdir(parents=True)
            foreman_agents.write_text('# Factory Foreman\n\n' + legacy_p1 + '\n', encoding='utf-8')
            team = PiAgentTeam(
                workspace,
                role_environment=lambda conn, home: role_environment(workspace, conn, home),
                missing_tools=lambda conn: [],
                runtime_kind='tmux',
            )

            # Act / Assert: does NOT raise Stale testing guidance
            team.prepare_setup_guidance()

    def test_herdr_delegation_and_foreman_skills_require_created_ms_recovery_check(self):
        foreman_skill = (resource_root() / 'foreman/skills/foreman/SKILL.md').read_text(
            encoding='utf-8',
        )
        delegation_skill = (
            resource_root() / 'herdr/skills/herdr-delegation/SKILL.md'
        ).read_text(encoding='utf-8')
        for label, text in (('foreman/SKILL.md', foreman_skill),
                            ('herdr-delegation/SKILL.md', delegation_skill)):
            self.assertIn('hc get --json <recorded_hc_terminal_id>', text, label)
            self.assertIn('created_ms', text, label)
            for lineno, line in enumerate(text.splitlines(), 1):
                self.assertLessEqual(len(line), 100, f'{label}:{lineno} exceeds 100 cols')

    def test_coordinator_profiles_set_can_delegate_false_on_herdr_leaf_roles_only(self):
        # Arrange
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            grill_skill = root / 'grill-me/SKILL.md'
            grill_skill.parent.mkdir(parents=True)
            grill_skill.write_text(
                '---\nname: grill-me\ndescription: Ask questions.\n---\n', encoding='utf-8',
            )
            tdd_skill = root / 'tdd/SKILL.md'
            tdd_skill.parent.mkdir(parents=True)
            tdd_skill.write_text(
                '---\nname: tdd\ndescription: Test first.\n---\n', encoding='utf-8',
            )
            herdr_ws = root / 'herdr-ws'
            tmux_ws = root / 'tmux-ws'
            herdr_ws.mkdir()
            tmux_ws.mkdir()
            choices = InitialAgentChoices(
                'provider/model', 'high',
                foreman_agent_harness='pi',
                feature_owner_agent_harness='pi',
                feature_owner_agent_model='provider/model',
                feature_owner_agent_effort='high',
                research_agent_harness='pi',
                research_agent_model='provider/model',
                research_agent_effort='high',
                implementation_agent_harness='pi',
                implementation_agent_model='provider/model',
                implementation_agent_effort='high',
                review_agent_harness='pi',
                review_agent_model='provider/model',
                review_agent_effort='high',
                grill_me_skill=str(grill_skill),
                tdd_skill=str(tdd_skill),
            )

            # Act
            CoordinatorProfiles(herdr_ws, runtime_kind='herdr').prepare(True, choices)
            CoordinatorProfiles(tmux_ws, runtime_kind='tmux').prepare(True, choices)

            # Assert
            for leaf in ('research', 'implementation', 'review'):
                herdr_agent = json.loads(
                    (herdr_ws / '.factory/agents' / leaf / 'agent.json').read_text(
                        encoding='utf-8',
                    ),
                )['agent']
                self.assertIs(herdr_agent['can_delegate'], False, leaf)
                tmux_agent = json.loads(
                    (tmux_ws / '.factory/agents' / leaf / 'agent.json').read_text(
                        encoding='utf-8',
                    ),
                )['agent']
                self.assertNotIn('can_delegate', tmux_agent, leaf)
            for parent in ('foreman', 'feature-owner'):
                herdr_parent = json.loads(
                    (herdr_ws / '.factory/agents' / parent / 'agent.json').read_text(
                        encoding='utf-8',
                    ),
                )['agent']
                self.assertNotIn('can_delegate', herdr_parent, parent)
                tmux_parent = json.loads(
                    (tmux_ws / '.factory/agents' / parent / 'agent.json').read_text(
                        encoding='utf-8',
                    ),
                )['agent']
                self.assertNotIn('can_delegate', tmux_parent, parent)


class ZeroPiEndToEndLifecycleTests(unittest.TestCase):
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
        self.session = f'herdr-zpi-{uuid.uuid4().hex[:10]}'
        self.grill_skill = install_grill_skill(self.root)
        self.gh_state = self.root / 'gh-state.json'
        self.gh_state.write_text('{}', encoding='utf-8')
        self.plans_path = self.root / 'plans.json'
        self.trace_log = self.workspace / '.factory/zero-pi-trace.jsonl'

        _write_exe(
            self.bin / 'hc',
            f'#!{sys.executable}\n'
            'import os, sys\n'
            f'os.execv({sys.executable!r}, [{sys.executable!r}, "-u", {str(FAKE_HC_SCRIPT)!r}, '
            '*sys.argv[1:]])\n',
        )
        _write_exe(self.bin / 'gh', INIT_GH.replace(
            "    if endpoint.endswith('/issues'):",
            "    if endpoint.endswith('/issues'):",
        ).replace(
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
        _write_exe(self.bin / 'forgetful', COMMAND)
        # Pure-Python multi-harness fake CLIs (zero node/npm/pi required!)
        driver = '''#!/usr/bin/env python3
import contextlib
import json
import os
import subprocess
import sys
from pathlib import Path

name = Path(sys.argv[0]).name
args = sys.argv[1:]

if name == 'claude' and '--input-format' in args:
    req = json.loads(sys.stdin.readline())
    print(json.dumps({
        'type': 'control_response',
        'response': {
            'subtype': 'success',
            'request_id': req['request_id'],
            'response': {'models': [
                {'value': 'claude-sonnet-4-5'},
                {'value': 'claude-opus-4-6'},
            ]},
        },
    }))
    sys.exit(0)
if name == 'codex' and args == ['debug', 'models']:
    print(json.dumps({'models': [{'slug': 'gpt-5.4', 'visibility': 'list'}]}))
    sys.exit(0)
if name == 'opencode' and args == ['models']:
    print('anthropic/claude-sonnet-4-5\\n')
    sys.exit(0)

trace_file = os.environ.get('ZERO_PI_TRACE')
if trace_file:
    with open(trace_file, 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({
            'role': os.environ.get('FACTORY_AGENT_ROLE'),
            'name': name,
            'args': args,
            'cwd': os.getcwd(),
            'depth': os.environ.get('FACTORY_AGENT_DEPTH'),
            'default_harness': os.environ.get('FACTORY_DEFAULT_HARNESS'),
            'default_model': os.environ.get('FACTORY_DEFAULT_MODEL'),
            'default_effort': os.environ.get('FACTORY_DEFAULT_EFFORT'),
            'has_pi_dir': 'PI_CODING_AGENT_DIR' in os.environ,
            'has_discord_token': 'DISCORD_BOT_TOKEN' in os.environ,
            'session_id': os.environ.get('FACTORY_AGENT_SESSION_ID'),
            'opencode_cfg': os.environ.get('OPENCODE_CONFIG_CONTENT'),
        }) + '\\n')

def run_claude_hook(hook_name, payload):
    if name != 'claude' or '--settings' not in args:
        return
    settings = json.loads(Path(args[args.index('--settings') + 1]).read_text(encoding='utf-8'))
    hook_cmd = settings['hooks'][hook_name][0]['hooks'][0]['command']
    subprocess.run(hook_cmd, shell=True, input=json.dumps(payload), text=True, check=True)

if name == 'claude':
    run_claude_hook('SessionStart', {
        'hook_event_name': 'SessionStart',
        'session_id': f'claude-{os.environ.get("FACTORY_AGENT_ROLE", "role")}',
    })

if os.environ.get('FACTORY_AGENT_ROLE') == 'foreman' and os.environ.get('FLEET_SCRIPT') != '1':
    print('CLAUDE_FOREMAN_READY', flush=True)
    for line in sys.stdin:
        text = line.strip()
        if not text:
            continue
        if trace_file:
            with open(trace_file, 'a', encoding='utf-8') as stream:
                stream.write(json.dumps({'kind': 'foreman_stdin', 'text': text}) + '\\n')
        if text == 'EXIT_FAKE':
            break
        if 'Factory issue notification.' in text:
            run_claude_hook('Stop', {
                'hook_event_name': 'Stop',
                'session_id': 'claude-foreman',
                'last_assistant_message': 'Claude Foreman accepted issue #11.',
            })
        elif '[discord]' in text:
            run_claude_hook('Stop', {
                'hook_event_name': 'Stop',
                'session_id': 'claude-foreman',
                'last_assistant_message': 'Claude Foreman received Discord update.',
            })
    sys.exit(0)
'''
        for cli_name in ('claude', 'codex', 'opencode'):
            _write_exe(self.bin / cli_name, driver)
        for sys_tool in ('git', 'python3', 'sh'):
            resolved = shutil.which(sys_tool)
            assert resolved is not None
            (self.bin / sys_tool).symlink_to(resolved)

        self.env = {
            'PATH': str(self.bin),
            'PYTHONPATH': str(ROOT / 'src'),
            'HOME': str(self.root / 'empty-home'),
            'XDG_RUNTIME_DIR': str(self.runtime_dir),
            'XDG_STATE_HOME': str(self.state_dir),
            'XDG_CONFIG_HOME': str(self.config_dir),
            'HC_SESSION': self.session,
            'GH_STATE': str(self.gh_state),
            'PLANNING_STATE': str(self.plans_path),
            'ZERO_PI_TRACE': str(self.trace_log),
        }
        (self.root / 'empty-home').mkdir()
        self.control = fake_hc.FakeHcControl(self.session, self.runtime_dir)
        self.addCleanup(self.control.stop_server)

    def _create_git_repo(self, name: str = 'app') -> Path:
        repo = self.workspace / name
        repo.mkdir(parents=True, exist_ok=True)
        subprocess.run(['git', 'init', '-b', 'main', str(repo)], check=True, capture_output=True)
        subprocess.run(
            ['git', '-C', str(repo), 'remote', 'add', 'origin', 'git@github.com:team/app.git'],
            check=True, capture_output=True,
        )
        subprocess.run(
            ['git', '-C', str(repo), '-c', 'user.name=Test', '-c', 'user.email=t@example.invalid',
             'commit', '--allow-empty', '-qm', 'init'],
            check=True, capture_output=True,
        )
        return repo

    def _cli(self, *args: str, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, '-P', '-m', 'forgetful_factory', *args],
            cwd=self.workspace, env=self.env, input=input_text,
            capture_output=True, text=True, timeout=30,
        )

    def _traces(self) -> list[dict]:
        if not self.trace_log.exists():
            return []
        return [
            json.loads(line)
            for line in self.trace_log.read_text(encoding='utf-8').splitlines()
        ]

    def test_zero_pi_plain_watch_claude_foreman_discord_reply_relay(self):
        # Arrange
        repo = self._create_git_repo()
        init = self._cli(
            'init', '--workspace', str(self.workspace), '--repo', str(repo),
            '--label', 'factory', '--runtime', 'herdr',
            '--foreman-harness', 'claude_code', '--foreman-model', 'claude-sonnet-4-5',
            '--foreman-effort', 'high', '--forgetful-instance', 'local',
            '--forgetful-project', '12', '--planning-only',
            '--grill-me-skill', str(self.grill_skill),
            input_text='1\ny\n',
        )
        self.assertEqual(init.returncode, 0, init.stderr)
        self.assertFalse((self.workspace / '.factory/pi-profile.json').exists())

        store = TomlConfigurationStore(self.workspace)
        loaded = load_configuration(self.workspace)
        updated = type(loaded)(
            watcher_label=loaded.watcher_label,
            foreman_agent_file=loaded.foreman_agent_file,
            execution_enabled=loaded.execution_enabled,
            repository=loaded.repository,
            forgetful=loaded.forgetful,
            discord=DiscordSettings('123456789012345678', ('234567890123456789',)),
            env_file=loaded.env_file,
            alert_after_failed_polls=loaded.alert_after_failed_polls,
            runtime=RuntimeSettings(kind='herdr', session=self.session, space='zpi', tab='lead'),
        )
        (self.workspace / '.factory/factory.toml').unlink()
        store.save(updated)
        config = load_configuration(self.workspace)

        self.gh_state.write_text(json.dumps({
            'sources': {'team/app': [[{
                'number': 11,
                'title': 'Zero-Pi Claude Foreman issue',
                'body': 'Verify reply hook',
                'state': 'open',
                'html_url': 'https://github.com/team/app/issues/11',
                'updated_at': '2026-01-01T00:00:00Z',
                'labels': [{'name': 'factory'}],
            }]]},
        }), encoding='utf-8')
        fake_chat = _FakeChatChannel()

        with patch.dict(os.environ, {**self.env, 'DISCORD_BOT_TOKEN': 'secret-token'}, clear=True):
            watcher = build_watcher(
                sys.executable, config, self.workspace,
                deadlines=DeadlinePolicy(), chat_interval=0.05,
            )
            watcher.relay.chat = fake_chat
            stop_holder: list = []
            errors: list[tuple[str, BaseException | None]] = []

            def runner() -> None:
                with watch_stop_scope() as stop:
                    stop_holder.append(stop)
                    try:
                        watcher.run(config, self.workspace, 0.05, lambda: True,
                                    lambda _m: None, lambda m, e: errors.append((m, e)))
                    except KeyboardInterrupt:
                        pass

            thread = threading.Thread(target=runner, daemon=True)
            thread.start()
            try:
                deadline = time.monotonic() + 15.0
                sent_discord = False
                while time.monotonic() < deadline:
                    posted, marked = fake_chat.snapshot()
                    if not sent_discord and any('issue #11' in p for p in posted):
                        with fake_chat._lock:
                            fake_chat.inbound.append(
                                ChatMessage('msg-1', 'scott', 'Status check please'),
                            )
                        sent_discord = True
                    if (any('Discord update' in p for p in posted)
                            and ('msg-1', Delivery.SENT) in marked):
                        break
                    time.sleep(0.05)
                posted, marked = fake_chat.snapshot()
                self.assertTrue(any('Claude Foreman accepted issue #11.' in p for p in posted),
                                posted)
                self.assertTrue(any('Claude Foreman received Discord update.' in p for p in posted),
                                posted)
                self.assertIn(('msg-1', Delivery.SENT), marked)
            finally:
                if stop_holder:
                    stop_holder[0].requested = True
                thread.join(timeout=10.0)
                self.assertFalse(thread.is_alive())
            self.assertEqual(errors, [])

        traces = self._traces()
        foreman_launch_trace = next(t for t in traces if t.get('role') == 'foreman')
        self.assertFalse(foreman_launch_trace['has_pi_dir'])
        self.assertFalse(foreman_launch_trace['has_discord_token'])
        self.assertEqual(foreman_launch_trace['default_harness'], 'claude_code')
        self.assertIn('--plugin-dir', foreman_launch_trace['args'])

    def test_zero_pi_assisted_finalize_watch_control_and_update_dry_run(self):
        # Arrange
        repo = self._create_git_repo()
        init = self._cli(
            'init', '--workspace', str(self.workspace), '--repo', str(repo),
            '--label', 'factory', '--runtime', 'herdr',
            '--foreman-harness', 'claude_code', '--foreman-model', 'claude-sonnet-4-5',
            '--foreman-effort', 'high', '--forgetful-instance', 'local',
            '--forgetful-project', '12', '--planning-only',
            '--grill-me-skill', str(self.grill_skill), '--assisted',
        )
        self.assertEqual(init.returncode, 0, init.stderr)
        status_proc = self._cli('watch', '--workspace', str(self.workspace), '--status')
        self.assertEqual(status_proc.returncode, 0, status_proc.stderr)
        status = json.loads(status_proc.stdout)
        self.assertEqual(status['foreman'], 'ready')
        self.assertEqual(status['setup'], 'incomplete')
        owner_pid = status['owner_pid']

        def _cleanup_owner() -> None:
            if owner_pid:
                with contextlib.suppress(ProcessLookupError):
                    os.kill(owner_pid, signal.SIGTERM)

        self.addCleanup(_cleanup_owner)

        # Act: subagent depth 1 cannot finalize, but root Foreman (FACTORY_AGENT_DEPTH=0) CAN!
        subagent_fin = subprocess.run(
            [sys.executable, '-P', '-m', 'forgetful_factory', 'init',
             '--workspace', str(self.workspace), '--finalize', '--delegated-work-stopped'],
            cwd=self.workspace,
            env={**self.env, 'FACTORY_AGENT_DEPTH': '1'},
            input='1\ny\n', capture_output=True, text=True, timeout=30,
        )
        self.assertNotEqual(subagent_fin.returncode, 0)
        self.assertIn('Factory subagent', subagent_fin.stderr)

        fin = subprocess.run(
            [sys.executable, '-P', '-m', 'forgetful_factory', 'init',
             '--workspace', str(self.workspace), '--finalize', '--delegated-work-stopped'],
            cwd=self.workspace,
            env={**self.env, 'FACTORY_AGENT_DEPTH': '0'},
            input='1\ny\n', capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(fin.returncode, 0, fin.stderr)

        # Dynamically added Pi role on a zero-Pi factory is refused without pi-profile.json (M1)
        ad_hoc_pi = self.workspace / '.factory/agents/ad-hoc-pi'
        ad_hoc_pi.mkdir(parents=True)
        (ad_hoc_pi / 'agent.json').write_text(json.dumps({
            'agent_type': 'pi', 'model': 'provider/model', 'effort': 'high',
        }), encoding='utf-8')
        unconsented_pi = subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, 'ad-hoc-pi',
             '--workspace', str(self.workspace)],
            cwd=self.workspace,
            env={**self.env, 'FACTORY_AGENT_DEPTH': '0'},
            capture_output=True, text=True, timeout=15,
        )
        self.assertNotEqual(unconsented_pi.returncode, 0)
        self.assertIn('pi-profile.json', unconsented_pi.stderr)

        # Unknown --resume ID is refused without writing a session record, and cross-role
        # --resume is refused (M3 + L5)
        unknown_resume = subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, 'feature-owner',
             '--workspace', str(self.workspace), '--resume', 'unknown-session-999'],
            cwd=self.workspace,
            env={**self.env, 'FACTORY_AGENT_DEPTH': '0'},
            capture_output=True, text=True, timeout=15,
        )
        self.assertNotEqual(unknown_resume.returncode, 0)
        self.assertIn('no saved herdr session record', unknown_resume.stderr.lower())
        self.assertFalse(
            (self.workspace / '.factory/runtime/herdr/sessions/unknown-session-999.json').exists(),
        )
        sessions_dir = self.workspace / '.factory/runtime/herdr/sessions'
        foreman_sessions = list(sessions_dir.glob('*.json'))
        self.assertTrue(foreman_sessions)
        foreman_sid = json.loads(foreman_sessions[0].read_text(encoding='utf-8'))[
            'agent_session_id'
        ]
        cross_role = subprocess.run(
            [sys.executable, '-P', '-m', LAUNCHER_MODULE, 'feature-owner',
             '--workspace', str(self.workspace), '--resume', foreman_sid],
            cwd=self.workspace,
            env={**self.env, 'FACTORY_AGENT_DEPTH': '0'},
            capture_output=True, text=True, timeout=15,
        )
        self.assertNotEqual(cross_role.returncode, 0)
        self.assertIn("created for role 'foreman'", cross_role.stderr)
        shutil.rmtree(ad_hoc_pi)
        started = self._cli(
            'watch', '--workspace', str(self.workspace), '--start', '--new-only',
            '--interval', '0.1',
        )
        self.assertEqual(started.returncode, 0, started.stderr)
        self.assertEqual(json.loads(started.stdout)['watcher'], 'running')
        stopped = self._cli('watch', '--workspace', str(self.workspace), '--stop')
        self.assertEqual(stopped.returncode, 0, stopped.stderr)
        self.assertEqual(json.loads(stopped.stdout)['watcher'], 'stopped')
        dry = self._cli('update', '--workspace', str(self.workspace), '--dry-run')
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn('Dry run: nothing was changed.', dry.stdout)
        self.assertNotIn('agentshell/', dry.stdout)
        self.assertNotIn('pi-forgetful/', dry.stdout)

        # Shutdown persistent Foreman cleanly
        from forgetful_factory.agents.adapters.herdr.client import validate_herdr_target
        target = validate_herdr_target(status['target'])
        HerdrClient(self.workspace, session=self.session, env=self.env).send_text_sync(
            target, 'EXIT_FAKE',
        )
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            payload = json.loads(
                self._cli('watch', '--workspace', str(self.workspace), '--status').stdout,
            )
            if payload['recorded_foreman'] == 'stopped':
                break
            time.sleep(0.05)
        self.assertFalse((self.workspace / '.factory/pi-profile.json').exists())

    @unittest.skipIf(REAL_HC is None, 'hc executable not found on PATH')
    def test_real_hc_zero_pi_full_fleet_folder_specialist_and_forgetful_memory(self):
        # Arrange: swap fake hc for real hc binary; zero pi/node/npm on PATH!
        hc_exe = self.bin / 'hc'
        hc_exe.unlink()
        hc_exe.symlink_to(REAL_HC)
        self.addCleanup(
            lambda: subprocess.run(
                [REAL_HC, 'server', 'stop'],
                env=self.env, capture_output=True, timeout=10, check=False,
            ),
        )
        worktree = self.workspace / 'wt-42'
        worktree.mkdir()
        # Replace forgetful with an in-process memory + planning fake CLI
        forgetful_script = (
            COMMAND.replace(
                "name = Path(sys.argv[0]).name\n",
                f"os.environ.setdefault('PLANNING_STATE', {str(self.plans_path)!r})\n"
                "name = Path(sys.argv[0]).name\n",
            ).replace(
                "        elif tool in ('get_plan', 'get_task', 'update_plan', 'update_task'):\n",
                "        elif tool == 'create_memory':\n"
                "            mems = state.setdefault('memories', [])\n"
                "            mem = dict(values, id=len(mems) + 1)\n"
                "            mems.append(mem)\n"
                "            result = {'id': mem['id'], 'title': mem['title'],\n"
                "                      'project_ids': mem.get('project_ids', [])}\n"
                "        elif tool == 'query_memory':\n"
                "            q = values['query'].lower()\n"
                "            hits = [m for m in state.get('memories', [])\n"
                "                    if q in m['title'].lower() or q in m['content'].lower()]\n"
                "            result = {'query': values['query'], 'primary_memories': hits,\n"
                "                      'total_count': len(hits)}\n"
                "        elif tool in ('get_plan', 'get_task', 'update_plan', 'update_task'):\n",
            )
        )
        _write_exe(self.bin / 'forgetful', forgetful_script)

        # Install fleet-mode script inside fake claude/codex/opencode
        fleet_driver = f'''#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys
from pathlib import Path

os.environ.setdefault('ZERO_PI_TRACE', {str(self.trace_log)!r})
os.environ.setdefault('WORKTREE_DIR', {str(worktree)!r})
''' + '''
name = Path(sys.argv[0]).name
args = sys.argv[1:]
if name == 'claude' and '--input-format' in args:
    req = json.loads(sys.stdin.readline())
    print(json.dumps({
        'type': 'control_response',
        'response': {'subtype': 'success', 'request_id': req['request_id'],
                     'response': {'models': [{'value': 'claude-sonnet-4-5'},
                                             {'value': 'claude-opus-4-6'}]}},
    }))
    sys.exit(0)
if name == 'codex' and args == ['debug', 'models']:
    print(json.dumps({'models': [{'slug': 'gpt-5.4', 'visibility': 'list'}]}))
    sys.exit(0)
if name == 'opencode' and args == ['models']:
    print('anthropic/claude-sonnet-4-5\\n')
    sys.exit(0)

if name == 'claude' and '--settings' in args:
    settings = json.loads(Path(args[args.index('--settings') + 1]).read_text(encoding='utf-8'))
    hook_cmd = settings['hooks']['SessionStart'][0]['hooks'][0]['command']
    subprocess.run(hook_cmd, shell=True,
                   input=json.dumps({'hook_event_name': 'SessionStart', 'session_id': 'c-1'}),
                   text=True, check=True)
elif name == 'opencode':
    sys.stdout.write('\\x1b]7501;state=idle:app=opencode\\x1b\\\\')
    sys.stdout.flush()

role = os.environ.get('FACTORY_AGENT_ROLE')
with open(os.environ['ZERO_PI_TRACE'], 'a', encoding='utf-8') as stream:
    stream.write(json.dumps({
        'role': role,
        'harness': name,
        'args': args,
        'cwd': os.getcwd(),
        'depth': os.environ.get('FACTORY_AGENT_DEPTH'),
        'has_pi_dir': 'PI_CODING_AGENT_DIR' in os.environ,
        'project_id': os.environ.get('FACTORY_FORGETFUL_PROJECT_ID'),
    }) + '\\n')

launcher = os.environ['FACTORY_HERDR_LAUNCH']
my_tid = os.environ['HC_TERMINAL_ID']
if role == 'foreman':
    f_env = dict(os.environ, XDG_CONFIG_HOME=os.environ['FACTORY_FORGETFUL_CONFIG_DIR'])
    subprocess.run(
        [os.environ['FACTORY_FORGETFUL_EXECUTABLE'], 'call', 'create_memory', '--args',
         json.dumps({'title': 'Zero-Pi convention', 'content': 'Security auditor uses Claude.',
                     'context': 'Stage 4 E2E', 'keywords': ['auditor'], 'tags': ['factory'],
                     'importance': 8, 'project_ids': [12]}),
         '--local', '--json'],
        cwd=os.environ['FACTORY_FORGETFUL_DIR'], env=f_env, check=True, capture_output=True,
    )
    subprocess.run(
        ['hc', 'run', '--bg', '--name', 'fo-zpi', '--', launcher, 'feature-owner'],
        check=True, capture_output=True, text=True,
    )
    subprocess.run(['hc', 'wait', 'fo-zpi'], check=True, capture_output=True, text=True)
    subprocess.run(['hc', 'send', 'fo-zpi', f'REPORT_TO:{my_tid}'], check=True, capture_output=True)
    for line in sys.stdin:
        if 'FO_DONE' in line:
            break
    subprocess.run(['hc', 'kill', 'fo-zpi'], capture_output=True, check=False)
    subprocess.run(['hc', 'rm', 'fo-zpi'], capture_output=True, check=False)
    recalled = json.loads(subprocess.run(
        [os.environ['FACTORY_FORGETFUL_EXECUTABLE'], 'call', 'query_memory', '--args',
         json.dumps({'query': 'auditor', 'query_context': 'Check convention',
                     'project_ids': [12]}),
         '--local', '--json'],
        cwd=os.environ['FACTORY_FORGETFUL_DIR'], env=f_env, check=True, capture_output=True,
        text=True,
    ).stdout)
    assert recalled['total_count'] == 1, recalled
    print('ZERO_PI_FLEET_DONE', flush=True)
elif role == 'feature-owner':
    parent_tid = None
    for line in sys.stdin:
        match = re.search(r'REPORT_TO:([a-zA-Z0-9_-]+)', line)
        if match:
            parent_tid = match.group(1)
            break
    assert parent_tid
    subprocess.run(
        ['hc', 'run', '--bg', '--name', 'sec-1', '--', launcher, 'security-auditor'],
        check=True, capture_output=True, text=True,
    )
    subprocess.run(
        ['hc', 'run', '--bg', '--name', 'impl-1', '--cwd', os.environ['WORKTREE_DIR'],
         '--', launcher, 'implementation', '--auto-approve'],
        check=True, capture_output=True, text=True,
    )
    subprocess.run(['hc', 'wait', 'sec-1'], check=True, capture_output=True, text=True)
    subprocess.run(['hc', 'wait', 'impl-1'], check=True, capture_output=True, text=True)
    subprocess.run(['hc', 'send', 'sec-1', f'REPORT_TO:{my_tid}'], check=True, capture_output=True)
    subprocess.run(['hc', 'send', 'impl-1', f'REPORT_TO:{my_tid}'], check=True, capture_output=True)
    done_roles = set()
    for line in sys.stdin:
        for item in ('security-auditor', 'implementation'):
            if f'CHILD_DONE:{item}' in line:
                done_roles.add(item)
        if len(done_roles) == 2:
            break
    subprocess.run(['hc', 'kill', 'sec-1'], capture_output=True, check=False)
    subprocess.run(['hc', 'rm', 'sec-1'], capture_output=True, check=False)
    subprocess.run(['hc', 'kill', 'impl-1'], capture_output=True, check=False)
    subprocess.run(['hc', 'rm', 'impl-1'], capture_output=True, check=False)
    subprocess.run(['hc', 'send', parent_tid, 'FO_DONE'], check=True, capture_output=True)
else:
    owner_tid = None
    for line in sys.stdin:
        match = re.search(r'REPORT_TO:([a-zA-Z0-9_-]+)', line)
        if match:
            owner_tid = match.group(1)
            break
    assert owner_tid
    subprocess.run(['hc', 'send', owner_tid, f'CHILD_DONE:{role}'],
                   check=True, capture_output=True)
'''
        for cli_name in ('claude', 'codex', 'opencode'):
            _write_exe(self.bin / cli_name, fleet_driver)

        repo = self._create_git_repo()
        init = self._cli(
            'init', '--workspace', str(self.workspace), '--repo', str(repo),
            '--label', 'factory', '--runtime', 'herdr',
            '--foreman-harness', 'claude_code', '--foreman-model', 'claude-sonnet-4-5',
            '--foreman-effort', 'high',
            '--feature-owner-harness', 'codex', '--feature-owner-model', 'gpt-5.4',
            '--feature-owner-effort', 'high',
            '--implementation-harness', 'opencode',
            '--implementation-model', 'anthropic/claude-sonnet-4-5',
            '--review-harness', 'claude_code', '--review-model', 'claude-opus-4-6',
            '--review-effort', 'medium',
            '--forgetful-instance', 'local', '--forgetful-project', '12',
            '--grill-me-skill', str(self.grill_skill),
            input_text='1\ny\n',
        )
        self.assertEqual(init.returncode, 0, init.stderr)
        self.assertFalse((self.workspace / '.factory/pi-profile.json').exists())

        # Folder-only specialist with ONLY AGENTS.md and skills/audit/SKILL.md (NO agent.json)
        specialist = self.workspace / '.factory/agents/security-auditor'
        (specialist / 'skills/audit').mkdir(parents=True)
        (specialist / 'AGENTS.md').write_text(
            '# Security Auditor\n\nAudit code changes for security.\n', encoding='utf-8',
        )
        (specialist / 'skills/audit/SKILL.md').write_text(
            '---\nname: audit\ndescription: Security audit checklist.\n---\n', encoding='utf-8',
        )

        config = load_configuration(self.workspace)
        with patch.dict(os.environ, {**self.env, 'WORKTREE_DIR': str(worktree)}, clear=True):
            _, launch_env, launch = prepare_foreman_launch(config, self.workspace)
            self.assertEqual(launch['agent_type'], 'claude_code')
            self.assertNotIn('PI_CODING_AGENT_DIR', launch_env)
            launcher = launch_env['FACTORY_HERDR_LAUNCH']
            target = HerdrClient(
                self.workspace, session=self.session, hc_executable=REAL_HC, env=launch_env,
            ).run_terminal_sync(
                [launcher, 'foreman', '--root'],
                str(self.workspace / '.factory/agents/foreman'),
                env=launch_env,
                name='foreman-zpi',
                no_parent=True,
                no_notify=True,
            )
            deadline = time.monotonic() + 20.0
            screen = ''
            while time.monotonic() < deadline:
                screen = subprocess.run(
                    [REAL_HC, 'read', target.terminal_id],
                    env=self.env, capture_output=True, text=True, check=False,
                ).stdout
                if 'ZERO_PI_FLEET_DONE' in screen or 'Exited with status' in screen:
                    break
                time.sleep(0.1)
            fo_screen = subprocess.run(
                [REAL_HC, 'read', 'fo-zpi'],
                env=self.env, capture_output=True, text=True, check=False,
            ).stdout
            subprocess.run([REAL_HC, 'kill', target.terminal_id], env=self.env, check=False,
                           capture_output=True)
            subprocess.run([REAL_HC, 'rm', target.terminal_id], env=self.env, check=False,
                           capture_output=True)

        # Assert
        self.assertIn('ZERO_PI_FLEET_DONE', screen, f'foreman:\n{screen}\nfo-zpi:\n{fo_screen}')
        traces = self._traces()
        by_role = {t['role']: t for t in traces if 'role' in t}
        self.assertEqual(set(by_role), {'foreman', 'feature-owner', 'security-auditor',
                                        'implementation'})
        self.assertEqual((by_role['foreman']['harness'], by_role['foreman']['depth']),
                         ('claude', '0'))
        self.assertEqual((by_role['feature-owner']['harness'], by_role['feature-owner']['depth']),
                         ('codex', '1'))
        self.assertEqual((by_role['security-auditor']['harness'],
                          by_role['security-auditor']['depth']), ('claude', '2'))
        self.assertIn('claude-sonnet-4-5', by_role['security-auditor']['args'])
        self.assertIn(str(specialist / 'skills/audit/SKILL.md'),
                      ' '.join(by_role['security-auditor']['args']))
        self.assertEqual((by_role['implementation']['harness'],
                          by_role['implementation']['depth']), ('opencode', '2'))
        self.assertEqual(by_role['implementation']['cwd'], str(worktree))
        self.assertIn('--auto', by_role['implementation']['args'])
        self.assertNotIn('--effort', by_role['implementation']['args'])
        self.assertTrue(all(not t['has_pi_dir'] for t in traces if 'has_pi_dir' in t))


if __name__ == '__main__':
    unittest.main()
