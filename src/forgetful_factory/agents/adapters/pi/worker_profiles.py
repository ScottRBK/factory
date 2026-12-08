"""Provision worker definitions; Factory never launches workers."""
from pathlib import Path

from forgetful_factory.agents.model import InitialAgentChoices
from forgetful_factory.shared.resource_files import (
    check_skill_file,
    write_definition,
    write_new,
)
from forgetful_factory.shared.resources import resource_root

TEMPLATES = resource_root()
WORKERS = ('implementation', 'review')


class WorkerProfiles:
    def __init__(self, workspace: Path):
        self.directory = workspace / '.factory/agents'

    def prepare(self, choices: InitialAgentChoices, *, runtime_kind: str = 'tmux') -> None:
        for role in WORKERS:
            directory = self.directory / role
            skills = list(getattr(choices, f'{role}_skills'))
            if role == 'implementation' and choices.tdd_skill:
                skills.insert(0, choices.tdd_skill)
            for value in skills:
                check_skill_file(Path(value))
            relative = f'skills/{role}/SKILL.md'
            write_new(directory / relative, (TEMPLATES / role / relative).read_text())
            resources = {'skills': ['./skills', *skills]}
            harness = getattr(choices, f'{role}_agent_harness')
            if harness == 'pi':
                resources.update(extensions=[], plugins=[], packages=[], mcp_servers=[],
                                 inherit_personal_resources=False, inherit_project_resources=False,
                                 include_instruction_files=True, include_home_system_prompt=False)
            agent = {
                'name': role, 'description': f'{role.capitalize()} assigned tasks',
                'agent_type': harness, 'model': getattr(choices, f'{role}_agent_model'),
                'effort': getattr(choices, f'{role}_agent_effort'),
                'resources': resources,
            }
            if runtime_kind == 'herdr':
                agent['can_delegate'] = False
            write_definition(directory / 'agent.json', {
                'agent': agent,
                'roster': {'enabled': False, 'roles': []},
            })
