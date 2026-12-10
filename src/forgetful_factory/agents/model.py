"""The agent team: starter choices, AgentShell lifecycle deadlines and lifecycle reports."""
from dataclasses import dataclass, fields

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.validation import nonblank, positive_duration

MAX_COMPACTION_TOKENS = 9_007_199_254_740_991


@dataclass(frozen=True)
class CompactionSettings:
    """Per-agent context compaction settings stored in `agent.json`."""

    max_tokens: int | None = None


def validate_compaction(value: object) -> CompactionSettings:
    """Validate an agent `compaction` object from `agent.json`."""
    if not isinstance(value, dict):
        raise ValueError('agent.compaction must be an object')
    unknown = set(value) - {'max_tokens'}
    if unknown:
        raise ValueError('Unknown agent.compaction field(s): ' + ', '.join(sorted(unknown)))
    if 'max_tokens' not in value:
        return CompactionSettings()
    max_tokens = value['max_tokens']
    if type(max_tokens) is not int or max_tokens <= 0 or max_tokens > MAX_COMPACTION_TOKENS:
        raise ValueError(
            f'agent.compaction.max_tokens must be an integer between 1 and {MAX_COMPACTION_TOKENS}'
        )
    return CompactionSettings(max_tokens=max_tokens)


@dataclass(frozen=True)
class ForemanReply:
    """What the Foreman said at the end of a turn: its text after the last tool call."""

    text: str
    error: str | None = None


@dataclass(frozen=True)
class InitialAgentChoices:
    foreman_agent_model: str
    foreman_agent_effort: str | None = None
    foreman_memory_enabled: bool = False
    foreman_memory_model: str | None = None
    feature_owner_agent_model: str | None = None
    feature_owner_agent_effort: str | None = None
    feature_owner_agent_harness: str = 'pi'
    grill_me_skill: str | None = None
    implementation_agent_model: str | None = None
    implementation_agent_harness: str | None = None
    implementation_agent_effort: str | None = None
    review_agent_model: str | None = None
    review_agent_harness: str | None = None
    review_agent_effort: str | None = None
    tdd_skill: str | None = None
    implementation_skills: tuple[str, ...] = ()
    review_skills: tuple[str, ...] = ()
    research_agent_model: str | None = None
    research_agent_harness: str | None = None
    research_agent_effort: str | None = None
    foreman_agent_harness: str = 'pi'

    @property
    def execution_enabled(self) -> bool:
        return self.implementation_agent_model is not None


WORKER_FIELDS = ('implementation_agent_model', 'implementation_agent_harness',
                 'implementation_agent_effort', 'review_agent_model', 'review_agent_harness',
                 'review_agent_effort')
RESEARCH_FIELDS = ('research_agent_model', 'research_agent_harness', 'research_agent_effort')
WORKER_EFFORTS = {
    'pi': ('off', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'),
    'codex': ('none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max', 'ultra', 'persistent'),
    'claude_code': ('low', 'medium', 'high', 'xhigh', 'max'),
    'antigravity': ('low', 'medium', 'high', 'xhigh', 'max'),
    'opencode': (),
}
FOREMAN_HARNESSES = ('pi', 'claude_code', 'codex', 'opencode', 'antigravity')
WORKER_HARNESSES = ('pi', 'claude_code', 'codex', 'opencode', 'antigravity')
# AgentShell AgentType values; a test keeps this list in step with the installed version.
# Launch support alone does not imply skill support.
DOWNSTREAM_APPS = ('pi', 'codex', 'claude_code', 'antigravity', 'opencode',
                   'copilot_cli', 'cursor', 'grok')


def validate_role_app(harness: str, role: str) -> None:
    if harness not in DOWNSTREAM_APPS:
        raise FactoryError(f'{role} harness must be one of: ' + ', '.join(DOWNSTREAM_APPS))
    if harness in ('opencode', 'cursor'):
        raise FactoryError(f'{role}: AgentShell supports {harness}, but the bundled roster '
                           'requires effort and this app needs optional effort. Upstream roster '
                           'support is required; Factory will not invent an effort value. '
                           'Native selected skills also require validation before use.')
    if harness in ('copilot_cli', 'grok'):
        raise FactoryError(f'{role}: AgentShell supports {harness} launches but not native '
                           'selected skills for this role. Upstream adapter support is required. '
                           'Existing Codex/Claude/Antigravity worker prompt compatibility is '
                           'unchanged.')
    if role == 'research' and harness != 'pi':
        raise FactoryError('research: setup writes research as a Pi agent with Pi-only '
                           f'settings, so choose pi. To run research with {harness}, edit its '
                           'agent.json: set agent_type and keep only resources.skills.')


def _validate_native_selector(value: str, label: str) -> str:
    selected = nonblank(value, label)
    if selected.startswith('-') or any(ord(c) < 32 or ord(c) == 127 for c in selected):
        raise FactoryError(f'{label} must be a native selector without control characters.')
    return selected


def _validate_role_effort(harness: str, effort: str | None, role: str) -> None:
    allowed = WORKER_EFFORTS[harness]
    if not allowed:
        if effort is not None:
            raise FactoryError(f'{role} effort is unsupported for {harness}.')
        return
    if effort is None or effort not in allowed:
        raise FactoryError(f'{role} effort for {harness} must be one of: ' + ', '.join(allowed))


def _validate_single_worker(configuration: InitialAgentChoices, role: str, *,
                            allow_effortless: bool) -> None:
    harness = getattr(configuration, f'{role}_agent_harness')
    model = getattr(configuration, f'{role}_agent_model')
    effort = getattr(configuration, f'{role}_agent_effort')
    if harness is None or model is None or (not allow_effortless and effort is None):
        raise FactoryError('Incomplete worker setup: configure both workers '
                           'model/harness/effort, or omit all worker settings for planning '
                           'only.')
    nonblank(harness, f'{role}_agent_harness')
    if not allow_effortless or harness not in WORKER_HARNESSES:
        validate_role_app(harness, role)
    _validate_role_effort(harness, effort, role)
    _validate_native_selector(model, f'{role} model')


def validate_workers(configuration: InitialAgentChoices, *,
                     allow_effortless: bool = False) -> None:
    values = [getattr(configuration, field) for field in WORKER_FIELDS]
    if not any(value is not None for value in values) and not (
            configuration.tdd_skill is not None or configuration.implementation_skills
            or configuration.review_skills):
        return
    if not allow_effortless and any(value is None for value in values):
        raise FactoryError('Incomplete worker setup: configure both workers model/harness/effort, '
                           'or omit all worker settings for planning only.')
    if configuration.tdd_skill is not None:
        nonblank(configuration.tdd_skill, 'tdd_skill')
    for role in ('implementation', 'review'):
        _validate_single_worker(configuration, role, allow_effortless=allow_effortless)


def skill_paths(data: dict, field: str) -> tuple[str, ...]:
    paths = data.get(field, [])
    if not isinstance(paths, list):
        raise FactoryError(f'{field} must be a list of local skill paths.')
    return tuple(nonblank(path, field) for path in paths)


def _validate_foreman_memory(configuration: InitialAgentChoices) -> None:
    if configuration.foreman_memory_enabled and configuration.foreman_memory_model is None:
        raise FactoryError('Foreman automatic recall and capture requires a memory model.')
    if configuration.foreman_memory_model is not None:
        model = nonblank(configuration.foreman_memory_model, 'foreman_memory_model')
        if model.startswith('-') or any(ord(char) < 32 or ord(char) == 127 for char in model):
            raise FactoryError('Foreman memory model must be an exact native selector without '
                               'control characters.')


def _validate_non_pi_research(configuration: InitialAgentChoices, owner_harness: str,
                              effective_owner_effort: str | None) -> None:
    research = [getattr(configuration, field) for field in RESEARCH_FIELDS]
    if not any(value is not None for value in research):
        return
    research_harness = configuration.research_agent_harness or owner_harness
    nonblank(research_harness, 'research_agent_harness')
    if research_harness not in WORKER_HARNESSES:
        raise FactoryError('research harness must be one of: ' + ', '.join(WORKER_HARNESSES))
    if configuration.research_agent_model is not None:
        _validate_native_selector(configuration.research_agent_model, 'research model')
    elif research_harness != owner_harness:
        raise FactoryError('research requires an explicit model when research harness '
                           'differs from feature-owner.')
    effective_effort = configuration.research_agent_effort
    if (effective_effort is None and research_harness == owner_harness
            and WORKER_EFFORTS[research_harness]):
        effective_effort = effective_owner_effort
    _validate_role_effort(research_harness, effective_effort, 'research')


def _validate_non_pi_owners(configuration: InitialAgentChoices) -> None:
    validate_workers(configuration, allow_effortless=True)
    _validate_foreman_memory(configuration)
    foreman_harness = nonblank(configuration.foreman_agent_harness, 'foreman_agent_harness')
    if foreman_harness not in FOREMAN_HARNESSES:
        raise FactoryError(
            'Foreman harness must be one of: ' + ', '.join(FOREMAN_HARNESSES)
        )
    _validate_native_selector(configuration.foreman_agent_model, 'Foreman model')
    _validate_role_effort(foreman_harness, configuration.foreman_agent_effort, 'Foreman')

    owner_harness = nonblank(configuration.feature_owner_agent_harness,
                             'feature_owner_agent_harness')
    if owner_harness not in WORKER_HARNESSES:
        raise FactoryError('feature-owner harness must be one of: ' + ', '.join(WORKER_HARNESSES))
    if configuration.feature_owner_agent_model is not None:
        _validate_native_selector(configuration.feature_owner_agent_model, 'feature-owner model')
    elif owner_harness != foreman_harness:
        raise FactoryError(
            'feature-owner requires an explicit model when its harness differs from Foreman.'
        )
    effective_owner_effort = configuration.feature_owner_agent_effort
    if (effective_owner_effort is None and owner_harness == foreman_harness
            and WORKER_EFFORTS[owner_harness]):
        effective_owner_effort = configuration.foreman_agent_effort
    _validate_role_effort(owner_harness, effective_owner_effort, 'feature-owner')
    _validate_non_pi_research(configuration, owner_harness, effective_owner_effort)


def validate_initial_agents(configuration: InitialAgentChoices, *,
                            allow_non_pi_owners: bool = False) -> None:
    if allow_non_pi_owners:
        _validate_non_pi_owners(configuration)
        return
    if configuration.foreman_agent_harness != 'pi':
        raise FactoryError('The Foreman harness must be pi.')
    validate_workers(configuration)
    _validate_foreman_memory(configuration)
    research = [getattr(configuration, field) for field in RESEARCH_FIELDS]
    if any(value is not None for value in research):
        for field in RESEARCH_FIELDS:
            nonblank(getattr(configuration, field), field)
        validate_role_app(configuration.research_agent_harness, 'research')
        if configuration.research_agent_effort not in WORKER_EFFORTS['pi']:
            raise FactoryError('Research effort for pi must be one of: '
                               + ', '.join(WORKER_EFFORTS['pi']))
    nonblank(configuration.foreman_agent_model, 'foreman_agent_model')
    nonblank(configuration.foreman_agent_effort, 'foreman_agent_effort')
    efforts = ('off', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max')
    for effort in (configuration.foreman_agent_effort, configuration.feature_owner_agent_effort):
        if effort is not None and effort not in efforts:
            raise FactoryError('Pi effort must be one of: ' + ', '.join(efforts))
    if configuration.feature_owner_agent_harness != 'pi':
        raise FactoryError('The feature-owner harness must be pi for native session tracking.')
    if configuration.feature_owner_agent_model is not None:
        nonblank(configuration.feature_owner_agent_model, 'feature_owner_agent_model')


@dataclass(frozen=True)
class AgentShellLifecycleDeadlines:
    controller_ready: float = 30
    controller_send: float = 10
    controller_close: float = 8
    parent_ready: float = 35
    owner_watcher_start: float = 30
    owner_watcher_stop: float = 5
    owner_ready: float = 35
    owner_controller_close: float = 20
    owner_pre_adoption_cleanup: float = 45

    def __post_init__(self) -> None:
        for item in fields(self):
            positive_duration(item.name, getattr(self, item.name))


def unknown_status(source: str = 'none', observation: str = 'unavailable') -> dict:
    """A lifecycle report that observed nothing.

    The plain watcher and the Foreman owner report in this shape; watch status combines them.
    """
    return {'source': source, 'observation': observation, 'process': 'unknown', 'phase': 'unknown',
            'foreman': 'unknown', 'watcher': 'unknown', 'target': None, 'health': 'not_checked',
            'evidence': 'not_observed'}
