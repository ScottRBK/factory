import sys
import tomllib
from collections.abc import Callable, Sequence
from functools import partial
from pathlib import Path

from forgetful_factory.agents.adapters.agentshell.foreman_runtime import factory_launcher
from forgetful_factory.agents.adapters.agentshell.owner_client import AgentShellOwner
from forgetful_factory.agents.adapters.agentshell.runtime_install import AgentShellRuntimeInstall
from forgetful_factory.agents.adapters.agentshell.terminal import AgentShellTerminal
from forgetful_factory.agents.adapters.herdr.cli_install import (
    FOREMAN_HERDR_HARNESSES,
    HarnessCliInstall,
    required_harness_executables,
)
from forgetful_factory.agents.adapters.herdr.launcher import herdr_role_launcher
from forgetful_factory.agents.adapters.herdr.owner import HerdrForemanOwner
from forgetful_factory.agents.adapters.herdr.terminal import HerdrForemanTerminal
from forgetful_factory.agents.adapters.pi.agent_definitions import configured_workspace_harnesses
from forgetful_factory.agents.adapters.pi.agent_team import PiAgentTeam
from forgetful_factory.agents.adapters.pi.runtime_install import PiInstall
from forgetful_factory.channels.adapters.discord.link import DiscordLink
from forgetful_factory.channels.adapters.terminal import TerminalChannel
from forgetful_factory.channels.model import secret_names
from forgetful_factory.cli.deadlines import DeadlinePolicy
from forgetful_factory.configuration import load_configuration
from forgetful_factory.factory.adapters.cleanup_receipts import FileCleanupReceipts
from forgetful_factory.factory.adapters.toml_configuration import TomlConfigurationStore
from forgetful_factory.factory.adapters.watch_status import ObservedTerminal, plain_watch_status
from forgetful_factory.factory.model.configuration import FactoryConfiguration
from forgetful_factory.factory.ports import ToolInstaller
from forgetful_factory.factory.services.chat_relay import CHAT_INTERVAL
from forgetful_factory.factory.services.cleanup_completed import CleanupCompleted
from forgetful_factory.factory.services.initialise_factory import InitialiseFactory, missing_tools
from forgetful_factory.factory.services.scaffold_issue import ScaffoldIssue
from forgetful_factory.factory.services.start_foreman import StartForeman
from forgetful_factory.factory.services.watch_factory import WatchFactory
from forgetful_factory.factory.services.watch_status import WatchStatus
from forgetful_factory.forge.adapters.github import GitHubForge
from forgetful_factory.planning.adapters.forgetful.connection import role_environment
from forgetful_factory.planning.adapters.forgetful.install import ForgetfulInstall
from forgetful_factory.planning.adapters.forgetful.plan_store import ForgetfulPlanStore
from forgetful_factory.planning.adapters.forgetful.setup import ForgetfulSetup
from forgetful_factory.planning.model import ForgetfulConnection
from forgetful_factory.runtime.adapters.herdr import HerdrHost, HerdrInstall
from forgetful_factory.runtime.adapters.tmux import TmuxHost, TmuxInstall
from forgetful_factory.runtime.model import RuntimeSettings, runtime_from_mapping
from forgetful_factory.runtime.ports import SessionHost
from forgetful_factory.shared.env_file import DEFAULT_ENV_FILE
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.ticketing.adapters.github import GitHubTicketing
from forgetful_factory.ticketing.ports import Ticketing
from forgetful_factory.workspace.adapters.git.repositories import GitRepositories
from forgetful_factory.workspace.adapters.git.worktrees import GitWorktrees

# Ticketing adapters by the provider name saved in factory.toml.
TICKETING = {'github': GitHubTicketing}
DEFAULT_RUNTIME = 'tmux'
RUNTIMES = {'tmux': (TmuxHost, TmuxInstall), 'herdr': (HerdrHost, HerdrInstall)}


def select_runtime(runtime: RuntimeSettings | None = None):
    """Choose the session host and tool installer for the configured runtime."""
    kind = DEFAULT_RUNTIME if runtime is None else runtime.kind
    if kind not in RUNTIMES:
        raise FactoryError(f'Unsupported runtime {kind!r}; '
                           f'supported runtimes: {", ".join(sorted(RUNTIMES))}.')
    return RUNTIMES[kind]


def loaded_runtime(workspace: Path) -> RuntimeSettings | None:
    """Return the configured runtime when factory.toml exists; fail on invalid [runtime]."""
    path = workspace / '.factory/factory.toml'
    if not path.is_file():
        return None
    try:
        raw = tomllib.loads(path.read_text(encoding='utf-8'))
    except (OSError, UnicodeError, tomllib.TOMLDecodeError) as error:
        raise FactoryError(f'Invalid configuration {path}: {error}') from error
    runtime = runtime_from_mapping(raw.get('runtime'))
    if runtime is not None:
        select_runtime(runtime)
    return runtime


def build_host(runtime: RuntimeSettings | None = None) -> SessionHost:
    """Build the configured session host."""
    host_cls, _ = select_runtime(runtime)
    if host_cls is HerdrHost:
        return HerdrHost(runtime)
    return host_cls()


def build_channel(runtime: RuntimeSettings | None = None) -> TerminalChannel:
    """People reach the Foreman in their own terminal, through the session host."""
    return TerminalChannel(build_host(runtime))


def build_owner(workspace: Path, python: str,
                deadlines: DeadlinePolicy = DeadlinePolicy(),
                runtime: RuntimeSettings | None = None) -> AgentShellOwner | HerdrForemanOwner:
    """The persistent owner that keeps the Foreman open between commands."""
    host_cls, _ = select_runtime(runtime)
    if host_cls is HerdrHost:
        return HerdrForemanOwner(workspace, python, deadlines.agentshell, host=build_host(runtime))
    return AgentShellOwner(workspace, python, deadlines.agentshell, host=build_host(runtime))


def build_tools(workspace: Path, connection: ForgetfulConnection, term_grace: float = 3,
                runtime: RuntimeSettings | None = None,
                harnesses: tuple[str | None, ...] = (),
                foreman_agent_file: str | None = None):
    """The tools Factory installs. Init offers them in this order within each group."""
    _, install_cls = select_runtime(runtime)
    if install_cls is HerdrInstall:
        explicit = tuple(harness for harness in harnesses if harness)
        active = explicit or configured_workspace_harnesses(
            workspace, foreman_agent_file=foreman_agent_file,
        )
        include_pi = (not active) or ('pi' in active)
        tools: list[ToolInstaller] = []
        if include_pi:
            tools.append(PiInstall(workspace, term_grace))
        tools.extend((
            install_cls(workspace, term_grace),
            ForgetfulInstall(workspace, connection, term_grace),
        ))
        if required_harness_executables(active):
            tools.append(HarnessCliInstall(workspace, active))
        return tuple(tools)
    return (PiInstall(workspace, term_grace), install_cls(workspace, term_grace),
            ForgetfulInstall(workspace, connection, term_grace),
            AgentShellRuntimeInstall(workspace, term_grace))


def build_team(workspace: Path, term_grace: float = 3,
               runtime: RuntimeSettings | None = None,
               foreman_agent_file: str | None = None) -> PiAgentTeam:
    host_cls, _ = select_runtime(runtime)
    runtime_kind = 'herdr' if host_cls is HerdrHost else 'tmux'
    return PiAgentTeam(workspace, term_grace,
                       role_environment=partial(role_environment, workspace,
                                                hidden=secret_names(None)),
                       missing_tools=lambda connection: missing_tools(
                           build_tools(workspace, connection, term_grace, runtime=runtime,
                                       foreman_agent_file=foreman_agent_file)),
                       runtime_kind=runtime_kind)


def build_initialiser(workspace: Path, deadlines: DeadlinePolicy = DeadlinePolicy(),
                      runtime: RuntimeSettings | None = None,
                      harnesses: tuple[str | None, ...] | Callable[[], tuple[str | None, ...]] = ()
                      ) -> InitialiseFactory:
    term_grace = deadlines.owned_process_term_grace

    def tools(connection: ForgetfulConnection) -> Sequence[ToolInstaller]:
        selected = harnesses() if callable(harnesses) else harnesses
        return build_tools(workspace, connection, term_grace=term_grace,
                           runtime=runtime, harnesses=selected)

    return InitialiseFactory(GitHubTicketing(deadlines.external_command),
                             TomlConfigurationStore(workspace),
                             GitRepositories(deadlines.external_command), GitHubForge(),
                             build_team(workspace, term_grace, runtime=runtime),
                             ForgetfulSetup(workspace, term_grace),
                             tools)


def select_ticketing(config: FactoryConfiguration, command_timeout: float) -> Ticketing:
    """Choose the ticketing adapter for the configured sources, and check every source."""
    adapters = {}
    # One repository at a time, provider then source, so the first fault is the one reported.
    for repository in config.repository:
        provider = repository.work_source.provider
        if provider not in TICKETING:
            raise FactoryError(f'Unsupported work-tracking provider {provider!r}; '
                               f'watch supports {", ".join(sorted(TICKETING))} only.')
        if provider not in adapters:
            adapters[provider] = TICKETING[provider](command_timeout)
        adapters[provider].validate_source(repository.work_source)
    if len(adapters) != 1:
        raise FactoryError('All repositories must use the same work-tracking provider.')
    return next(iter(adapters.values()))


def _warn(message: str) -> None:
    print(f'Warning: {message}', file=sys.stderr, flush=True)


def build_chat(config: FactoryConfiguration,
               warn: Callable[[str], None] = _warn) -> DiscordLink | None:
    """The chat room linked to the Foreman, when the settings name one."""
    if config.discord is None:
        return None
    explicit = config.env_file is not None
    env_file = Path(config.env_file) if explicit else DEFAULT_ENV_FILE.expanduser()
    return DiscordLink(config.discord, env_file, explicit_env_file=explicit, warn=warn)


def build_watcher(python: str, config: FactoryConfiguration, workspace: Path,
                  terminal=None, deadlines: DeadlinePolicy = DeadlinePolicy(),
                  observation=None, warn: Callable[[str], None] = _warn,
                  chat_interval: float = CHAT_INTERVAL,
                  pi_output: Callable[[str], None] | None = None) -> WatchFactory:
    ticketing = select_ticketing(config, deadlines.external_command)
    if config.forgetful is None:
        raise FactoryError('Shared Forgetful settings are missing; run init in a fresh factory. '
                           'Migration of old testing factories is not supported.')
    ticketing.check_ready()
    profile, environment, launch = prepare_foreman_launch(
        config, workspace, term_grace=deadlines.owned_process_term_grace)
    notice = profile.managed_memory_notice()
    if notice is not None:
        print(notice, flush=True)
    chat = None
    if terminal is None:
        chat = build_chat(config, warn)
    elif config.discord is not None:
        warn('Discord works with plain watch only; this managed watcher does not use [discord].')
    if terminal is None:
        if select_runtime(config.runtime)[0] is HerdrHost:
            if chat is not None and launch.get('agent_type') not in FOREMAN_HERDR_HARNESSES:
                raise FactoryError(
                    'Discord relay requires a Foreman harness that emits structured replies ('
                    + ', '.join(FOREMAN_HERDR_HARNESSES) + ').'
                )
            terminal = HerdrForemanTerminal(
                workspace, python, environment, **launch, deadlines=deadlines.agentshell,
                host=build_host(config.runtime), channel=build_channel(config.runtime),
                replies=chat is not None, output=pi_output)
        else:
            terminal = AgentShellTerminal(
                python, environment, **launch, deadlines=deadlines.agentshell,
                host=build_host(config.runtime), channel=build_channel(config.runtime),
                replies=chat is not None, output=pi_output)
    if observation is not None:
        terminal = ObservedTerminal(terminal, observation)
    planning = ForgetfulPlanStore(workspace, config.forgetful,
                                 execution_enabled=config.execution_enabled,
                                 term_grace=deadlines.owned_process_term_grace)
    worktrees = GitWorktrees(deadlines.external_command)
    scaffold = ScaffoldIssue(planning, worktrees, workspace, config,
                             GitRepositories(deadlines.external_command), GitHubForge(),
                             ticketing)
    return WatchFactory(ticketing, terminal, scaffold,
                        CleanupCompleted(scaffold.records, scaffold.worktrees,
                                         FileCleanupReceipts(workspace), ticketing), chat,
                        chat_interval)


def prepare_foreman_launch(config: FactoryConfiguration, workspace: Path, *, complete=True,
                           term_grace: float = 3):
    profile = build_team(
        workspace, term_grace, runtime=config.runtime,
        foreman_agent_file=config.foreman_agent_file,
    )
    if config.forgetful is None:
        raise FactoryError('Shared Forgetful settings are missing; complete first setup.')
    if complete:
        profile.validate_completion()
    launch = profile.selected_launch(config.foreman_agent_file, config.forgetful)
    # Agents never receive a chat token.
    hidden = secret_names(config.discord)
    pi_home = profile.optional_shared_profile(foreman_agent_file=config.foreman_agent_file)
    environment = role_environment(workspace, config.forgetful, pi_home, hidden=hidden)
    # One path, so the Foreman can quote it; it runs this Factory on any machine.
    environment['FACTORY_COMMAND'] = str(factory_launcher(workspace, sys.executable))
    environment['FACTORY_WORKSPACE'] = str(workspace)
    environment['FACTORY_FOREMAN_AGENT_FILE'] = str(
        Path(config.foreman_agent_file).absolute())
    if select_runtime(config.runtime)[0] is HerdrHost:
        environment['FACTORY_HERDR_LAUNCH'] = str(herdr_role_launcher(workspace, sys.executable))
        environment['FACTORY_HIDDEN_ENV'] = ','.join(hidden)
    else:
        environment['PI_AGENTSHELL_ROSTER_FILE'] = config.foreman_agent_file
    return profile, environment, launch


def build_watch_status(workspace: Path, python: str,
                       deadlines: DeadlinePolicy = DeadlinePolicy(),
                       runtime: RuntimeSettings | None = None) -> WatchStatus:
    if runtime is not None:
        selected = runtime
    else:
        try:
            selected = loaded_runtime(workspace)
        except FactoryError:
            selected = None
    return WatchStatus(partial(plain_watch_status, workspace),
                       build_owner(workspace, python, deadlines, runtime=selected),
                       TomlConfigurationStore(workspace),
                       build_team(workspace, runtime=selected))


def build_start_foreman(workspace: Path, python: str,
                        deadlines: DeadlinePolicy = DeadlinePolicy(),
                        runtime: RuntimeSettings | None = None) -> StartForeman:
    selected = runtime if runtime is not None else loaded_runtime(workspace)

    def prepare():
        config = load_configuration(workspace)
        team, environment, launch = prepare_foreman_launch(
            config, workspace, term_grace=deadlines.owned_process_term_grace)
        return team.managed_memory_notice(), environment, launch

    # The lease needs fcntl; import it only for the commands that take it.
    from forgetful_factory.factory.adapters.watch_lease import WorkspaceWatchLease

    return StartForeman(WorkspaceWatchLease(workspace),
                        build_owner(workspace, python, deadlines, runtime=selected),
                        build_channel(selected), prepare)
