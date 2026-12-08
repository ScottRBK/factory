"""Provision native role instructions and explicit child rosters; no launch/auth wrapper."""
import json
import os
from pathlib import Path

from forgetful_factory.agents.adapters.pi.worker_profiles import WorkerProfiles
from forgetful_factory.agents.model import WORKER_EFFORTS
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resource_files import (
    check_real_path,
    check_skill_file,
    read_generated_json,
    write_definition,
    write_json,
    write_new,
)
from forgetful_factory.shared.resources import resource_root

TEMPLATES = resource_root()
ROLE_INSTRUCTIONS_FILE = 'AGENTS.md'
LOCAL_SKILLS_DIRECTORY = './skills'


def selected_resources(skills: list[str], extensions: list[str]) -> dict:
    return {'skills': skills, 'extensions': extensions, 'plugins': [], 'packages': [],
            'mcp_servers': [], 'inherit_personal_resources': False,
            'inherit_project_resources': False, 'include_instruction_files': True,
            'include_home_system_prompt': False}


def role_resources(harness: str, skills: list[str], extensions: list[str]) -> dict:
    if harness == 'pi':
        return selected_resources(skills, extensions)
    return {'skills': skills}


def _inherited_effort(harness: str, explicit_effort: str | None,
                      fallback_harness: str, fallback_effort: str | None) -> str | None:
    if WORKER_EFFORTS.get(harness) == ():
        return None
    if explicit_effort is not None:
        return explicit_effort
    if harness == fallback_harness:
        return fallback_effort
    return None


class CoordinatorProfiles:
    def __init__(self, workspace: Path, *, runtime_kind: str = 'tmux'):
        self.workers = WorkerProfiles(workspace)
        self.directory = workspace / '.factory/agents'
        self.runtime_kind = runtime_kind

    def validate_depth(self, pi_home: str | None = None) -> None:
        if self.runtime_kind == 'herdr':
            raw_depth = os.environ.get('FACTORY_AGENT_DEPTH')
            if raw_depth is not None and raw_depth.strip() != '0':
                raise FactoryError('Start Factory outside a Factory subagent; inherited '
                                   'ancestry and depth policy cannot be reset by Factory.')
            return
        if pi_home is None:
            raise FactoryError('Native Pi home is required on tmux.')
        if any(key in os.environ for key in ('PI_AGENT_SHELL_CHILD', 'PI_AGENT_SHELL_DEPTH',
                                            'PI_AGENT_SHELL_MAX_DEPTH')):
            raise FactoryError('Start Factory outside a Pi subagent; inherited ancestry and '
                               'depth policy cannot be reset by Factory.')
        path = Path(pi_home) / 'extensions/agentshell.json'
        try:
            preferences = json.loads(path.read_text()) if path.exists() else {}
            depth = preferences.get('max_sub_agent_depth', 0)
            if type(depth) is not int or depth < 1:
                raise ValueError('Insufficient depth')
        except (OSError, ValueError, AttributeError) as error:
            raise FactoryError('Native Pi max_sub_agent_depth must be at least 1 for owner '
                               'research delegation. Review extensions/agentshell.json in the '
                               'shared Pi home; Factory preserves those preferences.') from error

    def _write_role_templates(self, grill_me_skill: str | None) -> None:
        if not grill_me_skill:
            raise FactoryError('Owner setup needs an existing unchanged grill-me SKILL.md.')
        check_skill_file(Path(grill_me_skill))
        for role in ('foreman', 'feature-owner', 'research'):
            paths = (ROLE_INSTRUCTIONS_FILE,) if role == 'foreman' else (
                ROLE_INSTRUCTIONS_FILE, f'skills/{role}/SKILL.md')
            for relative in paths:
                content = (TEMPLATES / role / relative).read_text()
                content = content.replace('@GRILL_ME@', json.dumps(grill_me_skill))
                write_new(self.directory / role / relative, content)

    def _write_herdr_skills(self) -> None:
        delegation = (TEMPLATES / 'herdr/skills/herdr-delegation/SKILL.md').read_text()
        memory = (TEMPLATES / 'herdr/skills/forgetful-memory/SKILL.md').read_text()
        for role in ('foreman', 'feature-owner'):
            write_new(self.directory / role / 'skills/herdr-delegation/SKILL.md', delegation)
            write_new(self.directory / role / 'skills/forgetful-memory/SKILL.md', memory)

    def _resolve_owner_and_research_choices(
        self, choices, foreman_harness: str, foreman_effort: str | None,
    ) -> tuple[str, str | None, str | None, str, str | None, str | None]:
        owner_harness = (
            choices.feature_owner_agent_harness if self.runtime_kind == 'herdr' else 'pi'
        )
        owner_model = choices.feature_owner_agent_model or (
            choices.foreman_agent_model if owner_harness == foreman_harness else None
        )
        owner_effort = _inherited_effort(
            owner_harness, choices.feature_owner_agent_effort, foreman_harness, foreman_effort,
        )
        research_harness = choices.research_agent_harness or owner_harness
        research_model = choices.research_agent_model or owner_model
        research_effort = _inherited_effort(
            research_harness, choices.research_agent_effort, owner_harness, owner_effort,
        )
        return (
            owner_harness, owner_model, owner_effort,
            research_harness, research_model, research_effort,
        )

    def prepare(self, execution_enabled: bool, choices) -> None:
        """Write the starter tree once, descendants before their parents."""
        self.validate_guidance(execution_enabled)
        self._write_role_templates(choices.grill_me_skill)
        foreman_harness = (
            choices.foreman_agent_harness if self.runtime_kind == 'herdr' else 'pi'
        )
        foreman_effort = (
            None if WORKER_EFFORTS.get(foreman_harness) == ()
            else choices.foreman_agent_effort
        )
        (
            owner_harness, owner_model, owner_effort,
            research_harness, research_model, research_effort,
        ) = self._resolve_owner_and_research_choices(choices, foreman_harness, foreman_effort)
        if research_harness == 'claude_code':
            write_new(self.directory / 'research/CLAUDE.md', '@AGENTS.md\n')
        self._write_agent('research', research_harness, research_model, research_effort,
                          'Gather facts and return context', [],
                          role_resources(research_harness, [LOCAL_SKILLS_DIRECTORY], []))
        children = ['research']
        if execution_enabled:
            self.workers.prepare(choices, runtime_kind=self.runtime_kind)
            children.extend(('implementation', 'review'))
        if self.runtime_kind == 'herdr':
            self._write_herdr_skills()
        if owner_harness == 'claude_code':
            write_new(self.directory / 'feature-owner/CLAUDE.md', '@AGENTS.md\n')
        owner_extensions = ([] if self.runtime_kind == 'herdr'
                            else ['../../resources/agentshell/extensions/agentshell.ts'])
        self._write_agent('feature-owner', owner_harness, owner_model,
                          owner_effort, 'Plan and own a feature', children,
                          role_resources(owner_harness,
                                         [LOCAL_SKILLS_DIRECTORY, choices.grill_me_skill],
                                         owner_extensions))
        foreman_resources = self._prepare_foreman_resources(
            foreman_harness, owner_extensions,
        )
        self._write_agent('foreman', foreman_harness, choices.foreman_agent_model,
                          foreman_effort,
                          'Coordinate the factory and its feature owners', ['feature-owner'],
                          foreman_resources)
        if self.runtime_kind != 'herdr':
            self._write_foreman_memory(choices)

    def _prepare_foreman_resources(self, foreman_harness: str,
                                   owner_extensions: list[str]) -> dict:
        if foreman_harness == 'pi':
            foreman_extensions = (
                ['../../resources/hide-tools/index.ts']
                if self.runtime_kind == 'herdr'
                else [
                    *owner_extensions,
                    '../../resources/hide-tools/index.ts',
                    '../../resources/pi-forgetful/factory.ts',
                ]
            )
            return selected_resources([LOCAL_SKILLS_DIRECTORY], foreman_extensions)
        if foreman_harness == 'claude_code':
            foreman_dir = self.directory / 'foreman'
            write_new(foreman_dir / 'CLAUDE.md', '@AGENTS.md\n@APPEND_SYSTEM.md\n')
            plugin_dir = foreman_dir / 'plugin'
            check_real_path(plugin_dir)
            write_json(plugin_dir / '.claude-plugin/plugin.json', {
                'name': 'forgetful-factory-foreman',
                'version': '0.1.0',
                'description': 'Required Forgetful Factory Foreman skills',
            })
            plugin_skills = plugin_dir / 'skills'
            if not plugin_skills.exists() and not plugin_skills.is_symlink():
                plugin_skills.symlink_to('../skills')
            return {'skills': [LOCAL_SKILLS_DIRECTORY], 'plugins': ['./plugin']}
        return role_resources(foreman_harness, [LOCAL_SKILLS_DIRECTORY], [])

    def _write_foreman_memory(self, choices) -> None:
        path = self.directory / 'foreman/forgetful.json'
        value = {
            'enabled': choices.foreman_memory_enabled,
            'capture_mode': 'auto' if choices.foreman_memory_enabled else 'off',
        }
        if choices.foreman_memory_model is not None:
            value['model'] = choices.foreman_memory_model
        write_json(path, value)
        try:
            saved = read_generated_json(path)
            if json.dumps(saved, sort_keys=True) == json.dumps(value, sort_keys=True):
                return
        except (OSError, ValueError, UnicodeError):
            pass
        raise FactoryError(f'Existing Foreman memory preferences differ or are invalid: {path}. '
                           'The file is preserved. Review it and retry first setup with matching '
                           'choices, or explicitly move the conflicting file aside.')

    def _write_agent(self, name, agent_type, model, effort, description, children, resources):
        roster = ({'enabled': False, 'roles': []} if self.runtime_kind == 'herdr' else {
            'enabled': bool(children),
            'roles': [{'agent_file': f'../{child}/agent.json'} for child in children],
        })
        agent = {'name': name, 'description': description, 'agent_type': agent_type,
                 'model': model, 'effort': effort, 'cwd': '.', 'resources': resources}
        if self.runtime_kind == 'herdr' and not children:
            agent['can_delegate'] = False
        write_definition(self.directory / name / 'agent.json', {
            'agent': agent,
            'roster': roster,
        })

    def validate_guidance(self, execution_enabled: bool) -> None:
        if not execution_enabled:
            return
        obsolete = ('this slice stops at a reviewable plan',
                    'are not available in this slice',
                    'implementation/review execution, commits, pr creation',
                    'execution remain for slice 6')
        for role, names in (
                ('foreman', (ROLE_INSTRUCTIONS_FILE, 'APPEND_SYSTEM.md',
                             'skills/foreman/SKILL.md')),
                ('feature-owner', (ROLE_INSTRUCTIONS_FILE, 'skills/feature-owner/SKILL.md'))):
            for name in names:
                path = self.directory / role / name
                try:
                    content = ' '.join(path.read_text().lower().split()) if path.exists() else ''
                except (OSError, UnicodeError) as error:
                    raise FactoryError(f'Worker guidance needs manual reconciliation: {path}; '
                                       'preserved file must be readable UTF-8.') from error
                if any(phrase in content for phrase in obsolete):
                    raise FactoryError(f'Execution needs manual reconciliation of planning-only '
                                       f'guidance: {path}. Compare current Factory role templates, '
                                       'preserve team edits, then rerun init. Files are preserved.')
