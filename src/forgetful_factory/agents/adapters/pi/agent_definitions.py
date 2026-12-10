"""Read one normalized definition; delegation and child loading remain extension-owned."""
import contextlib
import json
import os
import re
import tomllib
from pathlib import Path

from forgetful_factory.agents.model import (
    FOREMAN_HARNESSES,
    WORKER_EFFORTS,
    validate_compaction,
)
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.validation import nonblank

RESOURCE_FLAGS = ('inherit_personal_resources', 'inherit_project_resources',
                  'include_instruction_files', 'include_home_system_prompt')
PATH_RESOURCES = ('skills', 'extensions', 'plugins')
REQUIRED_AGENT_FIELDS = {'name', 'description', 'agent_type', 'model'}
OPTIONAL_AGENT_FIELDS = {'effort', 'cwd', 'resources', 'can_delegate', 'compaction'}
LOCAL_PATH_PREFIX = re.compile(r'(?i)^(?:[a-z]+:|~)')


def relative_path(directory: Path, value: str) -> Path:
    """Lexical resolution keeps references relative to the selected file, including symlinks."""
    nonblank(value, 'agent path')
    return Path(os.path.abspath(directory / value))


def _local_selection(value: object, field: str, message: str) -> str:
    selected = nonblank(value, field)
    if LOCAL_PATH_PREFIX.match(selected):
        raise ValueError(message)
    return selected


def _validate_agent_compaction(value: dict, runtime_kind: str) -> None:
    if 'compaction' not in value:
        return
    if runtime_kind != 'herdr':
        raise ValueError('agent.compaction is supported on the herdr runtime only')
    validate_compaction(value['compaction'])


def _validate_agent(value: object, *, runtime_kind: str = 'tmux') -> dict:
    if (not isinstance(value, dict) or not REQUIRED_AGENT_FIELDS <= set(value)
            or set(value) - REQUIRED_AGENT_FIELDS - OPTIONAL_AGENT_FIELDS):
        raise ValueError('Invalid agent fields')
    for key in REQUIRED_AGENT_FIELDS:
        nonblank(value[key], f'agent.{key}')
    agent_type = value['agent_type']
    effort = value.get('effort')
    if WORKER_EFFORTS.get(agent_type) == ():
        if effort is not None:
            raise ValueError(f'Agent {agent_type} does not support effort')
    else:
        if 'effort' not in value or effort is None:
            raise ValueError('Invalid agent fields: missing effort')
        nonblank(effort, 'agent.effort')
    if 'can_delegate' in value and type(value['can_delegate']) is not bool:
        raise ValueError('agent.can_delegate must be a boolean')
    if 'cwd' in value:
        _local_selection(value['cwd'], 'agent.cwd', 'Agent cwd must select a local path')
    _validate_agent_compaction(value, runtime_kind)
    return value


def _validate_roster(path: Path, value: object, agent_type: str) -> None:
    if (not isinstance(value, dict) or set(value) - {'enabled', 'roles'}
            or type(value.get('enabled', False)) is not bool
            or not isinstance(value.get('roles', []), list)):
        raise ValueError('Expected roster enabled and reference-only roles')
    for child in value.get('roles', []):
        if not isinstance(child, dict) or set(child) != {'agent_file'}:
            raise ValueError('Child entries contain only agent_file')
        selected = _local_selection(
            child['agent_file'], 'agent_file',
            'Child agent_file must select a local file')
        if not relative_path(path.parent, selected).is_file():
            raise ValueError('Child agent_file must select an existing regular file')
    if agent_type != 'pi' and (value.get('enabled', False) or value.get('roles', [])):
        raise ValueError('Non-Pi agents require a disabled empty roster')


def _validate_resources(value: object) -> None:
    allowed = {*PATH_RESOURCES, 'packages', 'mcp_servers', *RESOURCE_FLAGS}
    if not isinstance(value, dict) or set(value) - allowed:
        raise ValueError('Invalid native resources')
    for key in (*PATH_RESOURCES, 'packages'):
        if key in value and not isinstance(value[key], list):
            raise ValueError(f'Expected resource list: {key}')
    if value.get('mcp_servers') is not None and value['mcp_servers'] != []:
        raise ValueError('Resource mcp_servers supports only null or []')
    for key in RESOURCE_FLAGS:
        if key in value and type(value[key]) is not bool:
            raise ValueError(f'Resource {key} must be a boolean')


def read_definition(path: Path, *, runtime_kind: str = 'tmux') -> dict:
    try:
        document = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(document, dict) or set(document) != {'agent', 'roster'}:
            raise ValueError('Expected exactly agent and roster')
        agent = _validate_agent(document['agent'], runtime_kind=runtime_kind)
        _validate_roster(path, document['roster'], agent['agent_type'])
        _validate_resources(agent.get('resources', {}))
        return document
    except (OSError, ValueError, TypeError, KeyError) as error:
        raise FactoryError(f'Invalid agent definition: {path}. {error}') from error


def _read_foreman_agent(path: Path, runtime_kind: str) -> dict:
    if runtime_kind != 'herdr':
        return read_definition(path, runtime_kind=runtime_kind)['agent']
    try:
        document = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise FactoryError(f'Invalid agent definition: {path}. {error}') from error
    if not isinstance(document, dict):
        raise FactoryError(f'Invalid agent definition: {path}. Expected JSON object')
    if 'agent' in document or 'roster' in document:
        return read_definition(path, runtime_kind='herdr')['agent']
    agent = dict(document)
    agent.setdefault('name', path.parent.name)
    agent.setdefault('description', 'Foreman')
    try:
        _validate_agent(agent, runtime_kind='herdr')
        _validate_resources(agent.get('resources', {}))
    except (ValueError, TypeError, KeyError) as error:
        raise FactoryError(f'Invalid agent definition: {path}. {error}') from error
    return agent


def _resolve_resource_path(base_dir: Path, key: str, value: str) -> str:
    nonblank(value, f'agent.resources.{key}')
    if value.startswith('!') or LOCAL_PATH_PREFIX.match(value):
        raise FactoryError('Foreman resources must select existing local paths.')
    selected = relative_path(base_dir, value)
    if not selected.is_file() and not selected.is_dir():
        raise FactoryError(f'Missing selected Foreman resource: {selected}')
    return str(selected)


def _resolve_foreman_resources(base_dir: Path, raw_resources: dict) -> dict:
    resources = dict(raw_resources)
    if resources.get('packages'):
        raise FactoryError('Foreman resources must select audited local paths, not packages.')
    for key in PATH_RESOURCES:
        resources[key] = [
            _resolve_resource_path(base_dir, key, value)
            for value in resources.get(key, [])
        ]
    return resources


def foreman_launch(path: Path, *, runtime_kind: str = 'tmux') -> dict:
    agent = _read_foreman_agent(path, runtime_kind)
    agent_type = agent['agent_type']
    if runtime_kind == 'herdr':
        if agent_type not in FOREMAN_HARNESSES:
            raise FactoryError(
                'The root Foreman definition on herdr must select one of: '
                + ', '.join(FOREMAN_HARNESSES)
                + f' (got {agent_type!r}).'
            )
    elif agent_type != 'pi':
        raise FactoryError('The root Foreman definition must select native Pi.')
    directory = relative_path(path.parent, agent['cwd']) if 'cwd' in agent else Path.cwd()
    if not directory.is_dir():
        raise FactoryError(f'Foreman cwd must be an existing directory: {directory}')
    resources = _resolve_foreman_resources(path.parent, agent.get('resources', {}))
    launch = {
        'cwd': str(directory),
        'model': agent['model'],
        'effort': agent.get('effort'),
        'resources': resources,
    }
    if runtime_kind == 'herdr':
        launch['agent_type'] = agent_type
    return launch


def _agent_file_harness(path: Path) -> str | None:
    try:
        if not path.is_file():
            return None
        document = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, UnicodeError, ValueError):
        return None
    if not isinstance(document, dict):
        return None
    agent = document.get('agent') if isinstance(document.get('agent'), dict) else document
    agent_type = agent.get('agent_type') if isinstance(agent, dict) else None
    if isinstance(agent_type, str) and agent_type.strip():
        return agent_type.strip()
    return None


def _configured_foreman_ref(factory_dir: Path) -> Path | None:
    toml_path = factory_dir / 'factory.toml'
    if toml_path.is_symlink() or not toml_path.is_file():
        return None
    with contextlib.suppress(OSError, UnicodeError, tomllib.TOMLDecodeError):
        raw = tomllib.loads(toml_path.read_text(encoding='utf-8'))
        foreman_ref = raw.get('foreman_agent_file') if isinstance(raw, dict) else None
        if isinstance(foreman_ref, str) and foreman_ref.strip():
            return Path(os.path.abspath(factory_dir / foreman_ref))
    return None


def _dedupe_harnesses(candidates: list[Path]) -> tuple[str, ...]:
    seen_paths: set[Path] = set()
    harnesses: list[str] = []
    for path in candidates:
        resolved = Path(os.path.abspath(path))
        if resolved in seen_paths:
            continue
        seen_paths.add(resolved)
        harness = _agent_file_harness(resolved)
        if harness and harness not in harnesses:
            harnesses.append(harness)
    return tuple(harnesses)


def configured_workspace_harnesses(
    workspace: Path,
    foreman_agent_file: str | None = None,
) -> tuple[str, ...]:
    """Return unique configured agent_type names across workspace role definitions."""
    candidates: list[Path] = []
    factory_dir = workspace / '.factory'
    if foreman_agent_file:
        candidates.append(Path(os.path.abspath(factory_dir / foreman_agent_file)))
    else:
        configured_ref = _configured_foreman_ref(factory_dir)
        if configured_ref is not None:
            candidates.append(configured_ref)
    agents_dir = factory_dir / 'agents'
    if not agents_dir.is_symlink() and agents_dir.is_dir():
        candidates.extend(sorted(agents_dir.glob('*/agent.json')))
    return _dedupe_harnesses(candidates)
