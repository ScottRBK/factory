# Mermaid class diagrams

Declared types and signatures; unknown types are `unknown`. Receivers are omitted.
Fields are associations, not lifetime ownership. Calls are static heuristic estimates.
Members and connections within each view are uncapped.
Parallel arrows are summarized.
Cross-diagram relationships are retained in the complete relationship list.

Included: 146 boxes. Calls without in-scope endpoints: 0.

## Test filtering

Mode: exclude.
Saved detector version: 2.
Test paths: `tests`.
Keep paths: none.
Calls removed by test filtering: 6104. Type relationships removed: 126.

- `tests/agentshell_support.py`: 2 source occurrences (test-path).
- `tests/check_package.py`: 2 source occurrences (test-path).
- `tests/contracts/agents.py`: 15 source occurrences (test-path).
- `tests/contracts/channels.py`: 16 source occurrences (test-path).
- `tests/contracts/factory.py`: 5 source occurrences (test-path).
- `tests/contracts/forge.py`: 12 source occurrences (test-path).
- `tests/contracts/planning.py`: 16 source occurrences (test-path).
- `tests/contracts/runtime.py`: 6 source occurrences (test-path).
- `tests/contracts/ticketing.py`: 31 source occurrences (test-path).
- `tests/contracts/tools.py`: 7 source occurrences (test-path).
- `tests/deadline_support.py`: 2 source occurrences (test-path).
- `tests/fake_discord.py`: 50 source occurrences (test-path).
- `tests/fixtures/previous-pi-forgetful-factory.ts`: 18 source occurrences (test-path).
- `tests/lifecycle_support.py`: 21 source occurrences (test-path).
- `tests/poll_support.py`: 9 source occurrences (test-path).
- `tests/profile_support.py`: 4 source occurrences (test-path).
- `tests/smoke_foreman.py`: 14 source occurrences (test-path).
- `tests/test_agent_definitions.py`: 21 source occurrences (test-path).
- `tests/test_agent_team_contract.py`: 5 source occurrences (test-path).
- `tests/test_agreement_contract.py`: 4 source occurrences (test-path).
- `tests/test_architecture.py`: 35 source occurrences (test-path).
- `tests/test_assisted_lifecycle.py`: 16 source occurrences (test-path).
- `tests/test_assisted_review_fixes.py`: 20 source occurrences (test-path).
- `tests/test_assisted_setup.py`: 14 source occurrences (test-path).
- `tests/test_auth_notice.py`: 16 source occurrences (test-path).
- `tests/test_channel_contract.py`: 3 source occurrences (test-path).
- `tests/test_chat_relay.py`: 47 source occurrences (test-path).
- `tests/test_cleanup_boundaries.py`: 19 source occurrences (test-path).
- `tests/test_cleanup_damaged_reference.py`: 5 source occurrences (test-path).
- `tests/test_cleanup_performance.py`: 28 source occurrences (test-path).
- `tests/test_cleanup_receipts.py`: 30 source occurrences (test-path).
- `tests/test_cleanup_recovery.py`: 12 source occurrences (test-path).
- `tests/test_cleanup_review.py`: 25 source occurrences (test-path).
- `tests/test_cleanup_scheduling.py`: 5 source occurrences (test-path).
- `tests/test_completed_cleanup.py`: 30 source occurrences (test-path).
- `tests/test_completed_cleanup_recovery.py`: 28 source occurrences (test-path).
- `tests/test_configuration.py`: 31 source occurrences (test-path).
- `tests/test_controller_replies.py`: 17 source occurrences (test-path).
- `tests/test_definition_of_done.py`: 12 source occurrences (test-path).
- `tests/test_definition_of_done_lifecycle.py`: 3 source occurrences (test-path).
- `tests/test_definition_of_done_watch.py`: 2 source occurrences (test-path).
- `tests/test_discord_api.py`: 6 source occurrences (test-path).
- `tests/test_discord_link.py`: 25 source occurrences (test-path).
- `tests/test_discord_relay.py`: 31 source occurrences (test-path).
- `tests/test_discord_watch.py`: 20 source occurrences (test-path).
- `tests/test_env_file.py`: 11 source occurrences (test-path).
- `tests/test_factory_launcher.py`: 10 source occurrences (test-path).
- `tests/test_factory_maintenance.py`: 9 source occurrences (test-path).
- `tests/test_foreman_issue_intake.py`: 4 source occurrences (test-path).
- `tests/test_foreman_memory_setup.py`: 21 source occurrences (test-path).
- `tests/test_foreman_setup_repair.py`: 31 source occurrences (test-path).
- `tests/test_forge_contract.py`: 12 source occurrences (test-path).
- `tests/test_github_issue_changes.py`: 4 source occurrences (test-path).
- `tests/test_init.py`: 47 source occurrences (test-path).
- `tests/test_init_launch.py`: 13 source occurrences (test-path).
- `tests/test_init_sources.py`: 2 source occurrences (test-path).
- `tests/test_installer_onboarding.py`: 20 source occurrences (test-path).
- `tests/test_local_skills.py`: 21 source occurrences (test-path).
- `tests/test_managed_watcher_alerts.py`: 10 source occurrences (test-path).
- `tests/test_native_assisted_reload.py`: 3 source occurrences (test-path).
- `tests/test_native_roles.py`: 15 source occurrences (test-path).
- `tests/test_native_workers.py`: 2 source occurrences (test-path).
- `tests/test_normalized_lifecycle.py`: 14 source occurrences (test-path).
- `tests/test_operator_transcripts.py`: 30 source occurrences (test-path).
- `tests/test_owner_profiles.py`: 10 source occurrences (test-path).
- `tests/test_owner_startup.py`: 22 source occurrences (test-path).
- `tests/test_persistent_foreman_contract.py`: 7 source occurrences (test-path).
- `tests/test_pi_runtime_install.py`: 4 source occurrences (test-path).
- `tests/test_planning_adapter.py`: 18 source occurrences (test-path).
- `tests/test_planning_contract.py`: 12 source occurrences (test-path).
- `tests/test_planning_setup.py`: 12 source occurrences (test-path).
- `tests/test_planning_watch.py`: 31 source occurrences (test-path).
- `tests/test_profile_recovery.py`: 32 source occurrences (test-path).
- `tests/test_profiles.py`: 34 source occurrences (test-path).
- `tests/test_project_onboarding.py`: 17 source occurrences (test-path).
- `tests/test_research_configuration.py`: 9 source occurrences (test-path).
- `tests/test_resource_update.py`: 18 source occurrences (test-path).
- `tests/test_review_regressions.py`: 54 source occurrences (test-path).
- `tests/test_runtime_host.py`: 14 source occurrences (test-path).
- `tests/test_saved_data.py`: 14 source occurrences (test-path).
- `tests/test_second_provider.py`: 8 source occurrences (test-path).
- `tests/test_setup_completion.py`: 29 source occurrences (test-path).
- `tests/test_shared_pi.py`: 24 source occurrences (test-path).
- `tests/test_ticketing.py`: 29 source occurrences (test-path).
- `tests/test_ticketing_contract.py`: 18 source occurrences (test-path).
- `tests/test_tool_installer_contract.py`: 24 source occurrences (test-path).
- `tests/test_watch.py`: 63 source occurrences (test-path).
- `tests/test_watch_issue_changes.py`: 3 source occurrences (test-path).
- `tests/test_watch_lock.py`: 6 source occurrences (test-path).
- `tests/test_watch_log.py`: 9 source occurrences (test-path).
- `tests/test_watch_status.py`: 22 source occurrences (test-path).
- `tests/test_watch_status_review.py`: 35 source occurrences (test-path).
- `tests/test_watch_stop.py`: 10 source occurrences (test-path).
- `tests/test_watcher_alerts.py`: 68 source occurrences (test-path).
- `tests/test_watcher_cancellation.py`: 5 source occurrences (test-path).
- `tests/test_watcher_followup.py`: 35 source occurrences (test-path).
- `tests/test_watcher_guidance.py`: 2 source occurrences (test-path).
- `tests/test_worker_configuration.py`: 23 source occurrences (test-path).
- `tests/test_worker_profiles.py`: 3 source occurrences (test-path).
- `tests/test_worker_setup.py`: 15 source occurrences (test-path).
- `tests/test_worker_watch_permissions.py`: 6 source occurrences (test-path).
- `tests/worker_support.py`: 2 source occurrences (test-path).

## Diagram 1

```mermaid
classDiagram
    direction TB
    class c0000["BorrowedForemanTerminal"] {
        <<class>>
        -__init__(descriptor: int) unknown
        +connection: unknown
        +reader: unknown
        +startup_hint() str
        -_request(value: dict) None
        +start() None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0001["CopiedStderr"] {
        <<class>>
        -__init__(stream: unknown, descriptor: int) unknown
        +stream: unknown
        +copy: Type1
        +lock: unknown
        +write(text: str) int
        +flush() None
        -__getattr__(name: unknown) unknown
    }
    class c0002["SessionState"] {
        <<class>>
        +host: object
        +session: Type2
        +worker: Type1
        +worker_error: Type3
        +cleanup_known: bool
    }
    class c0003["_UncachedLoader"] {
        <<class>>
        +set_data(path: unknown, data: unknown, _mode: unknown) unknown
    }
    class c0004["src/forgetful_factory/agents/adapters/agentshell/controller.py"] {
        <<module>>
        +ready(session: unknown) None
        +forward_replies(session: unknown, reply: unknown) None
        +interact(Signature1)
        +become_ready(session: unknown, name: unknown, deadlines: unknown) None
        +send_line(Signature2)
        +worker_exited(descriptor: unknown) None
        +resume_exit_observation(session: unknown) int
        +runtime() unknown
        +load_host(kind: str) unknown
        +validate_launch_config(config: unknown) None
        +build_shell(config: unknown) unknown
        +open_session(Signature3)
        +capture_worker(state: unknown, reply: unknown) None
        +replace_failed_exit_task(Signature4)
        +cancel_tasks(tasks: unknown) None
        +supervise_session(Signature5)
        +close_session(state: unknown, config: unknown, reply: unknown) None
        +serve(reader: unknown, config: unknown, reply: unknown, opened: unknown) None
        +control(reply: unknown) None
        +main(reply: unknown) int
        +reply(value: unknown) unknown
    }
    class c0005["src/forgetful_factory/agents/adapters/agentshell/foreman_runtime.py"] {
        <<module>>
        +runtime_directory(workspace: Path, create: bool) Path
        +factory_launcher(workspace: Path, python: str) Path
    }
    class c0006["src/forgetful_factory/agents/adapters/agentshell/model_catalog.py"] {
        <<module>>
        +main() None
    }
    class c0007["ForemanOwner"] {
        <<class>>
        -__init__(workspace: Path, python: str, directory: Path) unknown
        +workspace: unknown
        +python: unknown
        +directory: unknown
        +state: unknown
        +controller: unknown
        +ready: unknown
        +stopped: unknown
        +watcher: unknown
        +watcher_done: unknown
        +watcher_ready: unknown
        +channel: unknown
        +delivery: unknown
        +sent: unknown
        +delivery_error: unknown
        +spawned: unknown
        +deadlines: unknown
        +save() unknown
        -_validate_readiness(value: unknown) None
        -_reject_controller_event(error: unknown) None
        +state#91;#39;foreman#39;#93;: unknown
        +state#91;#39;warning#39;#93;: unknown
        -_apply_controller_problem(value: unknown) None
        -_apply_controller_event(value: unknown) None
        +state#91;#39;target#39;#93;: unknown
        -_finish_observation() None
        +observe() unknown
        -_relay_request(value: unknown) None
        +state#91;#39;watcher#39;#93;: unknown
        +relay(reader: unknown, writer: unknown) unknown
        +reap_watcher(child: unknown, relay: unknown) unknown
        +start_watcher(value: unknown) unknown
        +stop_watcher() unknown
        +control(reader: unknown, writer: unknown) unknown
        -_start_controller(reader: unknown) unknown
        -_await_readiness(disconnected: unknown) None
        -_complete_handover(writer: unknown, disconnected: unknown) None
        -_close_controller(observer: unknown) None
        -_remove_control_socket(Signature6)
        -_cleanup(Signature7)
        +run(handover: unknown, endpoint: unknown) unknown
    }
    class c0008["src/forgetful_factory/agents/adapters/agentshell/owner.py"] {
        <<module>>
        -_validate_target(target: unknown) None
        -_controller_event(line: bytes) dict
        -_watcher_request(line: bytes) dict
        -_acquire_owner_lock(directory: Path, workspace: Path) int
        -_prepare_owner_startup(workspace: Path) Type4
        +main(Signature8)
        -_report_startup_error(handover: unknown, error: unknown) None
        +entrypoint() None
    }
    class c0009["AgentShellOwner"] {
        <<class>>
        -__init__(Signature9)
        +workspace: unknown
        +python: unknown
        +deadlines: unknown
        +host: unknown
        +saved() Type5
        +status() dict
        +start(environment: Type6, launch: dict) dict
        +report() Type5
    }
    class c0010["src/forgetful_factory/agents/adapters/agentshell/owner_client.py"] {
        <<module>>
        -_reply(stream: unknown) dict
        +read_state(workspace: Path) Type5
        +request(workspace: Path, operation: str, fields: unknown) dict
        +start_owner(Signature10)
    }
    class c0011["AgentShellRuntimeInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +project: unknown
        +term_grace: unknown
        -_inputs() Type7
        +absent() list[str]
        +unready() list[str]
        +ready() bool
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0012["AgentShellTerminal"] {
        <<class>>
        -__init__(Signature11)
        +python: unknown
        +output: unknown
        +output_reader: Type10
        +replies: unknown
        +received: list[ForemanReply]
        +host: unknown
        +channel: unknown
        +environment: unknown
        +resources: unknown
        +prompt: unknown
        +cwd: unknown
        +model: unknown
        +effort: unknown
        +deadlines: unknown
        +process: Type11
        +buffer: unknown
        +session_name: unknown
        +startup_hint() str
        -_write(value: dict, timeout: float) None
        -_receive() None
        -_take() Type5
        -_expect(reply: dict, expected: str) dict
        -_read(timeout: float, expected: str) dict
        +start() None
        -_pass_output(descriptor: int) None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0013["src/forgetful_factory/agents/adapters/agentshell/tmux_host.py"] {
        <<module>>
        +retain_identity(session: unknown, reply: unknown) None
        +pin_worker(target: unknown) int
    }
    class c0014["src/forgetful_factory/agents/adapters/pi/agent_definitions.py"] {
        <<module>>
        +relative_path(directory: Path, value: str) Path
        -_local_selection(value: object, field: str, message: str) str
        -_validate_agent(value: object) dict
        -_validate_roster(path: Path, value: object, agent_type: str) None
        -_validate_resources(value: object) None
        +read_definition(path: Path) dict
        +foreman_launch(path: Path) dict
    }
    class c0015["PiAgentTeam"] {
        <<class>>
        -__init__(Signature12)
        +workspace: unknown
        +term_grace: unknown
        +role_environment: unknown
        +missing_tools: unknown
        +directory: unknown
        +foreman_skill: unknown
        +bundle_directory: unknown
        -_pi_choice: Type5
        -_model_catalogs: Type14
        -_managed_memory_selected: Type15
        +prepare_setup_guidance() None
        +validate_setup(Signature13)
        +validate_bundled_resources(include_memory_extension: bool) None
        -_install_resources() None
        -_protect_runtime() None
        +prepare() None
        +save_pi_choice() None
        +prepare_roles(Signature14)
        +validate_worker_models(Signature15)
        +choose_pi_home(requested: Type3, confirm: unknown) str
        +require_pi_home(directory: str) None
        +pi_home() str
        +list_models(connection: ForgetfulConnection, harness: str, cwd: Type16) list[str]
        -_model_catalogs#91;key#93;: unknown
        +selected_launch(agent_file: str, connection: ForgetfulConnection) dict
        +managed_memory_notice() Type3
        +record_completion(agent_file: str, connection: ForgetfulConnection) bool
        +begin_setup() None
        +validate_completion() None
        -_read_guidance(path: Path) str
        +validate_guidance(include_home_system_prompt: bool) None
    }
    class c0016["CoordinatorProfiles"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +workers: unknown
        +directory: unknown
        +validate_depth(pi_home: str) None
        +prepare(execution_enabled: bool, choices: unknown) None
        -_write_foreman_memory(choices: unknown) None
        -_write_agent(Signature16)
        +validate_guidance(execution_enabled: bool) None
    }
    class c0017["src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py"] {
        <<module>>
        +selected_resources(skills: list[str], extensions: list[str]) dict
    }
    class c0018["src/forgetful_factory/agents/adapters/pi/native_home.py"] {
        <<module>>
        +saved_pi_home(workspace: Path) str
    }
    class c0019["ResourceUpdate"] {
        <<class>>
        +directory: Path
        +files: Type17
        +add: Type18
        +replace: Type18
        +edited: Type18
    }
    class c0020["src/forgetful_factory/agents/adapters/pi/role_resources.py"] {
        <<module>>
        -_digest(data: bytes) str
        +bundled_files() Type17
        +plan_update(directory: Path) ResourceUpdate
        -_back_up(update: ResourceUpdate, backups: Path) Path
        +apply_update(update: ResourceUpdate, backups: Path) Type16
    }
    class c0021["PiInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +directory: unknown
        +term_grace: unknown
        +absent() list[str]
        +unready() list[str]
        +ready(pi_home: str) bool
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0022["src/forgetful_factory/agents/adapters/pi/selected_skills.py"] {
        <<module>>
        -_add_skill_file(path: Path, files: Type19) None
        -_walk_skill_directory(directory: Path, ancestors: Type20, files: Type19) None
        +selected_skill_files(values: list[str]) list[Path]
    }
    class c0023["WorkerProfiles"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +directory: unknown
        +prepare(choices: InitialAgentChoices) None
    }
    class c0024["AgentShellLifecycleDeadlines"] {
        <<class>>
        +controller_ready: float
        +controller_send: float
        +controller_close: float
        +parent_ready: float
        +owner_watcher_start: float
        +owner_watcher_stop: float
        +owner_ready: float
        +owner_controller_close: float
        +owner_pre_adoption_cleanup: float
        -__post_init__() None
    }
    class c0025["ForemanReply"] {
        <<class>>
        +text: str
        +error: Type3
    }
    class c0026["InitialAgentChoices"] {
        <<class>>
        +foreman_agent_model: str
        +foreman_agent_effort: str
        +foreman_memory_enabled: bool
        +foreman_memory_model: Type3
        +feature_owner_agent_model: Type3
        +feature_owner_agent_effort: Type3
        +feature_owner_agent_harness: str
        +grill_me_skill: Type3
        +implementation_agent_model: Type3
        +implementation_agent_harness: Type3
        +implementation_agent_effort: Type3
        +review_agent_model: Type3
        +review_agent_harness: Type3
        +review_agent_effort: Type3
        +tdd_skill: Type3
        +implementation_skills: Type18
        +review_skills: Type18
        +research_agent_model: Type3
        +research_agent_harness: Type3
        +research_agent_effort: Type3
        +execution_enabled: bool
    }
    class c0027["src/forgetful_factory/agents/model.py"] {
        <<module>>
        +validate_role_app(harness: str, role: str) None
        +validate_workers(configuration: InitialAgentChoices) None
        +skill_paths(data: dict, field: str) Type18
        -_validate_foreman_memory(configuration: InitialAgentChoices) None
        +validate_initial_agents(configuration: InitialAgentChoices) None
        +unknown_status(source: str, observation: str) dict
    }
    class c0028["AgentTeam"] {
        <<class>>
        +prepare() None
        +prepare_setup_guidance() None
        +choose_pi_home(requested: Type3, confirm: Type21) str
        +save_pi_choice() None
        +pi_home() str
        +list_models(connection: ForgetfulConnection, harness: str, cwd: Type16) list[str]
        +prepare_roles(Signature14)
        +selected_launch(agent_file: str, connection: ForgetfulConnection) dict
        +managed_memory_notice() Type3
        +begin_setup() None
        +record_completion(agent_file: str, connection: ForgetfulConnection) bool
        +validate_completion() None
        +validate_bundled_resources(include_memory_extension: bool) None
    }
    class c0029["ForemanTerminal"] {
        <<class>>
        +startup_hint() str
        +start() None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0030["PersistentForeman"] {
        <<class>>
        +saved() Type5
        +status() dict
        +report() Type5
        +start(environment: Type6, launch: dict) dict
    }
    class c0031["DiscordLink"] {
        <<class>>
        +name: unknown
        -__init__(Signature17)
        +settings: unknown
        +env_file: unknown
        +explicit_env_file: unknown
        +warn: unknown
        +command: unknown
        +environment: unknown
        +close_wait: unknown
        +process: Type11
        +connection: Type25
        +outgoing: unknown
        +incoming: unknown
        +inbox: list[ChatMessage]
        +finished: unknown
        +start() None
        +online() None
        +post(text: str) None
        +mark(message_id: str, delivery: Delivery) None
        +receive() list[ChatMessage]
        +close(reason: str) None
        -_send(value: dict) None
        -_pump() None
        -_read(data: bytes) bool
        -_lost() None
        -_end(deadline: float) Type1
    }
    class c0032["Relay"] {
        <<class>>
        -__init__(discord: unknown, reader: unknown, writer: unknown, start: dict) unknown
        +discord: unknown
        +reader#44; self.writer: unknown
        +token: unknown
        +variable: unknown
        +channel_id: unknown
        +allowed: unknown
        +client: unknown
        +channel: unknown
        +ready: unknown
        +ready_at: unknown
        +outbox: asyncio.Queue
        +stopped: unknown
        +unmarked: set[int]
        +reported: set[str]
        +tell(value: dict) None
        +problem(text: str, key: Type3, fatal: bool) None
        +run() int
        +connect() None
        +connected(client: unknown) None
        +listen() None
        +stop() None
        +addressed(message: unknown) bool
        +received(message: unknown) None
        +post() None
        +send(text: str) None
        +react(message_id: int, emoji: str) None
        +count_missed() None
    }
    class c0033["src/forgetful_factory/channels/adapters/discord/relay.py"] {
        <<module>>
        +split_reply(text: str) list[str]
        +intents(discord: unknown) unknown
        +client_type(discord: unknown) unknown
        +serve(connection: socket.socket) int
        +main(argv: list[str]) int
    }
    class c0034["TerminalChannel"] {
        <<class>>
        -__init__(host: SessionHost) unknown
        +host: unknown
        +how_to_reach(session_name: str) str
        +open(target: dict) None
    }
    class c0035["ChatMessage"] {
        <<class>>
        +id: str
        +author: str
        +text: str
    }
    class c0036["Delivery"] {
        <<class>>
        +SENT: unknown
        +UNCERTAIN: unknown
        +NOT_READY: unknown
    }
    class c0037["DiscordSettings"] {
        <<class>>
        +channel_id: str
        +allowed_users: Type18
        +token_variable: str
    }
    class c0038["src/forgetful_factory/channels/model.py"] {
        <<module>>
        +discord_from_mapping(data: object) DiscordSettings
        +secret_names(settings: Type26) Type18
    }
    class c0039["Channel"] {
        <<class>>
        +how_to_reach(session_name: str) str
        +open(target: dict) None
    }
    class c0040["ChatChannel"] {
        <<class>>
        +name: str
        +start() None
        +online() None
        +post(text: str) None
        +receive() list[ChatMessage]
        +mark(message_id: str, delivery: Delivery) None
        +close(reason: str) None
    }
    class c0041["src/forgetful_factory/cli/bootstrap.py"] {
        <<module>>
        +build_host() TmuxHost
        +build_channel() TerminalChannel
        +build_owner(workspace: Path, python: str, deadlines: DeadlinePolicy) AgentShellOwner
        +build_tools(Signature18)
        +build_team(workspace: Path, term_grace: float) PiAgentTeam
        +build_initialiser(workspace: Path, deadlines: DeadlinePolicy) InitialiseFactory
        +select_ticketing(config: FactoryConfiguration, command_timeout: float) Ticketing
        -_warn(message: str) None
        +build_chat(config: FactoryConfiguration, warn: Type22) Type27
        +build_watcher(Signature19)
        +prepare_foreman_launch(Signature20)
        +build_watch_status(workspace: Path, python: str, deadlines: DeadlinePolicy) WatchStatus
        +build_start_foreman(Signature21)
    }
    class c0042["DeadlinePolicy"] {
        <<class>>
        +external_command: float
        +owned_process_term_grace: float
        +agentshell: AgentShellLifecycleDeadlines
        -__post_init__() None
    }
    class c0043["_InitialSetupState"] {
        <<class>>
        +connection: ForgetfulConnection
        +config: FactoryConfiguration
        +prepared: bool
    }
    class c0044["src/forgetful_factory/cli/main.py"] {
        <<module>>
        +select_repositories(application: InitialiseFactory, workspace: Path) list[Path]
        -_parse_arguments() argparse.Namespace
        -_configure_new_factory(Signature22)
        -_check_existing_connection(Signature23)
        -_connection(Signature24)
        -_prepare_foreman(Signature25)
        -_print_models(models: list[str]) None
        -_select_numbered(label: str, choices: Type31, show_choices: bool, prompt: Type3) str
        -_select_model(Signature26)
        -_confirm_pi_home(home: str, args: argparse.Namespace) bool
        -_install_missing(commands: list[str]) None
        -_choose_existing(args: argparse.Namespace) bool
        -_change_managed_watch(args: argparse.Namespace, workspace: Path) int
        -_watch_status(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_watch(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_foreman(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_watch_locked(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_listed_project_id(answer: str, projects: list[dict]) int
        -_select_project(Signature27)
        -_owner_choices(Signature28)
        -_worker_arguments(args: argparse.Namespace) dict
        -_research_choices(args: unknown, config: unknown) unknown
        -_prompt_worker(role: str, discover_models: unknown) dict
        -_prompt_workers(discover_models: unknown) dict
        -_select_setup_route(args: argparse.Namespace) bool
        -_prompt_coordinator_choices(Signature29)
        -_foreman_memory_choices(Signature30)
        -_managed_rest_mapping_available(connection: ForgetfulConnection) bool
        -_worker_choices(Signature31)
        -_complete_setup(Signature32)
        -_initialise(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_offer_factory_launch(args: argparse.Namespace, workspace: Path) int
        -_validate_setup_owner(args: argparse.Namespace, workspace: Path, state: Type5) None
        -_finish_existing_setup(Signature33)
        -_discover_worker_models(Signature34)
        -_validate_initial_model(Signature35)
        -_start_initial_setup(Signature36)
        -_initialise_locked(Signature37)
        -_launch_setup_foreman(Signature38)
        +main(deadlines: DeadlinePolicy) int
    }
    class c0045["src/forgetful_factory/cli/numbered_selection.py"] {
        <<module>>
        +parse_numbered_selection(label: str, answer: str, choice_count: int) int
    }
    class c0046["src/forgetful_factory/cli/resource_update.py"] {
        <<module>>
        -_report(update: unknown, force: bool) None
        +update_resources(Signature39)
    }
    class c0047["WatchOutput"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +log: Type34
        +say(message: str) None
        +warn(message: str) None
        +complain(message: str, error: Type35) None
        +pi(line: str) None
        +stopped(error: BaseException) None
        +close() None
        -_log(write: Type36) None
    }
    class c0048["src/forgetful_factory/configuration.py"] {
        <<module>>
        +load_configuration(workspace: Type37) FactoryConfiguration
    }
    class c0049["FileCleanupReceipts"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +workspace: unknown
        +path: unknown
        +load() FinishedCleanup
        -_load() FinishedCleanup
        +confirm(resource: CleanupSet) None
        +confirm_plans(plans: Collection[CleanupPlan]) None
        -_save(resources: unknown, plans: unknown, problem: str) None
    }
    class c0050["src/forgetful_factory/factory/adapters/cleanup_receipts.py"] {
        <<module>>
        -_unique_object(pairs: unknown) unknown
        -_identity(value: object, kind: type, paths: Type18) unknown
        -_rows(value: dict, key: str, kind: type, paths: Type18, workspace: str) list
        -_sorted(rows: unknown) list[dict]
    }
    class c0051["MarkdownAgreement"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +path: unknown
        +location: str
        +found() bool
        +write(text: str) None
        +read() str
    }
    class c0052["TomlConfigurationStore"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +path: unknown
        +load() Type38
        +save(configuration: FactoryConfiguration) None
    }
    class c0053["src/forgetful_factory/factory/adapters/toml_configuration.py"] {
        <<module>>
        +quote(value: str) str
    }
    class c0054["WorkspaceWatchLease"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +workspace: unknown
        +directory: unknown
        +hold() Iterator[None]
        -_hold_directory(directory: Path) Iterator[None]
    }
    class c0055["WatchLog"] {
        <<class>>
        -__init__(workspace: Path) unknown
        -_handler: unknown
        +info(text: str) None
        +warning(text: str) None
        +error(text: str, error: Type35) None
        +close() None
        -_write(level: int, text: str, error: Type35) None
    }
    class c0056["_Handler"] {
        <<class>>
        +handleError(record: logging.LogRecord) None
    }
    class c0057["_PrintableFormatter"] {
        <<class>>
        +format(record: logging.LogRecord) str
    }
    class c0058["ObservedTerminal"] {
        <<class>>
        -__init__(terminal: ForemanTerminal, observation: PlainWatchObservation) unknown
        +terminal: unknown
        +observation: unknown
        +startup_hint() str
        +start() None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0059["PlainWatchObservation"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +workspace: unknown
        +lock: unknown
        +finished: unknown
        +listener: unknown
        +thread: unknown
        +state: unknown
        +update(fields: unknown) None
        +snapshot() dict
        -_publish_history(current: dict) None
        -__enter__() unknown
        -_serve() None
        -_close_resources() None
        -__exit__(_: unknown) unknown
    }
    class c0060["src/forgetful_factory/factory/adapters/watch_status.py"] {
        <<module>>
        -_observation_json(data: bytes) object
        -_discovery_path(workspace: Path) Path
        +private_watch_directory(workspace: Path) Path
        -_endpoint(run_id: str) str
        -_frame(connection: socket.socket) dict
        -_peer(connection: socket.socket) Type39
        -_read_discovery(workspace: Path) dict
        +plain_watch_status(workspace: Path) Type5
        +observe_plain_watch(workspace: Path, report_unavailable: Type22) Type40
    }
    class c0061["FactoryConfiguration"] {
        <<class>>
        +watcher_label: Type18
        +foreman_agent_file: str
        +repository: Type41
        +forgetful: Type30
        +execution_enabled: bool
        +env_file: Type3
        +discord: Type26
        +alert_after_failed_polls: int
    }
    class c0062["src/forgetful_factory/factory/model/configuration.py"] {
        <<module>>
        +validate(configuration: FactoryConfiguration) None
        +from_mapping(data: dict) FactoryConfiguration
        +unique_labels(labels: list[str]) Type18
    }
    class c0063["RepositoryReference"] {
        <<class>>
        +local_dir: str
        +remote: str
        +work_source: TicketSource
    }
    class c0064["IntakeProblem"] {
        <<class>>
    }
    class c0065["RepositoryProblem"] {
        <<class>>
    }
    class c0066["ScaffoldProblem"] {
        <<class>>
        -__init__(Signature40)
        +code: unknown
        +plan_id: unknown
        +plan_ids: unknown
        +task_ids: unknown
        +candidate_task_ids: unknown
        +paths: unknown
        +cause: unknown
    }
    class c0067["ScaffoldReadProblem"] {
        <<class>>
    }
    class c0068["UncertainScaffold"] {
        <<class>>
    }
    class c0069["WatcherAlerts"] {
        <<class>>
        -__init__(terminal: unknown, report_error: unknown) unknown
        +terminal: unknown
        +report_error: unknown
        +sent: Type6
        +last_diagnostic: Type6
        +clear(subject: str) None
        +note(subject: str, error: FactoryError) None
        +last_diagnostic#91;subject#93;: unknown
        +send(Signature41)
        +sent#91;subject#93;: unknown
    }
    class c0070["src/forgetful_factory/factory/model/watcher_problems.py"] {
        <<module>>
        -_source_recovery(cause: Type3) str
        -_cleanup_recovery(code: str) str
    }
    class c0071["AgreementStore"] {
        <<class>>
        +location: str
        +found() bool
        +write(text: str) None
        +read() str
    }
    class c0072["CleanupPlan"] {
        <<class>>
        +workspace: str
        +backend: str
        +plan_id: int
        +external_ref: str
    }
    class c0073["CleanupReceipts"] {
        <<class>>
        +load() FinishedCleanup
        +confirm(resource: CleanupSet) None
        +confirm_plans(plans: Collection[CleanupPlan]) None
    }
    class c0074["CleanupSet"] {
        <<class>>
        +workspace: str
        +backend: str
        +plan_id: int
        +external_ref: str
        +repository: str
        +local_dir: str
        +branch: str
        +path: str
        +overlaps(other: Type43) bool
    }
    class c0075["ConfigurationStore"] {
        <<class>>
        +load() Type38
        +save(configuration: FactoryConfiguration) None
    }
    class c0076["FinishedCleanup"] {
        <<class>>
        +sets: frozenset[CleanupSet]
        +plans: frozenset[CleanupPlan]
    }
    class c0077["ToolInstaller"] {
        <<class>>
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0078["WatchLease"] {
        <<class>>
        +hold() AbstractContextManager[None]
    }
    class c0079["ChatRelay"] {
        <<class>>
        -__init__(terminal: ForemanTerminal, chat: Type44, interval: float) unknown
        +terminal: unknown
        +chat: unknown
        +interval: unknown
        +lock: unknown
        +turn: unknown
        +foreman: unknown
        +thread: Type10
        +stopping: unknown
        +failed: unknown
        +failure: Type35
        +start() None
        +online() None
        +wait(interval: float) None
        +check() None
        +halt() None
        +stop(error: Type35) None
        +use_terminal(action: unknown, arguments: unknown) unknown
        -_fail(error: BaseException) None
        -_run() None
        -_exchange() None
        -_post(reply: ForemanReply) None
        -_deliver(message: ChatMessage) None
    }
    class c0080["_SharedTerminal"] {
        <<class>>
        -__init__(relay: ChatRelay) unknown
        +relay: unknown
        +terminal: unknown
        +startup_hint() str
        +start() None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0081["src/forgetful_factory/factory/services/chat_relay.py"] {
        <<module>>
        +stop_reason(error: Type35) str
    }
    class c0082["CleanupCompleted"] {
        <<class>>
        -__init__(Signature42)
        +records: unknown
        +ticketing: unknown
        +worktrees: unknown
        +owners: Type45
        +receipts: unknown
        +confirmed: set[CleanupSet]
        +finished_plans: frozenset[CleanupPlan]
        +cursor: Type46
        +poll(alerts: WatcherAlerts, report: unknown) None
        -_check_summaries(inventory: list[dict]) None
        -_references(inventory: list[dict], plans: list[dict]) Type47
        -_open(plan: dict) bool
        -_plan_identity(plan_id: int, reference: str) CleanupPlan
        -_finish_plans(Signature43)
        -_claim_indexes(Signature44)
        -_read_plans(inventory: list[dict], alerts: WatcherAlerts) Type50
        -_candidates(plans: list[dict], tasks: Type49, alerts: WatcherAlerts) Type51
        -_candidate(plan: dict, tasks: list[dict]) CompletedWork
        -_read_problem(plan_id: int, error: FactoryError, alerts: WatcherAlerts) None
        -_in_scope(plan: dict) bool
        -_repository_identities(alerts: WatcherAlerts) Type8
        -_keys(mapping: dict, identities: Type6) set[tuple]
        -_claims(tasks: list[dict], plan_id: int, claims: dict, identities: Type6) None
        -_task_mappings(task: dict) list[dict]
        -_validate_claim_mapping(mapping: object) None
        -_overlaps(mapping: dict, claims: dict) bool
        -_dispose(Signature45)
        -_order(work: CompletedWork, mapping: dict) tuple
        -_check_namespaces(mappings: list[dict], identities: Type6) None
        -_mapping_identity(Signature46)
        -_is_confirmed(plan_id: int, reference: str, mapping: dict, workspace: Type3) bool
        -_still_completed(work: CompletedWork) bool
    }
    class c0083["CompletedWork"] {
        <<class>>
        +plan_id: int
        +reference: str
        +task_id: int
        +mappings: list[dict]
    }
    class c0084["src/forgetful_factory/factory/services/cleanup_completed.py"] {
        <<module>>
        -_claim_path(value: str) str
    }
    class c0085["CleanupMarkerError"] {
        <<class>>
    }
    class c0086["src/forgetful_factory/factory/services/cleanup_marker.py"] {
        <<module>>
        +validate_cleanup_marker(mapping: dict, forge: Forge, repository: RepositoryRef) Type52
    }
    class c0087["src/forgetful_factory/factory/services/definition_of_done.py"] {
        <<module>>
        +agree_definition_of_done(Signature47)
        -_deployment_agreement(answer: str, ask: Type53, say: Type22) str
    }
    class c0088["FactoryRecords"] {
        <<class>>
        -__init__(Signature48)
        +planning: unknown
        +workspace: unknown
        +config: unknown
        +repositories: unknown
        +forge: unknown
        +ticketing: unknown
        +check_repository(repository: RepositoryReference) None
        +check_source(repository: RepositoryReference) RepositoryRef
        +snapshot(context: dict, external_ref: str) Ticket
        +active(plan: dict) bool
        +context(plan: dict) dict
        +ownership(plan_id: int, external_ref: str) list[dict]
        +ownership_records(plan_id: int, external_ref: str, tasks: list[dict]) list[dict]
        +mapping_repository(mapping: dict, seen: set[str]) RepositoryReference
    }
    class c0089["InitialiseFactory"] {
        <<class>>
        -__init__(Signature49)
        +tracking: unknown
        +storage: unknown
        +repositories: unknown
        +forge: unknown
        +team: unknown
        +planning: unknown
        +tools: unknown
        +prepare_foreman(connection: ForgetfulConnection, install: Type55, confirm: Type56) None
        +check_foreman(config: FactoryConfiguration, login: bool) str
        +load_existing(paths: Type29, labels: Type57) Type38
        +discover(workspace: Path) list[Path]
        +inspect(paths: list[Path]) Type58
        +configure(paths: list[Path], labels: list[str], agent_file: str) FactoryConfiguration
        -_preflight(config: FactoryConfiguration) Type59
        -_ensure_label(source: TicketSource, name: str, existing: set[str]) str
        +initialise(config: FactoryConfiguration, before_writes: Type60, save: bool) list[str]
    }
    class c0090["src/forgetful_factory/factory/services/initialise_factory.py"] {
        <<module>>
        +missing_tools(tools: Sequence[ToolInstaller]) list[str]
        -_reviewed_install(tools: Sequence[ToolInstaller], name: str) Type61
    }
    class c0091["ScaffoldIssue"] {
        <<class>>
        -__init__(Signature50)
        +planning: unknown
        +worktrees: unknown
        +workspace: unknown
        +config: unknown
        +records: unknown
        +check() None
        +check_repository(repository: RepositoryReference) None
        +prepare(issue: Ticket) Type5
        -_repository(source: TicketSource) RepositoryReference
        -_initial_mappings(issue: Ticket) list[dict]
        +preflight(issue: Ticket) list[dict]
        -_prepare_plan(issue: Ticket, plan: dict, initial_mappings: list[dict]) Type5
        -_setup_ownership(Signature51)
        -_ensure_setup_worktrees(mappings: list[dict], tasks: list[dict]) None
        -_create_ownership(Signature52)
        +lookup(issue: Ticket) Type1
        -_create_plan(issue: Ticket) dict
        +unfinished() list[dict]
        +recover(plan_id: int, external_ref: str, issue: Type64, task_ids: Type42) Type63
        -_recovery_plan(plan_id: int, external_ref: str) dict
        -_validate_recovery_candidates(Signature53)
        -_sole_recovery_owner(owners: list[dict], context: dict) dict
        -_is_unfinished_factory_plan(summary: dict, prefixes: set[str]) bool
        -_ensure_worktrees(mappings: list[dict], recorded: bool) None
        -_ensure_validated_mapping(Signature54)
        -_ensure_mapping(repository: unknown, mapping: dict, recorded: bool) None
    }
    class c0092["src/forgetful_factory/factory/services/scaffold_issue.py"] {
        <<module>>
        +worktree_name(ticket: Ticket) str
    }
    class c0093["StartForeman"] {
        <<class>>
        -__init__(Signature55)
        +lease: unknown
        +owner: unknown
        +channel: unknown
        +prepare: unknown
        +run(attach: bool, notify: Type22) None
    }
    class c0094["BlockedWork"] {
        <<class>>
        +reference: str
        +plan_id: Type1
        +issue: Type64
        +task_ids: Type42
        +recovered: bool
        +setup_paths: Type18
        +setup_cause: Type3
    }
    class c0095["WatchFactory"] {
        <<class>>
        -__init__(Signature56)
        +tracking: unknown
        +relay: unknown
        +terminal: unknown
        +scaffold: unknown
        +cleanup: unknown
        +run(Signature57)
        -_watch(Signature58)
        -_check_pending_repositories(state: _WatchState, alerts: WatcherAlerts) None
        -_check_planning_access(state: _WatchState, alerts: WatcherAlerts, report: Type22) bool
        -_load_inventory(state: _WatchState, alerts: WatcherAlerts) bool
        -_remember_inventory_candidate(Signature59)
        -_recover_blocked(state: _WatchState, alerts: WatcherAlerts, report: Type22) Type69
        -_recover_work(Signature60)
        -_handle_recovery_repository_problem(Signature61)
        -_handle_recovery_read_problem(Signature62)
        -_remember_task_ids(work: BlockedWork, task_ids: Type42) None
        -_complete_recovery(Signature63)
        -_read_sources(Signature64)
        -_process_sources(Signature65)
        -_process_source(Signature66)
        -_baseline_source(Signature67)
        -_repository_for_source(Signature68)
        -_include_pending_lookups(Signature69)
        -_process_issues(Signature70)
        -_skip_issue(issue: Ticket, state: _WatchState, attempted: set[str]) bool
        -_process_issue(Signature71)
        -_handle_intake_repository_problem(Signature72)
        -_handle_intake_read_problem(Signature73)
        -_handle_intake_scaffold_problem(Signature74)
        -_complete_intake(Signature75)
        -_sole_task_id(task_ids: Type42) Type1
        -_alert_plan(alerts: WatcherAlerts, work: BlockedWork, error: ScaffoldProblem) None
        -_submit(Signature76)
        -_read_issues(Signature77)
    }
    class c0096["_WatchState"] {
        <<class>>
        +seen: Type6
        +baseline: Type6
        +baselined: set[TicketSource]
        +blocked: Type76
        +pending_lookup: Type73
        +known: Type76
        +recovered: set[str]
        +pending_repositories: Type58
        +checked: bool
        +inventoried: bool
        +manual_pause: bool
        +source_failures: Type77
    }
    class c0097["_WorkAction"] {
        <<class>>
        +COMPLETE: unknown
        +RETRY: unknown
        +PAUSE_READS: unknown
        +PAUSE_MANUAL: unknown
    }
    class c0098["WatchStatus"] {
        <<class>>
        -__init__(Signature78)
        +plain: unknown
        +owner: unknown
        +storage: unknown
        +team: unknown
        +report() dict
        -_without_live_plain(plain: Type5) dict
        -_setup() str
    }
    class c0099["GitHubForge"] {
        <<class>>
        +repository(remote: str) RepositoryRef
        +is_change_request(repository: RepositoryRef, url: str) bool
    }
    class c0100["RepositoryRef"] {
        <<class>>
        +forge: str
        +reference: str
    }
    class c0101["Forge"] {
        <<class>>
        +repository(remote: str) RepositoryRef
        +is_change_request(repository: RepositoryRef, url: str) bool
    }
    class c0102["src/forgetful_factory/planning/adapters/forgetful/authentication.py"] {
        <<module>>
        +uses_browser_login(connection: ForgetfulConnection) bool
    }
    class c0103["AgentForgetfulConnection"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +role: unknown
        +term_grace: unknown
        +login(connection: ForgetfulConnection) None
        -_environment(connection: ForgetfulConnection) Type6
        +command(connection: ForgetfulConnection, arguments: list[str]) dict
        +call(connection: ForgetfulConnection, tool: str, arguments: unknown) dict
        +projects(connection: ForgetfulConnection) list[dict]
        +create_project(connection: ForgetfulConnection, name: str) int
        +check(connection: ForgetfulConnection, execution_enabled: bool) None
    }
    class c0104["src/forgetful_factory/planning/adapters/forgetful/connection.py"] {
        <<module>>
        +role_environment(Signature79)
        -_catalog_tools(catalog: object) dict
    }
    class c0105["ForgetfulInstall"] {
        <<class>>
        -__init__(workspace: Path, connection: ForgetfulConnection, term_grace: float) unknown
        +workspace: unknown
        +connection: unknown
        +directory: unknown
        +term_grace: unknown
        -_was_absent: unknown
        -_required() bool
        -_selected() Type3
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        -_python() str
        +install(name: str) None
    }
    class c0106["ForgetfulPlanStore"] {
        <<class>>
        -__init__(Signature80)
        +cli: unknown
        +connection: unknown
        +execution_enabled: unknown
        +check() None
        -_call(tool: str, fields: unknown) dict
        -_read(tool: str, fields: unknown) dict
        +plans(external_ref: Type3) list[dict]
        -_rows(result: dict, key: str) list[dict]
        +get_plan(plan_id: int) dict
        +create_plan(fields: unknown) dict
        +owns(plan: dict) bool
        +backend_identity() str
        +update_plan(plan_id: int, fields: unknown) dict
        +tasks(plan_id: int) list[dict]
        -_task(task_id: int, plan_id: int) dict
        +create_task(fields: unknown) dict
        +update_task(task_id: int, fields: unknown) dict
    }
    class c0107["src/forgetful_factory/planning/adapters/forgetful/plan_store.py"] {
        <<module>>
        -_positive_id(value: object) bool
    }
    class c0108["ForgetfulSetup"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +term_grace: unknown
        -_native() AgentForgetfulConnection
        +projects(connection: ForgetfulConnection) list[dict]
        +create_project(connection: ForgetfulConnection, name: str) int
        +prepare(connection: ForgetfulConnection) None
        +uses_browser_login(connection: ForgetfulConnection) bool
        +login(connection: ForgetfulConnection) None
        +check(connection: ForgetfulConnection, execution_enabled: bool) str
    }
    class c0109["ForgetfulConnection"] {
        <<class>>
        +method: str
        +instance: str
        +executable: str
        +database: Type3
        +server: Type3
        +project_id: Type1
        +validate() None
        -_validate_server() None
    }
    class c0110["src/forgetful_factory/planning/model.py"] {
        <<module>>
        +loopback_host(host: str) bool
        +connection_from_mapping(data: object) Type30
    }
    class c0111["PlanStore"] {
        <<class>>
        +check() None
        +plans(external_ref: Type3) list[dict]
        +get_plan(plan_id: int) dict
        +create_plan(fields: unknown) dict
        +update_plan(plan_id: int, fields: unknown) dict
        +tasks(plan_id: int) list[dict]
        +create_task(fields: unknown) dict
        +update_task(task_id: int, fields: unknown) dict
        +owns(plan: dict) bool
        +backend_identity() str
    }
    class c0112["PlanningReadError"] {
        <<class>>
    }
    class c0113["PlanningSetup"] {
        <<class>>
        +projects(connection: ForgetfulConnection) list[dict]
        +create_project(connection: ForgetfulConnection, name: str) int
        +prepare(connection: ForgetfulConnection) None
        +uses_browser_login(connection: ForgetfulConnection) bool
        +login(connection: ForgetfulConnection) None
        +check(connection: ForgetfulConnection, execution_enabled: bool) str
    }
    class c0114["TmuxHost"] {
        <<class>>
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0115["TmuxInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +term_grace: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0116["src/forgetful_factory/runtime/adapters/tmux.py"] {
        <<module>>
        +ubuntu_tmux() bool
    }
    class c0117["SessionHost"] {
        <<class>>
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0118["CommandFailed"] {
        <<class>>
        -__init__(message: str, stderr: str, timed_out: bool) unknown
        +stderr: unknown
        +timed_out: unknown
    }
    class c0119["src/forgetful_factory/shared/command.py"] {
        <<module>>
        +run_command(arguments: list[str], timeout: float, env: Type8, stdin: Type1) str
    }
    class c0120["src/forgetful_factory/shared/env_file.py"] {
        <<module>>
        +read_env_file(path: Path) Type6
        +find_secret(name: str, env_file: Path, explicit: bool, environment: Type24) Type79
    }
    class c0121["FactoryError"] {
        <<class>>
    }
    class c0122["src/forgetful_factory/shared/executables.py"] {
        <<module>>
        +executable_path(workspace: Path) str
    }
    class c0123["src/forgetful_factory/shared/installation.py"] {
        <<module>>
        +sync_fingerprint(inputs: Type80) str
        +runtime_ready(runtime: Path, inputs: Type80, probe: str, term_grace: float) bool
        +install_environment(extra: Type8) Type6
        +run_install(Signature81)
        +check_uv(workspace: Path, term_grace: float) None
        +require_manager(manager: str) None
        +install_locks(directory: Path, names: Type18) str
        +no_installer() FactoryError
    }
    class c0124["src/forgetful_factory/shared/printable.py"] {
        <<module>>
        +printable(text: str) str
    }
    class c0125["src/forgetful_factory/shared/resource_files.py"] {
        <<module>>
        +check_real_path(path: Path) None
        +check_skill_file(path: Path) None
        +write_new(path: Path, content: str) None
        +write_json(path: Path, value: dict) None
        +write_definition(path: Path, value: dict) None
        -_generated_parent(path: Path) unknown
        +remove_generated(path: Path) None
        +replace_generated_json(path: Path, value: dict) None
        +read_generated_json(path: Path) dict
    }
    class c0126["src/forgetful_factory/shared/resources.py"] {
        <<module>>
        +resource_root() Path
    }
    class c0127["src/forgetful_factory/shared/sensitive_command.py"] {
        <<module>>
        -_close_capture_streams(process: subprocess.Popen) None
        -_terminate_owned_process(process: subprocess.Popen, term_grace: float) None
        +run_owned(Signature82)
    }
    class c0128["src/forgetful_factory/shared/validation.py"] {
        <<module>>
        +nonblank(value: object, field: str) str
        +positive_duration(name: str, value: object) None
    }
    class c0129["WatchStop"] {
        <<class>>
        +requested: bool
        +interrupt(_signum: unknown, _frame: unknown) None
    }
    class c0130["src/forgetful_factory/shared/watch_stop.py"] {
        <<module>>
        +watch_stop_scope() unknown
        +check_watch_stop() None
    }
    class c0131["GitHubTicketing"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +check_ready() None
        +validate_source(source: TicketSource) None
        +is_key(text: str) bool
        +could_be_key(text: str) bool
        -_api(source: TicketSource, suffix: str, #42;arguments: str) object
        +check_access(source: TicketSource) None
        +list_labels(source: TicketSource) Type82
        +create_label(source: TicketSource, label: Label) None
        +list_open(source: TicketSource, labels: Type18) Type72
        -_ticket(source: TicketSource, item: dict) Ticket
        -_comments(source: TicketSource, number: int) Type83
        -_milestone(item: object) object
        -_validate_issue(source: TicketSource, item: dict) None
    }
    class c0132["src/forgetful_factory/ticketing/adapters/github.py"] {
        <<module>>
        -_reason(error: Exception) str
        -_malformed(source: TicketSource, what: str) SourceReadError
    }
    class c0133["Label"] {
        <<class>>
        +name: str
    }
    class c0134["SourceReadError"] {
        <<class>>
        -__init__(message: str, reason: str) unknown
        +reason: unknown
    }
    class c0135["Ticket"] {
        <<class>>
        +source: TicketSource
        +key: str
        +title: str
        +url: str
        +body: str
        +revision: str
        +epic: bool
        +id: str
    }
    class c0136["TicketSource"] {
        <<class>>
        +provider: str
        +reference: str
        +id_prefix: str
    }
    class c0137["Ticketing"] {
        <<class>>
        +check_ready() None
        +validate_source(source: TicketSource) None
        +is_key(text: str) bool
        +could_be_key(text: str) bool
        +check_access(source: TicketSource) None
        +list_labels(source: TicketSource) Type82
        +create_label(source: TicketSource, label: Label) None
        +list_open(source: TicketSource, labels: Type18) Type72
    }
    class c0138["GitRepositories"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +origin(path: Path) str
        +discover(workspace: Path) list[Path]
    }
    class c0139["src/forgetful_factory/workspace/adapters/git/repositories.py"] {
        <<module>>
        -_resolve_repository(path: Path) Path
    }
    class c0140["GitWorktrees"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +cleanup_defaults: Type84
        +begin_cleanup_cycle() None
        +repository_identity(repository: str) str
        +target_branch(repository: str) str
        -_read_git(arguments: list[str]) str
        +inspect(repository: str, branch: str, path: str, remote: str) None
        -_repository_entries(repository: str, remote: str) Type85
        +verify_removed(repository: str, branch: str, path: str, remote: str) None
        -_verify_removed(repository: str, branch: str, path: str, remote: str) None
        +ensure(repository: str, branch: str, path: str, recorded: bool, remote: str) None
        -_inspect(repository: str, branch: str, path: str, recorded: bool, remote: str) Type86
        -_validate_registered_worktree(Signature83)
        -_validate_registration(target: Path, branch: str, path: str, match: dict) None
        -_validate_common_directory(root: Path, target: Path, path: str) str
        -_validate_target_identity(target: Path, path: str, match: dict, expected: str) None
        +dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
        -_disposal_state(Signature84)
        -_validate_disposal_origin(root: Path, remote: str, path: str) None
        -_validate_disposal_path(root: Path, target: Path, repository: str, path: str) None
        -_validate_disposal_refs(root: Path, branch: str, target_branch: str, path: str) None
        -_network_git(arguments: list[str]) str
        -_network_read(arguments: list[str]) str
        -_remote_default(root: Path) list[str]
        +cleanup_defaults#91;key#93;: unknown
        -_dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
        -_verify_local_ref_absent(root: Path, ref: str, path: str) None
    }
    class c0141["src/forgetful_factory/workspace/adapters/git/worktrees.py"] {
        <<module>>
        -_worktree_entries(output: str) list[dict]
    }
    class c0142["LocalRepositories"] {
        <<class>>
        +origin(path: Path) str
        +discover(workspace: Path) list[Path]
    }
    class c0143["WorktreeProblem"] {
        <<class>>
        -__init__(code: str, diagnostic: str, path: Type3) unknown
        +code: unknown
        +paths: unknown
    }
    class c0144["WorktreeReadError"] {
        <<class>>
    }
    class c0145["Worktrees"] {
        <<class>>
        +begin_cleanup_cycle() None
        +repository_identity(repository: str) str
        +target_branch(repository: str) str
        +inspect(repository: str, branch: str, path: str, remote: str) None
        +ensure(repository: str, branch: str, path: str, recorded: bool, remote: str) None
        +verify_removed(repository: str, branch: str, path: str, remote: str) None
        +dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
    }
    c0000 ..> c0000 : 2 relationships (see list)
    c0000 ..> c0012 : close() calls close()
    c0000 ..> c0025 : type in wait
    c0000 ..> c0121 : 2 relationships (see list)
    c0000 ..> c0130 : 2 relationships (see list)
    c0001 ..> c0000 : write() calls close()
    c0001 ..> c0051 : write() calls write()
    c0004 ..> c0000 : 5 relationships (see list)
    c0004 ..> c0002 : serve() constructs SessionState
    c0004 ..> c0003 : load_host() constructs _UncachedLoader
    c0004 ..> c0004 : 20 relationships (see list)
    c0004 ..> c0013 : 2 relationships (see list)
    c0004 ..> c0106 : 5 relationships (see list)
    c0005 ..> c0001 : factory_launcher() calls write()
    c0005 ..> c0005 : factory_launcher() calls runtime_directory()
    c0005 ..> c0053 : factory_launcher() calls quote()
    c0005 ..> c0121 : 2 relationships (see list)
    c0005 ..> c0125 : runtime_directory() calls check_real_path()
    c0006 ..> c0015 : main() calls list_models()
    c0007 ..> c0000 : 11 relationships (see list)
    c0007 ..> c0001 : 6 relationships (see list)
    c0007 ..> c0007 : 27 relationships (see list)
    c0007 ..> c0008 : 2 relationships (see list)
    c0007 ..> c0024 : 2 relationships (see list)
    c0007 ..> c0053 : _apply_controller_problem() calls quote()
    c0007 ..> c0106 : 2 relationships (see list)
    c0007 ..> c0121 : 10 relationships (see list)
    c0007 ..> c0125 : save() calls replace_generated_json()
    c0008 ..> c0000 : 3 relationships (see list)
    c0008 ..> c0005 : _prepare_owner_startup() calls runtime_directory()
    c0008 ..> c0007 : 3 relationships (see list)
    c0008 ..> c0008 : 5 relationships (see list)
    c0008 ..> c0010 : _prepare_owner_startup() calls read_state()
    c0008 ..> c0053 : _acquire_owner_lock() calls quote()
    c0008 ..> c0106 : main() calls create_task()
    c0008 ..> c0121 : 3 relationships (see list)
    c0009 ..> c0010 : 5 relationships (see list)
    c0009 ..> c0024 : 2 relationships (see list)
    c0009 ..> c0027 : report() calls unknown_status()
    c0009 ..> c0053 : report() calls quote()
    c0009 ..> c0117 : type in __init__
    c0010 ..> c0000 : 2 relationships (see list)
    c0010 ..> c0005 : 3 relationships (see list)
    c0010 ..> c0007 : start_owner() calls run()
    c0010 ..> c0010 : 3 relationships (see list)
    c0010 ..> c0024 : 2 relationships (see list)
    c0010 ..> c0032 : request() calls connect()
    c0010 ..> c0053 : request() calls quote()
    c0010 ..> c0114 : start_owner() calls spec()
    c0010 ..> c0117 : type in start_owner
    c0010 ..> c0121 : 4 relationships (see list)
    c0010 ..> c0125 : read_state() calls read_generated_json()
    c0011 ..> c0011 : 3 relationships (see list)
    c0011 ..> c0121 : install() constructs FactoryError
    c0011 ..> c0123 : 5 relationships (see list)
    c0012 ..> c0000 : 2 relationships (see list)
    c0012 ..> c0001 : _write() calls write()
    c0012 ..> c0012 : 11 relationships (see list)
    c0012 ..> c0024 : 2 relationships (see list)
    c0012 --> c0025 : field received
    c0012 ..> c0025 : 2 relationships (see list)
    c0012 ..> c0034 : startup_hint() calls how_to_reach()
    c0012 ..> c0039 : type in __init__
    c0012 ..> c0051 : _receive() calls read()
    c0012 ..> c0114 : start() calls spec()
    c0012 ..> c0117 : type in __init__
    c0012 ..> c0121 : 7 relationships (see list)
    c0012 ..> c0130 : 3 relationships (see list)
    c0013 ..> c0000 : pin_worker() calls close()
    c0014 ..> c0014 : 8 relationships (see list)
    c0014 ..> c0121 : 2 relationships (see list)
    c0014 ..> c0128 : 4 relationships (see list)
    c0015 ..> c0001 : _protect_runtime() calls write()
    c0015 ..> c0014 : selected_launch() calls foreman_launch()
    c0015 ..> c0015 : 20 relationships (see list)
    c0015 ..> c0016 : 4 relationships (see list)
    c0015 ..> c0018 : pi_home() calls saved_pi_home()
    c0015 ..> c0020 : _install_resources() calls bundled_files()
    c0015 ..> c0022 : selected_launch() calls selected_skill_files()
    c0015 ..> c0026 : 2 relationships (see list)
    c0015 ..> c0049 : choose_pi_home() calls confirm()
    c0015 ..> c0053 : require_pi_home() calls quote()
    c0015 ..> c0090 : validate_setup() calls missing_tools()
    c0015 ..> c0104 : list_models() calls role_environment()
    c0015 ..> c0109 : 7 relationships (see list)
    c0015 ..> c0121 : 13 relationships (see list)
    c0015 ..> c0122 : require_pi_home() calls executable_path()
    c0015 ..> c0125 : 10 relationships (see list)
    c0015 ..> c0127 : list_models() calls run_owned()
    c0016 ..> c0015 : prepare() calls prepare()
    c0016 ..> c0016 : 3 relationships (see list)
    c0016 ..> c0017 : prepare() calls selected_resources()
    c0016 ..> c0023 : __init__() constructs WorkerProfiles
    c0016 ..> c0121 : 4 relationships (see list)
    c0016 ..> c0125 : 5 relationships (see list)
    c0018 ..> c0121 : saved_pi_home() constructs FactoryError
    c0018 ..> c0125 : saved_pi_home() calls read_generated_json()
    c0020 ..> c0001 : apply_update() calls write()
    c0020 ..> c0019 : 4 relationships (see list)
    c0020 ..> c0020 : 4 relationships (see list)
    c0020 ..> c0051 : bundled_files() calls read()
    c0020 ..> c0121 : 2 relationships (see list)
    c0020 ..> c0125 : plan_update() calls check_real_path()
    c0021 ..> c0018 : unready() calls saved_pi_home()
    c0021 ..> c0021 : unready() calls ready()
    c0021 ..> c0122 : 2 relationships (see list)
    c0021 ..> c0123 : 6 relationships (see list)
    c0021 ..> c0127 : ready() calls run_owned()
    c0022 ..> c0000 : _add_skill_file() calls close()
    c0022 ..> c0022 : 3 relationships (see list)
    c0022 ..> c0121 : 3 relationships (see list)
    c0023 ..> c0026 : type in prepare
    c0023 ..> c0059 : prepare() calls update()
    c0023 ..> c0125 : 3 relationships (see list)
    c0024 ..> c0128 : __post_init__() calls positive_duration()
    c0027 ..> c0026 : 3 relationships (see list)
    c0027 ..> c0027 : 4 relationships (see list)
    c0027 ..> c0121 : 5 relationships (see list)
    c0027 ..> c0128 : 4 relationships (see list)
    c0028 ..> c0026 : type in prepare_roles
    c0028 ..> c0109 : 4 relationships (see list)
    c0029 ..> c0025 : type in wait
    c0031 ..> c0000 : 2 relationships (see list)
    c0031 ..> c0031 : 15 relationships (see list)
    c0031 --> c0035 : field inbox
    c0031 ..> c0035 : 2 relationships (see list)
    c0031 ..> c0036 : type in mark
    c0031 ..> c0037 : type in __init__
    c0031 ..> c0047 : 5 relationships (see list)
    c0031 ..> c0120 : start() calls find_secret()
    c0032 ..> c0000 : 7 relationships (see list)
    c0032 ..> c0001 : tell() calls write()
    c0032 ..> c0032 : 16 relationships (see list)
    c0032 ..> c0033 : 3 relationships (see list)
    c0032 ..> c0069 : stop() calls clear()
    c0032 ..> c0106 : run() calls create_task()
    c0033 ..> c0000 : serve() calls close()
    c0033 ..> c0001 : serve() calls write()
    c0033 ..> c0032 : 3 relationships (see list)
    c0033 ..> c0033 : main() calls serve()
    c0034 ..> c0114 : 2 relationships (see list)
    c0034 ..> c0117 : type in __init__
    c0038 ..> c0037 : 3 relationships (see list)
    c0038 ..> c0121 : discord_from_mapping() constructs FactoryError
    c0040 ..> c0035 : type in receive
    c0040 ..> c0036 : type in mark
    c0041 ..> c0005 : prepare_foreman_launch() calls factory_launcher()
    c0041 ..> c0009 : 2 relationships (see list)
    c0041 ..> c0011 : build_tools() constructs AgentShellRuntimeInstall
    c0041 ..> c0012 : build_watcher() constructs AgentShellTerminal
    c0041 ..> c0015 : 6 relationships (see list)
    c0041 ..> c0021 : build_tools() constructs PiInstall
    c0041 ..> c0031 : 2 relationships (see list)
    c0041 ..> c0034 : 2 relationships (see list)
    c0041 ..> c0038 : 2 relationships (see list)
    c0041 ..> c0041 : 14 relationships (see list)
    c0041 ..> c0042 : 10 relationships (see list)
    c0041 ..> c0047 : build_watcher() calls warn()
    c0041 ..> c0049 : build_watcher() constructs FileCleanupReceipts
    c0041 ..> c0052 : 2 relationships (see list)
    c0041 ..> c0054 : build_start_foreman() constructs WorkspaceWatchLease
    c0041 ..> c0058 : build_watcher() constructs ObservedTerminal
    c0041 ..> c0061 : 4 relationships (see list)
    c0041 ..> c0082 : build_watcher() constructs CleanupCompleted
    c0041 ..> c0089 : 2 relationships (see list)
    c0041 ..> c0090 : build_team() calls missing_tools()
    c0041 ..> c0091 : build_watcher() constructs ScaffoldIssue
    c0041 ..> c0093 : 2 relationships (see list)
    c0041 ..> c0095 : 2 relationships (see list)
    c0041 ..> c0098 : 2 relationships (see list)
    c0041 ..> c0099 : 2 relationships (see list)
    c0041 ..> c0104 : prepare_foreman_launch() calls role_environment()
    c0041 ..> c0105 : build_tools() constructs ForgetfulInstall
    c0041 ..> c0106 : build_watcher() constructs ForgetfulPlanStore
    c0041 ..> c0108 : build_initialiser() constructs ForgetfulSetup
    c0041 ..> c0109 : type in build_tools
    c0041 ..> c0114 : 2 relationships (see list)
    c0041 ..> c0115 : build_tools() constructs TmuxInstall
    c0041 ..> c0121 : 3 relationships (see list)
    c0041 ..> c0131 : 3 relationships (see list)
    c0041 ..> c0137 : type in select_ticketing
    c0041 ..> c0138 : 2 relationships (see list)
    c0041 ..> c0140 : build_watcher() constructs GitWorktrees
    c0042 --> c0024 : field agentshell
    c0042 ..> c0128 : __post_init__() calls positive_duration()
    c0043 --> c0061 : field config
    c0043 --> c0109 : field connection
    c0044 ..> c0000 : 2 relationships (see list)
    c0044 ..> c0007 : 2 relationships (see list)
    c0044 ..> c0009 : _watch_status() calls report()
    c0044 ..> c0010 : 7 relationships (see list)
    c0044 ..> c0015 : 11 relationships (see list)
    c0044 ..> c0026 : 7 relationships (see list)
    c0044 ..> c0027 : _start_initial_setup() calls validate_initial_agents()
    c0044 ..> c0041 : 7 relationships (see list)
    c0044 ..> c0042 : 10 relationships (see list)
    c0044 ..> c0043 : 3 relationships (see list)
    c0044 ..> c0044 : 49 relationships (see list)
    c0044 ..> c0045 : _select_numbered() calls parse_numbered_selection()
    c0044 ..> c0046 : main() calls update_resources()
    c0044 ..> c0047 : 3 relationships (see list)
    c0044 ..> c0048 : _watch_locked() calls load_configuration()
    c0044 ..> c0049 : _initialise_locked() calls load()
    c0044 ..> c0051 : 2 relationships (see list)
    c0044 ..> c0053 : 5 relationships (see list)
    c0044 ..> c0054 : 4 relationships (see list)
    c0044 ..> c0059 : _prompt_workers() calls update()
    c0044 ..> c0060 : _watch_locked() calls observe_plain_watch()
    c0044 ..> c0061 : 4 relationships (see list)
    c0044 ..> c0062 : _connection() calls validate()
    c0044 ..> c0087 : 2 relationships (see list)
    c0044 ..> c0089 : 17 relationships (see list)
    c0044 ..> c0102 : _complete_setup() calls uses_browser_login()
    c0044 ..> c0103 : 2 relationships (see list)
    c0044 ..> c0109 : 7 relationships (see list)
    c0044 ..> c0121 : 20 relationships (see list)
    c0044 ..> c0124 : 4 relationships (see list)
    c0044 ..> c0125 : _discover_worker_models() calls check_real_path()
    c0044 ..> c0130 : _watch_locked() calls watch_stop_scope()
    c0045 ..> c0121 : parse_numbered_selection() constructs FactoryError
    c0046 ..> c0004 : update_resources() calls ready()
    c0046 ..> c0010 : update_resources() calls read_state()
    c0046 ..> c0011 : 2 relationships (see list)
    c0046 ..> c0015 : update_resources() calls validate_bundled_resources()
    c0046 ..> c0020 : 2 relationships (see list)
    c0046 ..> c0041 : update_resources() calls build_team()
    c0046 ..> c0042 : type in update_resources
    c0046 ..> c0046 : update_resources() calls _report()
    c0046 ..> c0054 : 2 relationships (see list)
    c0046 ..> c0121 : 2 relationships (see list)
    c0047 ..> c0000 : close() calls close()
    c0047 ..> c0001 : _log() calls write()
    c0047 ..> c0047 : 9 relationships (see list)
    c0047 --> c0055 : field log
    c0047 ..> c0055 : 8 relationships (see list)
    c0047 ..> c0124 : 2 relationships (see list)
    c0048 ..> c0049 : load_configuration() calls load()
    c0048 ..> c0052 : load_configuration() constructs TomlConfigurationStore
    c0048 ..> c0061 : type in load_configuration
    c0048 ..> c0121 : load_configuration() constructs FactoryError
    c0049 ..> c0000 : _load() calls close()
    c0049 ..> c0049 : 5 relationships (see list)
    c0049 ..> c0050 : 2 relationships (see list)
    c0049 ..> c0051 : _load() calls read()
    c0049 ..> c0072 : type in confirm_plans
    c0049 ..> c0074 : type in confirm
    c0049 ..> c0076 : 3 relationships (see list)
    c0049 ..> c0121 : 2 relationships (see list)
    c0049 ..> c0125 : 2 relationships (see list)
    c0049 ..> c0130 : 3 relationships (see list)
    c0050 ..> c0050 : _rows() calls _identity()
    c0051 ..> c0125 : 2 relationships (see list)
    c0052 ..> c0000 : 2 relationships (see list)
    c0052 ..> c0001 : 2 relationships (see list)
    c0052 ..> c0049 : load() calls load()
    c0052 ..> c0053 : save() calls quote()
    c0052 ..> c0061 : 2 relationships (see list)
    c0052 ..> c0062 : load() calls from_mapping()
    c0052 ..> c0121 : 2 relationships (see list)
    c0054 ..> c0000 : _hold_directory() calls close()
    c0054 ..> c0054 : hold() calls _hold_directory()
    c0054 ..> c0121 : _hold_directory() constructs FactoryError
    c0055 ..> c0000 : close() calls close()
    c0055 ..> c0055 : 3 relationships (see list)
    c0055 ..> c0056 : __init__() constructs _Handler
    c0055 ..> c0057 : __init__() constructs _PrintableFormatter
    c0055 ..> c0060 : __init__() calls private_watch_directory()
    c0057 ..> c0124 : format() calls printable()
    c0058 ..> c0000 : 5 relationships (see list)
    c0058 ..> c0025 : type in wait
    c0058 ..> c0027 : __init__() calls unknown_status()
    c0058 ..> c0029 : type in __init__
    c0058 ..> c0059 : 3 relationships (see list)
    c0059 ..> c0032 : __enter__() calls listen()
    c0059 ..> c0058 : 2 relationships (see list)
    c0059 ..> c0059 : 9 relationships (see list)
    c0059 ..> c0060 : 7 relationships (see list)
    c0059 ..> c0125 : 2 relationships (see list)
    c0060 ..> c0027 : plain_watch_status() calls unknown_status()
    c0060 ..> c0032 : plain_watch_status() calls connect()
    c0060 ..> c0051 : _read_discovery() calls read()
    c0060 ..> c0059 : 4 relationships (see list)
    c0060 ..> c0060 : 8 relationships (see list)
    c0060 ..> c0121 : private_watch_directory() constructs FactoryError
    c0060 ..> c0125 : 2 relationships (see list)
    c0061 --> c0037 : field discord
    c0061 --> c0063 : field repository
    c0061 --> c0109 : field forgetful
    c0062 ..> c0038 : from_mapping() calls discord_from_mapping()
    c0062 ..> c0061 : 3 relationships (see list)
    c0062 ..> c0062 : from_mapping() calls validate()
    c0062 ..> c0063 : from_mapping() constructs RepositoryReference
    c0062 ..> c0109 : validate() calls validate()
    c0062 ..> c0110 : from_mapping() calls connection_from_mapping()
    c0062 ..> c0121 : 2 relationships (see list)
    c0062 ..> c0128 : 2 relationships (see list)
    c0062 ..> c0136 : from_mapping() constructs TicketSource
    c0063 --> c0136 : field work_source
    c0064 --|> c0066 : inherits
    c0065 --|> c0066 : inherits
    c0066 --|> c0121 : inherits
    c0067 --|> c0066 : inherits
    c0068 --|> c0066 : inherits
    c0069 ..> c0000 : 2 relationships (see list)
    c0069 ..> c0069 : send() calls note()
    c0069 ..> c0070 : 2 relationships (see list)
    c0069 ..> c0121 : 2 relationships (see list)
    c0073 ..> c0072 : type in confirm_plans
    c0073 ..> c0074 : type in confirm
    c0073 ..> c0076 : type in load
    c0075 ..> c0061 : 2 relationships (see list)
    c0076 --> c0072 : field plans
    c0076 --> c0074 : field sets
    c0079 ..> c0025 : type in _post
    c0079 ..> c0029 : type in __init__
    c0079 ..> c0031 : 4 relationships (see list)
    c0079 ..> c0035 : type in _deliver
    c0079 ..> c0040 : type in __init__
    c0079 ..> c0079 : 6 relationships (see list)
    c0079 ..> c0080 : 4 relationships (see list)
    c0079 ..> c0081 : stop() calls stop_reason()
    c0080 ..> c0000 : 4 relationships (see list)
    c0080 ..> c0025 : type in wait
    c0080 ..> c0079 : 4 relationships (see list)
    c0080 ..> c0080 : __init__() constructs _SharedTerminal
    c0082 ..> c0000 : 6 relationships (see list)
    c0082 ..> c0009 : _dispose() calls report()
    c0082 ..> c0049 : 3 relationships (see list)
    c0082 ..> c0059 : 4 relationships (see list)
    c0082 ..> c0066 : 8 relationships (see list)
    c0082 ..> c0069 : 12 relationships (see list)
    c0082 --> c0072 : field finished_plans
    c0082 ..> c0072 : 2 relationships (see list)
    c0082 ..> c0073 : type in __init__
    c0082 --> c0074 : field confirmed
    c0082 ..> c0074 : 3 relationships (see list)
    c0082 ..> c0082 : 35 relationships (see list)
    c0082 ..> c0083 : 7 relationships (see list)
    c0082 ..> c0084 : 6 relationships (see list)
    c0082 ..> c0088 : 9 relationships (see list)
    c0082 ..> c0106 : 8 relationships (see list)
    c0082 ..> c0112 : _check_summaries() constructs PlanningReadError
    c0082 ..> c0121 : type in _read_problem
    c0082 ..> c0131 : _in_scope() calls could_be_key()
    c0082 ..> c0137 : type in __init__
    c0082 ..> c0140 : 4 relationships (see list)
    c0082 ..> c0145 : type in __init__
    c0086 ..> c0085 : validate_cleanup_marker() constructs CleanupMarkerError
    c0086 ..> c0099 : validate_cleanup_marker() calls is_change_request()
    c0086 ..> c0100 : type in validate_cleanup_marker
    c0086 ..> c0101 : type in validate_cleanup_marker
    c0087 ..> c0001 : agree_definition_of_done() calls write()
    c0087 ..> c0047 : 2 relationships (see list)
    c0087 ..> c0051 : 2 relationships (see list)
    c0087 ..> c0061 : type in agree_definition_of_done
    c0087 ..> c0071 : type in agree_definition_of_done
    c0087 ..> c0087 : agree_definition_of_done() calls _deployment_agreement()
    c0087 ..> c0121 : 2 relationships (see list)
    c0088 ..> c0061 : type in __init__
    c0088 ..> c0063 : 3 relationships (see list)
    c0088 ..> c0065 : 2 relationships (see list)
    c0088 ..> c0066 : 5 relationships (see list)
    c0088 ..> c0088 : 2 relationships (see list)
    c0088 ..> c0099 : check_source() calls repository()
    c0088 ..> c0100 : type in check_source
    c0088 ..> c0101 : type in __init__
    c0088 ..> c0106 : ownership() calls tasks()
    c0088 ..> c0111 : type in __init__
    c0088 ..> c0131 : 2 relationships (see list)
    c0088 ..> c0135 : 2 relationships (see list)
    c0088 ..> c0136 : snapshot() constructs TicketSource
    c0088 ..> c0137 : type in __init__
    c0088 ..> c0138 : check_repository() calls origin()
    c0088 ..> c0142 : type in __init__
    c0089 ..> c0007 : initialise() calls save()
    c0089 ..> c0011 : prepare_foreman() calls install()
    c0089 ..> c0015 : prepare_foreman() calls prepare()
    c0089 ..> c0028 : type in __init__
    c0089 ..> c0049 : 2 relationships (see list)
    c0089 ..> c0061 : 6 relationships (see list)
    c0089 ..> c0062 : 3 relationships (see list)
    c0089 ..> c0063 : 2 relationships (see list)
    c0089 ..> c0075 : type in __init__
    c0089 ..> c0077 : type in __init__
    c0089 ..> c0079 : check_foreman() calls check()
    c0089 ..> c0089 : 3 relationships (see list)
    c0089 ..> c0090 : 2 relationships (see list)
    c0089 ..> c0099 : 2 relationships (see list)
    c0089 ..> c0101 : type in __init__
    c0089 ..> c0103 : check_foreman() calls login()
    c0089 ..> c0109 : 2 relationships (see list)
    c0089 ..> c0113 : type in __init__
    c0089 ..> c0121 : 5 relationships (see list)
    c0089 ..> c0131 : 4 relationships (see list)
    c0089 ..> c0133 : 2 relationships (see list)
    c0089 ..> c0136 : 3 relationships (see list)
    c0089 ..> c0137 : type in __init__
    c0089 ..> c0138 : 3 relationships (see list)
    c0089 ..> c0142 : type in __init__
    c0090 ..> c0011 : 3 relationships (see list)
    c0090 ..> c0077 : 2 relationships (see list)
    c0091 ..> c0059 : recover() calls snapshot()
    c0091 ..> c0061 : type in __init__
    c0091 ..> c0063 : 3 relationships (see list)
    c0091 ..> c0064 : preflight() constructs IntakeProblem
    c0091 ..> c0066 : 8 relationships (see list)
    c0091 ..> c0067 : 5 relationships (see list)
    c0091 ..> c0068 : 5 relationships (see list)
    c0091 ..> c0079 : check() calls check()
    c0091 ..> c0086 : _ensure_mapping() calls validate_cleanup_marker()
    c0091 ..> c0088 : 11 relationships (see list)
    c0091 ..> c0089 : preflight() calls inspect()
    c0091 ..> c0091 : 22 relationships (see list)
    c0091 ..> c0092 : _initial_mappings() calls worktree_name()
    c0091 ..> c0101 : type in __init__
    c0091 ..> c0106 : 12 relationships (see list)
    c0091 ..> c0111 : type in __init__
    c0091 ..> c0121 : _is_unfinished_factory_plan() constructs FactoryError
    c0091 ..> c0135 : 8 relationships (see list)
    c0091 ..> c0136 : type in _repository
    c0091 ..> c0137 : type in __init__
    c0091 ..> c0140 : 3 relationships (see list)
    c0091 ..> c0142 : type in __init__
    c0091 ..> c0145 : type in __init__
    c0092 ..> c0135 : type in worktree_name
    c0093 ..> c0000 : run() calls start()
    c0093 ..> c0009 : 2 relationships (see list)
    c0093 ..> c0015 : run() calls prepare()
    c0093 ..> c0030 : type in __init__
    c0093 ..> c0039 : type in __init__
    c0093 ..> c0054 : run() calls hold()
    c0093 ..> c0078 : type in __init__
    c0093 ..> c0121 : run() constructs FactoryError
    c0094 --> c0135 : field issue
    c0095 ..> c0000 : 15 relationships (see list)
    c0095 ..> c0009 : 6 relationships (see list)
    c0095 ..> c0015 : _process_issue() calls prepare()
    c0095 ..> c0029 : type in __init__
    c0095 ..> c0031 : _watch() calls online()
    c0095 ..> c0032 : _watch() calls stop()
    c0095 ..> c0040 : type in __init__
    c0095 ..> c0061 : 6 relationships (see list)
    c0095 ..> c0063 : 5 relationships (see list)
    c0095 ..> c0065 : 2 relationships (see list)
    c0095 ..> c0066 : 3 relationships (see list)
    c0095 ..> c0067 : 2 relationships (see list)
    c0095 ..> c0069 : 30 relationships (see list)
    c0095 ..> c0079 : 3 relationships (see list)
    c0095 ..> c0082 : 2 relationships (see list)
    c0095 ..> c0088 : _check_pending_repositories() calls check_repository()
    c0095 ..> c0091 : 5 relationships (see list)
    c0095 ..> c0094 : 13 relationships (see list)
    c0095 ..> c0095 : 36 relationships (see list)
    c0095 ..> c0096 : 21 relationships (see list)
    c0095 ..> c0097 : 2 relationships (see list)
    c0095 ..> c0121 : _read_issues() constructs FactoryError
    c0095 ..> c0130 : 3 relationships (see list)
    c0095 ..> c0131 : _read_issues() calls list_open()
    c0095 ..> c0135 : 15 relationships (see list)
    c0095 ..> c0136 : 8 relationships (see list)
    c0095 ..> c0137 : type in __init__
    c0096 --> c0063 : field pending_repositories
    c0096 --> c0094 : 2 relationships (see list)
    c0096 --> c0135 : field pending_lookup
    c0096 --> c0136 : 2 relationships (see list)
    c0098 ..> c0015 : _setup() calls validate_completion()
    c0098 ..> c0027 : _without_live_plain() calls unknown_status()
    c0098 ..> c0028 : type in __init__
    c0098 ..> c0030 : type in __init__
    c0098 ..> c0049 : _setup() calls load()
    c0098 ..> c0075 : type in __init__
    c0098 ..> c0098 : 3 relationships (see list)
    c0099 ..> c0100 : 3 relationships (see list)
    c0099 ..> c0121 : repository() constructs FactoryError
    c0101 ..> c0100 : 2 relationships (see list)
    c0102 ..> c0010 : uses_browser_login() calls request()
    c0102 ..> c0051 : uses_browser_login() calls read()
    c0102 ..> c0109 : type in uses_browser_login
    c0103 ..> c0103 : 7 relationships (see list)
    c0103 ..> c0104 : 2 relationships (see list)
    c0103 ..> c0109 : 7 relationships (see list)
    c0103 ..> c0121 : 5 relationships (see list)
    c0103 ..> c0127 : 2 relationships (see list)
    c0103 ..> c0130 : command() calls check_watch_stop()
    c0104 ..> c0059 : role_environment() calls update()
    c0104 ..> c0109 : type in role_environment
    c0104 ..> c0122 : role_environment() calls executable_path()
    c0105 ..> c0105 : 6 relationships (see list)
    c0105 ..> c0109 : type in __init__
    c0105 ..> c0121 : _python() constructs FactoryError
    c0105 ..> c0122 : _selected() calls executable_path()
    c0105 ..> c0123 : 7 relationships (see list)
    c0105 ..> c0127 : _python() calls run_owned()
    c0106 ..> c0079 : check() calls check()
    c0106 ..> c0103 : 2 relationships (see list)
    c0106 ..> c0106 : 12 relationships (see list)
    c0106 ..> c0107 : 3 relationships (see list)
    c0106 ..> c0109 : type in __init__
    c0106 ..> c0112 : 4 relationships (see list)
    c0108 ..> c0079 : check() calls check()
    c0108 ..> c0102 : uses_browser_login() calls uses_browser_login()
    c0108 ..> c0103 : 5 relationships (see list)
    c0108 ..> c0108 : 4 relationships (see list)
    c0108 ..> c0109 : 6 relationships (see list)
    c0109 ..> c0109 : validate() calls _validate_server()
    c0109 ..> c0110 : _validate_server() calls loopback_host()
    c0109 ..> c0121 : 2 relationships (see list)
    c0109 ..> c0128 : 2 relationships (see list)
    c0110 ..> c0109 : 3 relationships (see list)
    c0110 ..> c0121 : connection_from_mapping() constructs FactoryError
    c0112 --|> c0121 : inherits
    c0113 ..> c0109 : 6 relationships (see list)
    c0114 ..> c0007 : enter() calls run()
    c0114 ..> c0121 : enter() constructs FactoryError
    c0115 ..> c0116 : 2 relationships (see list)
    c0115 ..> c0121 : install() constructs FactoryError
    c0115 ..> c0122 : absent() calls executable_path()
    c0115 ..> c0123 : 2 relationships (see list)
    c0118 ..> c0000 : __init__() calls __init__()
    c0118 --|> c0121 : inherits
    c0119 ..> c0007 : run_command() calls run()
    c0119 ..> c0118 : run_command() constructs CommandFailed
    c0119 ..> c0121 : run_command() constructs FactoryError
    c0119 ..> c0130 : run_command() calls check_watch_stop()
    c0120 ..> c0120 : find_secret() calls read_env_file()
    c0123 ..> c0051 : install_locks() calls read()
    c0123 ..> c0121 : 6 relationships (see list)
    c0123 ..> c0123 : 4 relationships (see list)
    c0123 ..> c0125 : install_locks() calls write_new()
    c0123 ..> c0127 : 3 relationships (see list)
    c0125 ..> c0000 : 2 relationships (see list)
    c0125 ..> c0001 : 3 relationships (see list)
    c0125 ..> c0049 : read_generated_json() calls load()
    c0125 ..> c0121 : 6 relationships (see list)
    c0125 ..> c0125 : 9 relationships (see list)
    c0127 ..> c0000 : 2 relationships (see list)
    c0127 ..> c0121 : run_owned() constructs FactoryError
    c0127 ..> c0127 : 2 relationships (see list)
    c0127 ..> c0130 : run_owned() calls check_watch_stop()
    c0128 ..> c0121 : nonblank() constructs FactoryError
    c0130 ..> c0129 : watch_stop_scope() constructs WatchStop
    c0131 ..> c0119 : 2 relationships (see list)
    c0131 ..> c0121 : 3 relationships (see list)
    c0131 ..> c0131 : 9 relationships (see list)
    c0131 ..> c0132 : 7 relationships (see list)
    c0131 ..> c0133 : 3 relationships (see list)
    c0131 ..> c0134 : _api() constructs SourceReadError
    c0131 ..> c0135 : 3 relationships (see list)
    c0131 ..> c0136 : 9 relationships (see list)
    c0132 ..> c0134 : 2 relationships (see list)
    c0132 ..> c0136 : type in _malformed
    c0134 ..> c0000 : __init__() calls __init__()
    c0134 --|> c0121 : inherits
    c0135 --> c0136 : field source
    c0137 ..> c0133 : 2 relationships (see list)
    c0137 ..> c0135 : type in list_open
    c0137 ..> c0136 : 5 relationships (see list)
    c0138 ..> c0119 : origin() calls run_command()
    c0138 ..> c0121 : origin() constructs FactoryError
    c0138 ..> c0139 : origin() calls _resolve_repository()
    c0139 ..> c0121 : _resolve_repository() constructs FactoryError
    c0140 ..> c0001 : ensure() calls write()
    c0140 ..> c0053 : _network_git() calls quote()
    c0140 ..> c0069 : begin_cleanup_cycle() calls clear()
    c0140 ..> c0119 : 4 relationships (see list)
    c0140 --> c0121 : field cleanup_defaults
    c0140 ..> c0121 : ensure() constructs FactoryError
    c0140 ..> c0130 : ensure() calls check_watch_stop()
    c0140 ..> c0140 : 35 relationships (see list)
    c0140 ..> c0141 : _repository_entries() calls _worktree_entries()
    c0140 ..> c0143 : 14 relationships (see list)
    c0140 ..> c0144 : 6 relationships (see list)
    c0143 ..> c0000 : __init__() calls __init__()
    c0143 --|> c0121 : inherits
    c0144 --|> c0121 : inherits
```

## Source index

- c0000: `BorrowedForemanTerminal` —
  `src/forgetful_factory/agents/adapters/agentshell/borrowed_terminal.py`:11
- c0001: `CopiedStderr` — `src/forgetful_factory/agents/adapters/agentshell/controller.py`:387
- c0002: `SessionState` — `src/forgetful_factory/agents/adapters/agentshell/controller.py`:160
- c0003: `_UncachedLoader` — `src/forgetful_factory/agents/adapters/agentshell/controller.py`:136
- c0004: `src/forgetful_factory/agents/adapters/agentshell/controller.py` —
  `src/forgetful_factory/agents/adapters/agentshell/controller.py`:1
- c0005: `src/forgetful_factory/agents/adapters/agentshell/foreman_runtime.py` —
  `src/forgetful_factory/agents/adapters/agentshell/foreman_runtime.py`:1
- c0006: `src/forgetful_factory/agents/adapters/agentshell/model_catalog.py` —
  `src/forgetful_factory/agents/adapters/agentshell/model_catalog.py`:1
- c0007: `ForemanOwner` — `src/forgetful_factory/agents/adapters/agentshell/owner.py`:104
- c0008: `src/forgetful_factory/agents/adapters/agentshell/owner.py` —
  `src/forgetful_factory/agents/adapters/agentshell/owner.py`:1
- c0009: `AgentShellOwner` — `src/forgetful_factory/agents/adapters/agentshell/owner_client.py`:180
- c0010: `src/forgetful_factory/agents/adapters/agentshell/owner_client.py` —
  `src/forgetful_factory/agents/adapters/agentshell/owner_client.py`:1
- c0011: `AgentShellRuntimeInstall` —
  `src/forgetful_factory/agents/adapters/agentshell/runtime_install.py`:24
- c0012: `AgentShellTerminal` — `src/forgetful_factory/agents/adapters/agentshell/terminal.py`:19
- c0013: `src/forgetful_factory/agents/adapters/agentshell/tmux_host.py` —
  `src/forgetful_factory/agents/adapters/agentshell/tmux_host.py`:1
- c0014: `src/forgetful_factory/agents/adapters/pi/agent_definitions.py` —
  `src/forgetful_factory/agents/adapters/pi/agent_definitions.py`:1
- c0015: `PiAgentTeam` — `src/forgetful_factory/agents/adapters/pi/agent_team.py`:46
- c0016: `CoordinatorProfiles` —
  `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py`:29
- c0017: `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py` —
  `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py`:1
- c0018: `src/forgetful_factory/agents/adapters/pi/native_home.py` —
  `src/forgetful_factory/agents/adapters/pi/native_home.py`:1
- c0019: `ResourceUpdate` — `src/forgetful_factory/agents/adapters/pi/role_resources.py`:39
- c0020: `src/forgetful_factory/agents/adapters/pi/role_resources.py` —
  `src/forgetful_factory/agents/adapters/pi/role_resources.py`:1
- c0021: `PiInstall` — `src/forgetful_factory/agents/adapters/pi/runtime_install.py`:22
- c0022: `src/forgetful_factory/agents/adapters/pi/selected_skills.py` —
  `src/forgetful_factory/agents/adapters/pi/selected_skills.py`:1
- c0023: `WorkerProfiles` — `src/forgetful_factory/agents/adapters/pi/worker_profiles.py`:16
- c0024: `AgentShellLifecycleDeadlines` — `src/forgetful_factory/agents/model.py`:145
- c0025: `ForemanReply` — `src/forgetful_factory/agents/model.py`:9
- c0026: `InitialAgentChoices` — `src/forgetful_factory/agents/model.py`:17
- c0027: `src/forgetful_factory/agents/model.py` — `src/forgetful_factory/agents/model.py`:1
- c0028: `AgentTeam` — `src/forgetful_factory/agents/ports.py`:38
- c0029: `ForemanTerminal` — `src/forgetful_factory/agents/ports.py`:9
- c0030: `PersistentForeman` — `src/forgetful_factory/agents/ports.py`:22
- c0031: `DiscordLink` — `src/forgetful_factory/channels/adapters/discord/link.py`:25
- c0032: `Relay` — `src/forgetful_factory/channels/adapters/discord/relay.py`:78
- c0033: `src/forgetful_factory/channels/adapters/discord/relay.py` —
  `src/forgetful_factory/channels/adapters/discord/relay.py`:1
- c0034: `TerminalChannel` — `src/forgetful_factory/channels/adapters/terminal.py`:8
- c0035: `ChatMessage` — `src/forgetful_factory/channels/model.py`:22
- c0036: `Delivery` — `src/forgetful_factory/channels/model.py`:13
- c0037: `DiscordSettings` — `src/forgetful_factory/channels/model.py`:29
- c0038: `src/forgetful_factory/channels/model.py` — `src/forgetful_factory/channels/model.py`:1
- c0039: `Channel` — `src/forgetful_factory/channels/ports.py`:6
- c0040: `ChatChannel` — `src/forgetful_factory/channels/ports.py`:16
- c0041: `src/forgetful_factory/cli/bootstrap.py` — `src/forgetful_factory/cli/bootstrap.py`:1
- c0042: `DeadlinePolicy` — `src/forgetful_factory/cli/deadlines.py`:9
- c0043: `_InitialSetupState` — `src/forgetful_factory/cli/main.py`:686
- c0044: `src/forgetful_factory/cli/main.py` — `src/forgetful_factory/cli/main.py`:1
- c0045: `src/forgetful_factory/cli/numbered_selection.py` —
  `src/forgetful_factory/cli/numbered_selection.py`:1
- c0046: `src/forgetful_factory/cli/resource_update.py` —
  `src/forgetful_factory/cli/resource_update.py`:1
- c0047: `WatchOutput` — `src/forgetful_factory/cli/watch_output.py`:12
- c0048: `src/forgetful_factory/configuration.py` — `src/forgetful_factory/configuration.py`:1
- c0049: `FileCleanupReceipts` — `src/forgetful_factory/factory/adapters/cleanup_receipts.py`:60
- c0050: `src/forgetful_factory/factory/adapters/cleanup_receipts.py` —
  `src/forgetful_factory/factory/adapters/cleanup_receipts.py`:1
- c0051: `MarkdownAgreement` — `src/forgetful_factory/factory/adapters/markdown_agreement.py`:7
- c0052: `TomlConfigurationStore` —
  `src/forgetful_factory/factory/adapters/toml_configuration.py`:21
- c0053: `src/forgetful_factory/factory/adapters/toml_configuration.py` —
  `src/forgetful_factory/factory/adapters/toml_configuration.py`:1
- c0054: `WorkspaceWatchLease` — `src/forgetful_factory/factory/adapters/watch_lease.py`:10
- c0055: `WatchLog` — `src/forgetful_factory/factory/adapters/watch_log.py`:26
- c0056: `_Handler` — `src/forgetful_factory/factory/adapters/watch_log.py`:14
- c0057: `_PrintableFormatter` — `src/forgetful_factory/factory/adapters/watch_log.py`:21
- c0058: `ObservedTerminal` — `src/forgetful_factory/factory/adapters/watch_status.py`:253
- c0059: `PlainWatchObservation` — `src/forgetful_factory/factory/adapters/watch_status.py`:135
- c0060: `src/forgetful_factory/factory/adapters/watch_status.py` —
  `src/forgetful_factory/factory/adapters/watch_status.py`:1
- c0061: `FactoryConfiguration` — `src/forgetful_factory/factory/model/configuration.py`:15
- c0062: `src/forgetful_factory/factory/model/configuration.py` —
  `src/forgetful_factory/factory/model/configuration.py`:1
- c0063: `RepositoryReference` — `src/forgetful_factory/factory/model/repositories.py`:7
- c0064: `IntakeProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:164
- c0065: `RepositoryProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:160
- c0066: `ScaffoldProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:140
- c0067: `ScaffoldReadProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:156
- c0068: `UncertainScaffold` — `src/forgetful_factory/factory/model/watcher_problems.py`:168
- c0069: `WatcherAlerts` — `src/forgetful_factory/factory/model/watcher_problems.py`:172
- c0070: `src/forgetful_factory/factory/model/watcher_problems.py` —
  `src/forgetful_factory/factory/model/watcher_problems.py`:1
- c0071: `AgreementStore` — `src/forgetful_factory/factory/ports.py`:65
- c0072: `CleanupPlan` — `src/forgetful_factory/factory/ports.py`:39
- c0073: `CleanupReceipts` — `src/forgetful_factory/factory/ports.py`:53
- c0074: `CleanupSet` — `src/forgetful_factory/factory/ports.py`:21
- c0075: `ConfigurationStore` — `src/forgetful_factory/factory/ports.py`:10
- c0076: `FinishedCleanup` — `src/forgetful_factory/factory/ports.py`:48
- c0077: `ToolInstaller` — `src/forgetful_factory/factory/ports.py`:81
- c0078: `WatchLease` — `src/forgetful_factory/factory/ports.py`:16
- c0079: `ChatRelay` — `src/forgetful_factory/factory/services/chat_relay.py`:29
- c0080: `_SharedTerminal` — `src/forgetful_factory/factory/services/chat_relay.py`:161
- c0081: `src/forgetful_factory/factory/services/chat_relay.py` —
  `src/forgetful_factory/factory/services/chat_relay.py`:1
- c0082: `CleanupCompleted` — `src/forgetful_factory/factory/services/cleanup_completed.py`:39
- c0083: `CompletedWork` — `src/forgetful_factory/factory/services/cleanup_completed.py`:24
- c0084: `src/forgetful_factory/factory/services/cleanup_completed.py` —
  `src/forgetful_factory/factory/services/cleanup_completed.py`:1
- c0085: `CleanupMarkerError` — `src/forgetful_factory/factory/services/cleanup_marker.py`:11
- c0086: `src/forgetful_factory/factory/services/cleanup_marker.py` —
  `src/forgetful_factory/factory/services/cleanup_marker.py`:1
- c0087: `src/forgetful_factory/factory/services/definition_of_done.py` —
  `src/forgetful_factory/factory/services/definition_of_done.py`:1
- c0088: `FactoryRecords` — `src/forgetful_factory/factory/services/factory_records.py`:17
- c0089: `InitialiseFactory` — `src/forgetful_factory/factory/services/initialise_factory.py`:37
- c0090: `src/forgetful_factory/factory/services/initialise_factory.py` —
  `src/forgetful_factory/factory/services/initialise_factory.py`:1
- c0091: `ScaffoldIssue` — `src/forgetful_factory/factory/services/scaffold_issue.py`:38
- c0092: `src/forgetful_factory/factory/services/scaffold_issue.py` —
  `src/forgetful_factory/factory/services/scaffold_issue.py`:1
- c0093: `StartForeman` — `src/forgetful_factory/factory/services/start_foreman.py`:14
- c0094: `BlockedWork` — `src/forgetful_factory/factory/services/watch_factory.py`:29
- c0095: `WatchFactory` — `src/forgetful_factory/factory/services/watch_factory.py`:63
- c0096: `_WatchState` — `src/forgetful_factory/factory/services/watch_factory.py`:40
- c0097: `_WorkAction` — `src/forgetful_factory/factory/services/watch_factory.py`:56
- c0098: `WatchStatus` — `src/forgetful_factory/factory/services/watch_status.py`:10
- c0099: `GitHubForge` — `src/forgetful_factory/forge/adapters/github.py`:8
- c0100: `RepositoryRef` — `src/forgetful_factory/forge/model.py`:6
- c0101: `Forge` — `src/forgetful_factory/forge/ports.py`:6
- c0102: `src/forgetful_factory/planning/adapters/forgetful/authentication.py` —
  `src/forgetful_factory/planning/adapters/forgetful/authentication.py`:1
- c0103: `AgentForgetfulConnection` —
  `src/forgetful_factory/planning/adapters/forgetful/connection.py`:59
- c0104: `src/forgetful_factory/planning/adapters/forgetful/connection.py` —
  `src/forgetful_factory/planning/adapters/forgetful/connection.py`:1
- c0105: `ForgetfulInstall` — `src/forgetful_factory/planning/adapters/forgetful/install.py`:26
- c0106: `ForgetfulPlanStore` — `src/forgetful_factory/planning/adapters/forgetful/plan_store.py`:13
- c0107: `src/forgetful_factory/planning/adapters/forgetful/plan_store.py` —
  `src/forgetful_factory/planning/adapters/forgetful/plan_store.py`:1
- c0108: `ForgetfulSetup` — `src/forgetful_factory/planning/adapters/forgetful/setup.py`:9
- c0109: `ForgetfulConnection` — `src/forgetful_factory/planning/model.py`:13
- c0110: `src/forgetful_factory/planning/model.py` — `src/forgetful_factory/planning/model.py`:1
- c0111: `PlanStore` — `src/forgetful_factory/planning/ports.py`:11
- c0112: `PlanningReadError` — `src/forgetful_factory/planning/ports.py`:7
- c0113: `PlanningSetup` — `src/forgetful_factory/planning/ports.py`:38
- c0114: `TmuxHost` — `src/forgetful_factory/runtime/adapters/tmux.py`:28
- c0115: `TmuxInstall` — `src/forgetful_factory/runtime/adapters/tmux.py`:54
- c0116: `src/forgetful_factory/runtime/adapters/tmux.py` —
  `src/forgetful_factory/runtime/adapters/tmux.py`:1
- c0117: `SessionHost` — `src/forgetful_factory/runtime/ports.py`:4
- c0118: `CommandFailed` — `src/forgetful_factory/shared/command.py`:7
- c0119: `src/forgetful_factory/shared/command.py` — `src/forgetful_factory/shared/command.py`:1
- c0120: `src/forgetful_factory/shared/env_file.py` — `src/forgetful_factory/shared/env_file.py`:1
- c0121: `FactoryError` — `src/forgetful_factory/shared/errors.py`:1
- c0122: `src/forgetful_factory/shared/executables.py` —
  `src/forgetful_factory/shared/executables.py`:1
- c0123: `src/forgetful_factory/shared/installation.py` —
  `src/forgetful_factory/shared/installation.py`:1
- c0124: `src/forgetful_factory/shared/printable.py` — `src/forgetful_factory/shared/printable.py`:1
- c0125: `src/forgetful_factory/shared/resource_files.py` —
  `src/forgetful_factory/shared/resource_files.py`:1
- c0126: `src/forgetful_factory/shared/resources.py` — `src/forgetful_factory/shared/resources.py`:1
- c0127: `src/forgetful_factory/shared/sensitive_command.py` —
  `src/forgetful_factory/shared/sensitive_command.py`:1
- c0128: `src/forgetful_factory/shared/validation.py` —
  `src/forgetful_factory/shared/validation.py`:1
- c0129: `WatchStop` — `src/forgetful_factory/shared/watch_stop.py`:8
- c0130: `src/forgetful_factory/shared/watch_stop.py` —
  `src/forgetful_factory/shared/watch_stop.py`:1
- c0131: `GitHubTicketing` — `src/forgetful_factory/ticketing/adapters/github.py`:49
- c0132: `src/forgetful_factory/ticketing/adapters/github.py` —
  `src/forgetful_factory/ticketing/adapters/github.py`:1
- c0133: `Label` — `src/forgetful_factory/ticketing/model.py`:33
- c0134: `SourceReadError` — `src/forgetful_factory/ticketing/model.py`:11
- c0135: `Ticket` — `src/forgetful_factory/ticketing/model.py`:38
- c0136: `TicketSource` — `src/forgetful_factory/ticketing/model.py`:22
- c0137: `Ticketing` — `src/forgetful_factory/ticketing/ports.py`:6
- c0138: `GitRepositories` — `src/forgetful_factory/workspace/adapters/git/repositories.py`:15
- c0139: `src/forgetful_factory/workspace/adapters/git/repositories.py` —
  `src/forgetful_factory/workspace/adapters/git/repositories.py`:1
- c0140: `GitWorktrees` — `src/forgetful_factory/workspace/adapters/git/worktrees.py`:33
- c0141: `src/forgetful_factory/workspace/adapters/git/worktrees.py` —
  `src/forgetful_factory/workspace/adapters/git/worktrees.py`:1
- c0142: `LocalRepositories` — `src/forgetful_factory/workspace/ports.py`:8
- c0143: `WorktreeProblem` — `src/forgetful_factory/workspace/ports.py`:18
- c0144: `WorktreeReadError` — `src/forgetful_factory/workspace/ports.py`:14
- c0145: `Worktrees` — `src/forgetful_factory/workspace/ports.py`:27

## Relationships

- c0000 ..> c0000: `send() calls _request()`
- c0000 ..> c0000: `start() calls _request()`
- c0000 ..> c0012: `close() calls close()`
- c0000 ..> c0025: `type in wait`
- c0000 ..> c0121: `_request() constructs FactoryError`
- c0000 ..> c0121: `wait() constructs FactoryError`
- c0000 ..> c0130: `_request() calls check_watch_stop()`
- c0000 ..> c0130: `wait() calls check_watch_stop()`
- c0001 ..> c0000: `write() calls close()`
- c0001 ..> c0051: `write() calls write()`
- c0004 ..> c0000: `close_session() calls close()`
- c0004 ..> c0000: `control() calls close()`
- c0004 ..> c0000: `control() calls wait()`
- c0004 ..> c0000: `resume_exit_observation() calls wait()`
- c0004 ..> c0000: `supervise_session() calls wait()`
- c0004 ..> c0002: `serve() constructs SessionState`
- c0004 ..> c0003: `load_host() constructs _UncachedLoader`
- c0004 ..> c0004: `become_ready() calls ready()`
- c0004 ..> c0004: `build_shell() calls runtime()`
- c0004 ..> c0004: `control() calls serve()`
- c0004 ..> c0004: `interact() calls become_ready()`
- c0004 ..> c0004: `interact() calls cancel_tasks()`
- c0004 ..> c0004: `interact() calls forward_replies()`
- c0004 ..> c0004: `interact() calls send_line()`
- c0004 ..> c0004: `main() calls control()`
- c0004 ..> c0004: `open_session() calls capture_worker()`
- c0004 ..> c0004: `replace_failed_exit_task() calls resume_exit_observation()`
- c0004 ..> c0004: `serve() calls build_shell()`
- c0004 ..> c0004: `serve() calls close_session()`
- c0004 ..> c0004: `serve() calls load_host()`
- c0004 ..> c0004: `serve() calls open_session()`
- c0004 ..> c0004: `serve() calls supervise_session()`
- c0004 ..> c0004: `serve() calls validate_launch_config()`
- c0004 ..> c0004: `supervise_session() calls cancel_tasks()`
- c0004 ..> c0004: `supervise_session() calls interact()`
- c0004 ..> c0004: `supervise_session() calls replace_failed_exit_task()`
- c0004 ..> c0004: `supervise_session() calls worker_exited()`
- c0004 ..> c0013: `capture_worker() calls pin_worker()`
- c0004 ..> c0013: `supervise_session() calls retain_identity()`
- c0004 ..> c0106: `control() calls create_task()`
- c0004 ..> c0106: `interact() calls create_task()`
- c0004 ..> c0106: `main() calls create_task()`
- c0004 ..> c0106: `replace_failed_exit_task() calls create_task()`
- c0004 ..> c0106: `supervise_session() calls create_task()`
- c0005 ..> c0001: `factory_launcher() calls write()`
- c0005 ..> c0005: `factory_launcher() calls runtime_directory()`
- c0005 ..> c0053: `factory_launcher() calls quote()`
- c0005 ..> c0121: `factory_launcher() constructs FactoryError`
- c0005 ..> c0121: `runtime_directory() constructs FactoryError`
- c0005 ..> c0125: `runtime_directory() calls check_real_path()`
- c0006 ..> c0015: `main() calls list_models()`
- c0007 ..> c0000: `_await_readiness() calls wait()`
- c0007 ..> c0000: `_cleanup() calls close()`
- c0007 ..> c0000: `_close_controller() calls close()`
- c0007 ..> c0000: `_close_controller() calls wait()`
- c0007 ..> c0000: `_complete_handover() calls close()`
- c0007 ..> c0000: `control() calls close()`
- c0007 ..> c0000: `reap_watcher() calls wait()`
- c0007 ..> c0000: `relay() calls close()`
- c0007 ..> c0000: `run() calls close()`
- c0007 ..> c0000: `run() calls wait()`
- c0007 ..> c0000: `start_watcher() calls close()`
- c0007 ..> c0001: `_complete_handover() calls write()`
- c0007 ..> c0001: `_relay_request() calls write()`
- c0007 ..> c0001: `_start_controller() calls write()`
- c0007 ..> c0001: `control() calls write()`
- c0007 ..> c0001: `relay() calls write()`
- c0007 ..> c0001: `run() calls write()`
- c0007 ..> c0007: `_apply_controller_event() calls _apply_controller_problem()`
- c0007 ..> c0007: `_apply_controller_event() calls save()`
- c0007 ..> c0007: `_apply_controller_problem() calls save()`
- c0007 ..> c0007: `_apply_controller_problem() calls stop_watcher()`
- c0007 ..> c0007: `_cleanup() calls _close_controller()`
- c0007 ..> c0007: `_cleanup() calls _remove_control_socket()`
- c0007 ..> c0007: `_cleanup() calls stop_watcher()`
- c0007 ..> c0007: `_close_controller() calls save()`
- c0007 ..> c0007: `_finish_observation() calls save()`
- c0007 ..> c0007: `_reject_controller_event() calls save()`
- c0007 ..> c0007: `_reject_controller_event() calls stop_watcher()`
- c0007 ..> c0007: `_start_controller() calls observe()`
- c0007 ..> c0007: `control() calls start_watcher()`
- c0007 ..> c0007: `control() calls stop_watcher()`
- c0007 ..> c0007: `observe() calls _apply_controller_event()`
- c0007 ..> c0007: `observe() calls _finish_observation()`
- c0007 ..> c0007: `observe() calls _reject_controller_event()`
- c0007 ..> c0007: `observe() calls _validate_readiness()`
- c0007 ..> c0007: `relay() calls _relay_request()`
- c0007 ..> c0007: `run() calls _await_readiness()`
- c0007 ..> c0007: `run() calls _cleanup()`
- c0007 ..> c0007: `run() calls _complete_handover()`
- c0007 ..> c0007: `run() calls _start_controller()`
- c0007 ..> c0007: `run() calls save()`
- c0007 ..> c0007: `start_watcher() calls reap_watcher()`
- c0007 ..> c0007: `start_watcher() calls relay()`
- c0007 ..> c0007: `start_watcher() calls stop_watcher()`
- c0007 ..> c0008: `observe() calls _controller_event()`
- c0007 ..> c0008: `relay() calls _watcher_request()`
- c0007 ..> c0024: `__init__() constructs AgentShellLifecycleDeadlines`
- c0007 ..> c0024: `_start_controller() constructs AgentShellLifecycleDeadlines`
- c0007 ..> c0053: `_apply_controller_problem() calls quote()`
- c0007 ..> c0106: `_start_controller() calls create_task()`
- c0007 ..> c0106: `start_watcher() calls create_task()`
- c0007 ..> c0121: `_apply_controller_problem() constructs FactoryError`
- c0007 ..> c0121: `_await_readiness() constructs FactoryError`
- c0007 ..> c0121: `_complete_handover() constructs FactoryError`
- c0007 ..> c0121: `_finish_observation() constructs FactoryError`
- c0007 ..> c0121: `_reject_controller_event() constructs FactoryError`
- c0007 ..> c0121: `_relay_request() constructs FactoryError`
- c0007 ..> c0121: `control() constructs FactoryError`
- c0007 ..> c0121: `observe() constructs FactoryError`
- c0007 ..> c0121: `reap_watcher() constructs FactoryError`
- c0007 ..> c0121: `start_watcher() constructs FactoryError`
- c0007 ..> c0125: `save() calls replace_generated_json()`
- c0008 ..> c0000: `_acquire_owner_lock() calls close()`
- c0008 ..> c0000: `_prepare_owner_startup() calls close()`
- c0008 ..> c0000: `entrypoint() calls close()`
- c0008 ..> c0005: `_prepare_owner_startup() calls runtime_directory()`
- c0008 ..> c0007: `entrypoint() calls run()`
- c0008 ..> c0007: `main() calls run()`
- c0008 ..> c0007: `main() constructs ForemanOwner`
- c0008 ..> c0008: `_controller_event() calls _validate_target()`
- c0008 ..> c0008: `_prepare_owner_startup() calls _acquire_owner_lock()`
- c0008 ..> c0008: `entrypoint() calls _prepare_owner_startup()`
- c0008 ..> c0008: `entrypoint() calls _report_startup_error()`
- c0008 ..> c0008: `entrypoint() calls main()`
- c0008 ..> c0010: `_prepare_owner_startup() calls read_state()`
- c0008 ..> c0053: `_acquire_owner_lock() calls quote()`
- c0008 ..> c0106: `main() calls create_task()`
- c0008 ..> c0121: `_acquire_owner_lock() constructs FactoryError`
- c0008 ..> c0121: `_prepare_owner_startup() constructs FactoryError`
- c0008 ..> c0121: `_watcher_request() constructs FactoryError`
- c0009 ..> c0010: `report() calls read_state()`
- c0009 ..> c0010: `report() calls request()`
- c0009 ..> c0010: `saved() calls read_state()`
- c0009 ..> c0010: `start() calls start_owner()`
- c0009 ..> c0010: `status() calls request()`
- c0009 ..> c0024: `__init__() constructs AgentShellLifecycleDeadlines`
- c0009 ..> c0024: `type in __init__`
- c0009 ..> c0027: `report() calls unknown_status()`
- c0009 ..> c0053: `report() calls quote()`
- c0009 ..> c0117: `type in __init__`
- c0010 ..> c0000: `start_owner() calls close()`
- c0010 ..> c0000: `start_owner() calls wait()`
- c0010 ..> c0005: `read_state() calls runtime_directory()`
- c0010 ..> c0005: `request() calls runtime_directory()`
- c0010 ..> c0005: `start_owner() calls runtime_directory()`
- c0010 ..> c0007: `start_owner() calls run()`
- c0010 ..> c0010: `request() calls _reply()`
- c0010 ..> c0010: `request() calls read_state()`
- c0010 ..> c0010: `start_owner() calls _reply()`
- c0010 ..> c0024: `start_owner() constructs AgentShellLifecycleDeadlines`
- c0010 ..> c0024: `type in start_owner`
- c0010 ..> c0032: `request() calls connect()`
- c0010 ..> c0053: `request() calls quote()`
- c0010 ..> c0114: `start_owner() calls spec()`
- c0010 ..> c0117: `type in start_owner`
- c0010 ..> c0121: `_reply() constructs FactoryError`
- c0010 ..> c0121: `read_state() constructs FactoryError`
- c0010 ..> c0121: `request() constructs FactoryError`
- c0010 ..> c0121: `start_owner() constructs FactoryError`
- c0010 ..> c0125: `read_state() calls read_generated_json()`
- c0011 ..> c0011: `install() calls _inputs()`
- c0011 ..> c0011: `ready() calls _inputs()`
- c0011 ..> c0011: `unready() calls ready()`
- c0011 ..> c0121: `install() constructs FactoryError`
- c0011 ..> c0123: `install() calls check_uv()`
- c0011 ..> c0123: `install() calls no_installer()`
- c0011 ..> c0123: `install() calls run_install()`
- c0011 ..> c0123: `install() calls sync_fingerprint()`
- c0011 ..> c0123: `ready() calls runtime_ready()`
- c0012 ..> c0000: `close() calls close()`
- c0012 ..> c0000: `start() calls start()`
- c0012 ..> c0001: `_write() calls write()`
- c0012 ..> c0012: `_read() calls _expect()`
- c0012 ..> c0012: `_read() calls _receive()`
- c0012 ..> c0012: `_read() calls _take()`
- c0012 ..> c0012: `send() calls _read()`
- c0012 ..> c0012: `send() calls _write()`
- c0012 ..> c0012: `start() calls _read()`
- c0012 ..> c0012: `start() calls _write()`
- c0012 ..> c0012: `start() calls close()`
- c0012 ..> c0012: `wait() calls _expect()`
- c0012 ..> c0012: `wait() calls _receive()`
- c0012 ..> c0012: `wait() calls _take()`
- c0012 ..> c0024: `__init__() constructs AgentShellLifecycleDeadlines`
- c0012 ..> c0024: `type in __init__`
- c0012 --> c0025: `field received`
- c0012 ..> c0025: `_take() constructs ForemanReply`
- c0012 ..> c0025: `type in wait`
- c0012 ..> c0034: `startup_hint() calls how_to_reach()`
- c0012 ..> c0039: `type in __init__`
- c0012 ..> c0051: `_receive() calls read()`
- c0012 ..> c0114: `start() calls spec()`
- c0012 ..> c0117: `type in __init__`
- c0012 ..> c0121: `_expect() constructs FactoryError`
- c0012 ..> c0121: `_read() constructs FactoryError`
- c0012 ..> c0121: `_receive() constructs FactoryError`
- c0012 ..> c0121: `_take() constructs FactoryError`
- c0012 ..> c0121: `_write() constructs FactoryError`
- c0012 ..> c0121: `close() constructs FactoryError`
- c0012 ..> c0121: `start() constructs FactoryError`
- c0012 ..> c0130: `_read() calls check_watch_stop()`
- c0012 ..> c0130: `_write() calls check_watch_stop()`
- c0012 ..> c0130: `wait() calls check_watch_stop()`
- c0013 ..> c0000: `pin_worker() calls close()`
- c0014 ..> c0014: `_validate_agent() calls _local_selection()`
- c0014 ..> c0014: `_validate_roster() calls _local_selection()`
- c0014 ..> c0014: `_validate_roster() calls relative_path()`
- c0014 ..> c0014: `foreman_launch() calls read_definition()`
- c0014 ..> c0014: `foreman_launch() calls relative_path()`
- c0014 ..> c0014: `read_definition() calls _validate_agent()`
- c0014 ..> c0014: `read_definition() calls _validate_resources()`
- c0014 ..> c0014: `read_definition() calls _validate_roster()`
- c0014 ..> c0121: `foreman_launch() constructs FactoryError`
- c0014 ..> c0121: `read_definition() constructs FactoryError`
- c0014 ..> c0128: `_local_selection() calls nonblank()`
- c0014 ..> c0128: `_validate_agent() calls nonblank()`
- c0014 ..> c0128: `foreman_launch() calls nonblank()`
- c0014 ..> c0128: `relative_path() calls nonblank()`
- c0015 ..> c0001: `_protect_runtime() calls write()`
- c0015 ..> c0014: `selected_launch() calls foreman_launch()`
- c0015 ..> c0015: `choose_pi_home() calls pi_home()`
- c0015 ..> c0015: `choose_pi_home() calls require_pi_home()`
- c0015 ..> c0015: `list_models() calls pi_home()`
- c0015 ..> c0015: `list_models() calls require_pi_home()`
- c0015 ..> c0015: `prepare() calls _install_resources()`
- c0015 ..> c0015: `prepare() calls _protect_runtime()`
- c0015 ..> c0015: `prepare() calls save_pi_choice()`
- c0015 ..> c0015: `prepare() calls validate_guidance()`
- c0015 ..> c0015: `prepare_roles() calls list_models()`
- c0015 ..> c0015: `prepare_roles() calls pi_home()`
- c0015 ..> c0015: `prepare_roles() calls prepare()`
- c0015 ..> c0015: `prepare_roles() calls validate_worker_models()`
- c0015 ..> c0015: `record_completion() calls selected_launch()`
- c0015 ..> c0015: `selected_launch() calls validate_setup()`
- c0015 ..> c0015: `validate_guidance() calls _read_guidance()`
- c0015 ..> c0015: `validate_setup() calls pi_home()`
- c0015 ..> c0015: `validate_setup() calls require_pi_home()`
- c0015 ..> c0015: `validate_setup() calls validate_bundled_resources()`
- c0015 ..> c0015: `validate_setup() calls validate_guidance()`
- c0015 ..> c0015: `validate_worker_models() calls list_models()`
- c0015 ..> c0016: `prepare_roles() calls validate_depth()`
- c0015 ..> c0016: `prepare_roles() constructs CoordinatorProfiles`
- c0015 ..> c0016: `validate_setup() calls validate_depth()`
- c0015 ..> c0016: `validate_setup() constructs CoordinatorProfiles`
- c0015 ..> c0018: `pi_home() calls saved_pi_home()`
- c0015 ..> c0020: `_install_resources() calls bundled_files()`
- c0015 ..> c0022: `selected_launch() calls selected_skill_files()`
- c0015 ..> c0026: `type in prepare_roles`
- c0015 ..> c0026: `type in validate_worker_models`
- c0015 ..> c0049: `choose_pi_home() calls confirm()`
- c0015 ..> c0053: `require_pi_home() calls quote()`
- c0015 ..> c0090: `validate_setup() calls missing_tools()`
- c0015 ..> c0104: `list_models() calls role_environment()`
- c0015 ..> c0109: `type in __init__`
- c0015 ..> c0109: `type in list_models`
- c0015 ..> c0109: `type in prepare_roles`
- c0015 ..> c0109: `type in record_completion`
- c0015 ..> c0109: `type in selected_launch`
- c0015 ..> c0109: `type in validate_setup`
- c0015 ..> c0109: `type in validate_worker_models`
- c0015 ..> c0121: `_install_resources() constructs FactoryError`
- c0015 ..> c0121: `_read_guidance() constructs FactoryError`
- c0015 ..> c0121: `choose_pi_home() constructs FactoryError`
- c0015 ..> c0121: `list_models() constructs FactoryError`
- c0015 ..> c0121: `prepare_roles() constructs FactoryError`
- c0015 ..> c0121: `prepare_setup_guidance() constructs FactoryError`
- c0015 ..> c0121: `require_pi_home() constructs FactoryError`
- c0015 ..> c0121: `selected_launch() constructs FactoryError`
- c0015 ..> c0121: `validate_bundled_resources() constructs FactoryError`
- c0015 ..> c0121: `validate_completion() constructs FactoryError`
- c0015 ..> c0121: `validate_guidance() constructs FactoryError`
- c0015 ..> c0121: `validate_setup() constructs FactoryError`
- c0015 ..> c0121: `validate_worker_models() constructs FactoryError`
- c0015 ..> c0122: `require_pi_home() calls executable_path()`
- c0015 ..> c0125: `_install_resources() calls write_new()`
- c0015 ..> c0125: `_protect_runtime() calls write_new()`
- c0015 ..> c0125: `begin_setup() calls remove_generated()`
- c0015 ..> c0125: `prepare() calls write_new()`
- c0015 ..> c0125: `prepare_roles() calls check_real_path()`
- c0015 ..> c0125: `prepare_setup_guidance() calls write_new()`
- c0015 ..> c0125: `record_completion() calls replace_generated_json()`
- c0015 ..> c0125: `save_pi_choice() calls write_json()`
- c0015 ..> c0125: `validate_bundled_resources() calls check_real_path()`
- c0015 ..> c0125: `validate_completion() calls read_generated_json()`
- c0015 ..> c0127: `list_models() calls run_owned()`
- c0016 ..> c0015: `prepare() calls prepare()`
- c0016 ..> c0016: `prepare() calls _write_agent()`
- c0016 ..> c0016: `prepare() calls _write_foreman_memory()`
- c0016 ..> c0016: `prepare() calls validate_guidance()`
- c0016 ..> c0017: `prepare() calls selected_resources()`
- c0016 ..> c0023: `__init__() constructs WorkerProfiles`
- c0016 ..> c0121: `_write_foreman_memory() constructs FactoryError`
- c0016 ..> c0121: `prepare() constructs FactoryError`
- c0016 ..> c0121: `validate_depth() constructs FactoryError`
- c0016 ..> c0121: `validate_guidance() constructs FactoryError`
- c0016 ..> c0125: `_write_agent() calls write_definition()`
- c0016 ..> c0125: `_write_foreman_memory() calls read_generated_json()`
- c0016 ..> c0125: `_write_foreman_memory() calls write_json()`
- c0016 ..> c0125: `prepare() calls check_skill_file()`
- c0016 ..> c0125: `prepare() calls write_new()`
- c0018 ..> c0121: `saved_pi_home() constructs FactoryError`
- c0018 ..> c0125: `saved_pi_home() calls read_generated_json()`
- c0020 ..> c0001: `apply_update() calls write()`
- c0020 ..> c0019: `plan_update() constructs ResourceUpdate`
- c0020 ..> c0019: `type in _back_up`
- c0020 ..> c0019: `type in apply_update`
- c0020 ..> c0019: `type in plan_update`
- c0020 ..> c0020: `apply_update() calls _back_up()`
- c0020 ..> c0020: `bundled_files() calls _digest()`
- c0020 ..> c0020: `plan_update() calls _digest()`
- c0020 ..> c0020: `plan_update() calls bundled_files()`
- c0020 ..> c0051: `bundled_files() calls read()`
- c0020 ..> c0121: `bundled_files() constructs FactoryError`
- c0020 ..> c0121: `plan_update() constructs FactoryError`
- c0020 ..> c0125: `plan_update() calls check_real_path()`
- c0021 ..> c0018: `unready() calls saved_pi_home()`
- c0021 ..> c0021: `unready() calls ready()`
- c0021 ..> c0122: `absent() calls executable_path()`
- c0021 ..> c0122: `unready() calls executable_path()`
- c0021 ..> c0123: `install() calls install_locks()`
- c0021 ..> c0123: `install() calls no_installer()`
- c0021 ..> c0123: `install() calls require_manager()`
- c0021 ..> c0123: `install() calls run_install()`
- c0021 ..> c0123: `ready() calls install_environment()`
- c0021 ..> c0123: `ready() calls sync_fingerprint()`
- c0021 ..> c0127: `ready() calls run_owned()`
- c0022 ..> c0000: `_add_skill_file() calls close()`
- c0022 ..> c0022: `_walk_skill_directory() calls _add_skill_file()`
- c0022 ..> c0022: `selected_skill_files() calls _add_skill_file()`
- c0022 ..> c0022: `selected_skill_files() calls _walk_skill_directory()`
- c0022 ..> c0121: `_add_skill_file() constructs FactoryError`
- c0022 ..> c0121: `_walk_skill_directory() constructs FactoryError`
- c0022 ..> c0121: `selected_skill_files() constructs FactoryError`
- c0023 ..> c0026: `type in prepare`
- c0023 ..> c0059: `prepare() calls update()`
- c0023 ..> c0125: `prepare() calls check_skill_file()`
- c0023 ..> c0125: `prepare() calls write_definition()`
- c0023 ..> c0125: `prepare() calls write_new()`
- c0024 ..> c0128: `__post_init__() calls positive_duration()`
- c0027 ..> c0026: `type in _validate_foreman_memory`
- c0027 ..> c0026: `type in validate_initial_agents`
- c0027 ..> c0026: `type in validate_workers`
- c0027 ..> c0027: `validate_initial_agents() calls _validate_foreman_memory()`
- c0027 ..> c0027: `validate_initial_agents() calls validate_role_app()`
- c0027 ..> c0027: `validate_initial_agents() calls validate_workers()`
- c0027 ..> c0027: `validate_workers() calls validate_role_app()`
- c0027 ..> c0121: `_validate_foreman_memory() constructs FactoryError`
- c0027 ..> c0121: `skill_paths() constructs FactoryError`
- c0027 ..> c0121: `validate_initial_agents() constructs FactoryError`
- c0027 ..> c0121: `validate_role_app() constructs FactoryError`
- c0027 ..> c0121: `validate_workers() constructs FactoryError`
- c0027 ..> c0128: `_validate_foreman_memory() calls nonblank()`
- c0027 ..> c0128: `skill_paths() calls nonblank()`
- c0027 ..> c0128: `validate_initial_agents() calls nonblank()`
- c0027 ..> c0128: `validate_workers() calls nonblank()`
- c0028 ..> c0026: `type in prepare_roles`
- c0028 ..> c0109: `type in list_models`
- c0028 ..> c0109: `type in prepare_roles`
- c0028 ..> c0109: `type in record_completion`
- c0028 ..> c0109: `type in selected_launch`
- c0029 ..> c0025: `type in wait`
- c0031 ..> c0000: `_end() calls wait()`
- c0031 ..> c0000: `_pump() calls send()`
- c0031 ..> c0031: `_end() calls close()`
- c0031 ..> c0031: `_lost() calls _end()`
- c0031 ..> c0031: `_pump() calls _end()`
- c0031 ..> c0031: `_pump() calls _lost()`
- c0031 ..> c0031: `_pump() calls _read()`
- c0031 ..> c0031: `_send() calls _pump()`
- c0031 ..> c0031: `close() calls _end()`
- c0031 ..> c0031: `close() calls _read()`
- c0031 ..> c0031: `close() calls _send()`
- c0031 ..> c0031: `mark() calls _send()`
- c0031 ..> c0031: `online() calls _send()`
- c0031 ..> c0031: `post() calls _send()`
- c0031 ..> c0031: `receive() calls _pump()`
- c0031 ..> c0031: `start() calls _send()`
- c0031 ..> c0031: `start() calls close()`
- c0031 --> c0035: `field inbox`
- c0031 ..> c0035: `_read() constructs ChatMessage`
- c0031 ..> c0035: `type in receive`
- c0031 ..> c0036: `type in mark`
- c0031 ..> c0037: `type in __init__`
- c0031 ..> c0047: `_end() calls warn()`
- c0031 ..> c0047: `_lost() calls warn()`
- c0031 ..> c0047: `_pump() calls warn()`
- c0031 ..> c0047: `_read() calls warn()`
- c0031 ..> c0047: `start() calls warn()`
- c0031 ..> c0120: `start() calls find_secret()`
- c0032 ..> c0000: `__init__() calls __init__()`
- c0032 ..> c0000: `connect() calls close()`
- c0032 ..> c0000: `connect() calls start()`
- c0032 ..> c0000: `post() calls wait()`
- c0032 ..> c0000: `run() calls close()`
- c0032 ..> c0000: `run() calls wait()`
- c0032 ..> c0000: `send() calls send()`
- c0032 ..> c0001: `tell() calls write()`
- c0032 ..> c0032: `connect() calls problem()`
- c0032 ..> c0032: `connected() calls tell()`
- c0032 ..> c0032: `count_missed() calls addressed()`
- c0032 ..> c0032: `count_missed() calls problem()`
- c0032 ..> c0032: `count_missed() calls send()`
- c0032 ..> c0032: `listen() calls problem()`
- c0032 ..> c0032: `listen() calls stop()`
- c0032 ..> c0032: `post() calls count_missed()`
- c0032 ..> c0032: `post() calls problem()`
- c0032 ..> c0032: `problem() calls tell()`
- c0032 ..> c0032: `received() calls addressed()`
- c0032 ..> c0032: `received() calls tell()`
- c0032 ..> c0032: `run() calls connect()`
- c0032 ..> c0032: `run() calls listen()`
- c0032 ..> c0032: `run() calls post()`
- c0032 ..> c0032: `run() calls stop()`
- c0032 ..> c0033: `connect() calls client_type()`
- c0032 ..> c0033: `connect() calls intents()`
- c0032 ..> c0033: `send() calls split_reply()`
- c0032 ..> c0069: `stop() calls clear()`
- c0032 ..> c0106: `run() calls create_task()`
- c0033 ..> c0000: `serve() calls close()`
- c0033 ..> c0001: `serve() calls write()`
- c0033 ..> c0032: `main() calls run()`
- c0033 ..> c0032: `serve() calls run()`
- c0033 ..> c0032: `serve() constructs Relay`
- c0033 ..> c0033: `main() calls serve()`
- c0034 ..> c0114: `how_to_reach() calls how_to_attach()`
- c0034 ..> c0114: `open() calls enter()`
- c0034 ..> c0117: `type in __init__`
- c0038 ..> c0037: `discord_from_mapping() constructs DiscordSettings`
- c0038 ..> c0037: `type in discord_from_mapping`
- c0038 ..> c0037: `type in secret_names`
- c0038 ..> c0121: `discord_from_mapping() constructs FactoryError`
- c0040 ..> c0035: `type in receive`
- c0040 ..> c0036: `type in mark`
- c0041 ..> c0005: `prepare_foreman_launch() calls factory_launcher()`
- c0041 ..> c0009: `build_owner() constructs AgentShellOwner`
- c0041 ..> c0009: `type in build_owner`
- c0041 ..> c0011: `build_tools() constructs AgentShellRuntimeInstall`
- c0041 ..> c0012: `build_watcher() constructs AgentShellTerminal`
- c0041 ..> c0015: `build_team() constructs PiAgentTeam`
- c0041 ..> c0015: `build_watcher() calls managed_memory_notice()`
- c0041 ..> c0015: `prepare_foreman_launch() calls pi_home()`
- c0041 ..> c0015: `prepare_foreman_launch() calls selected_launch()`
- c0041 ..> c0015: `prepare_foreman_launch() calls validate_completion()`
- c0041 ..> c0015: `type in build_team`
- c0041 ..> c0021: `build_tools() constructs PiInstall`
- c0041 ..> c0031: `build_chat() constructs DiscordLink`
- c0041 ..> c0031: `type in build_chat`
- c0041 ..> c0034: `build_channel() constructs TerminalChannel`
- c0041 ..> c0034: `type in build_channel`
- c0041 ..> c0038: `build_team() calls secret_names()`
- c0041 ..> c0038: `prepare_foreman_launch() calls secret_names()`
- c0041 ..> c0041: `build_channel() calls build_host()`
- c0041 ..> c0041: `build_initialiser() calls build_team()`
- c0041 ..> c0041: `build_owner() calls build_host()`
- c0041 ..> c0041: `build_start_foreman() calls build_channel()`
- c0041 ..> c0041: `build_start_foreman() calls build_owner()`
- c0041 ..> c0041: `build_team() calls build_tools()`
- c0041 ..> c0041: `build_watch_status() calls build_owner()`
- c0041 ..> c0041: `build_watch_status() calls build_team()`
- c0041 ..> c0041: `build_watcher() calls build_channel()`
- c0041 ..> c0041: `build_watcher() calls build_chat()`
- c0041 ..> c0041: `build_watcher() calls build_host()`
- c0041 ..> c0041: `build_watcher() calls prepare_foreman_launch()`
- c0041 ..> c0041: `build_watcher() calls select_ticketing()`
- c0041 ..> c0041: `prepare_foreman_launch() calls build_team()`
- c0041 ..> c0042: `build_initialiser() constructs DeadlinePolicy`
- c0041 ..> c0042: `build_owner() constructs DeadlinePolicy`
- c0041 ..> c0042: `build_start_foreman() constructs DeadlinePolicy`
- c0041 ..> c0042: `build_watch_status() constructs DeadlinePolicy`
- c0041 ..> c0042: `build_watcher() constructs DeadlinePolicy`
- c0041 ..> c0042: `type in build_initialiser`
- c0041 ..> c0042: `type in build_owner`
- c0041 ..> c0042: `type in build_start_foreman`
- c0041 ..> c0042: `type in build_watch_status`
- c0041 ..> c0042: `type in build_watcher`
- c0041 ..> c0047: `build_watcher() calls warn()`
- c0041 ..> c0049: `build_watcher() constructs FileCleanupReceipts`
- c0041 ..> c0052: `build_initialiser() constructs TomlConfigurationStore`
- c0041 ..> c0052: `build_watch_status() constructs TomlConfigurationStore`
- c0041 ..> c0054: `build_start_foreman() constructs WorkspaceWatchLease`
- c0041 ..> c0058: `build_watcher() constructs ObservedTerminal`
- c0041 ..> c0061: `type in build_chat`
- c0041 ..> c0061: `type in build_watcher`
- c0041 ..> c0061: `type in prepare_foreman_launch`
- c0041 ..> c0061: `type in select_ticketing`
- c0041 ..> c0082: `build_watcher() constructs CleanupCompleted`
- c0041 ..> c0089: `build_initialiser() constructs InitialiseFactory`
- c0041 ..> c0089: `type in build_initialiser`
- c0041 ..> c0090: `build_team() calls missing_tools()`
- c0041 ..> c0091: `build_watcher() constructs ScaffoldIssue`
- c0041 ..> c0093: `build_start_foreman() constructs StartForeman`
- c0041 ..> c0093: `type in build_start_foreman`
- c0041 ..> c0095: `build_watcher() constructs WatchFactory`
- c0041 ..> c0095: `type in build_watcher`
- c0041 ..> c0098: `build_watch_status() constructs WatchStatus`
- c0041 ..> c0098: `type in build_watch_status`
- c0041 ..> c0099: `build_initialiser() constructs GitHubForge`
- c0041 ..> c0099: `build_watcher() constructs GitHubForge`
- c0041 ..> c0104: `prepare_foreman_launch() calls role_environment()`
- c0041 ..> c0105: `build_tools() constructs ForgetfulInstall`
- c0041 ..> c0106: `build_watcher() constructs ForgetfulPlanStore`
- c0041 ..> c0108: `build_initialiser() constructs ForgetfulSetup`
- c0041 ..> c0109: `type in build_tools`
- c0041 ..> c0114: `build_host() constructs TmuxHost`
- c0041 ..> c0114: `type in build_host`
- c0041 ..> c0115: `build_tools() constructs TmuxInstall`
- c0041 ..> c0121: `build_watcher() constructs FactoryError`
- c0041 ..> c0121: `prepare_foreman_launch() constructs FactoryError`
- c0041 ..> c0121: `select_ticketing() constructs FactoryError`
- c0041 ..> c0131: `build_initialiser() constructs GitHubTicketing`
- c0041 ..> c0131: `build_watcher() calls check_ready()`
- c0041 ..> c0131: `select_ticketing() calls validate_source()`
- c0041 ..> c0137: `type in select_ticketing`
- c0041 ..> c0138: `build_initialiser() constructs GitRepositories`
- c0041 ..> c0138: `build_watcher() constructs GitRepositories`
- c0041 ..> c0140: `build_watcher() constructs GitWorktrees`
- c0042 --> c0024: `field agentshell`
- c0042 ..> c0128: `__post_init__() calls positive_duration()`
- c0043 --> c0061: `field config`
- c0043 --> c0109: `field connection`
- c0044 ..> c0000: `_watch_locked() calls close()`
- c0044 ..> c0000: `_watch_locked() constructs BorrowedForemanTerminal`
- c0044 ..> c0007: `_foreman() calls run()`
- c0044 ..> c0007: `_watch_locked() calls run()`
- c0044 ..> c0009: `_watch_status() calls report()`
- c0044 ..> c0010: `_change_managed_watch() calls request()`
- c0044 ..> c0010: `_finish_existing_setup() calls read_state()`
- c0044 ..> c0010: `_initialise() calls request()`
- c0044 ..> c0010: `_initialise_locked() calls read_state()`
- c0044 ..> c0010: `_launch_setup_foreman() calls start_owner()`
- c0044 ..> c0010: `_offer_factory_launch() calls read_state()`
- c0044 ..> c0010: `_watch_locked() calls read_state()`
- c0044 ..> c0015: `_complete_setup() calls managed_memory_notice()`
- c0044 ..> c0015: `_complete_setup() calls record_completion()`
- c0044 ..> c0015: `_discover_worker_models() calls list_models()`
- c0044 ..> c0015: `_finish_existing_setup() calls choose_pi_home()`
- c0044 ..> c0015: `_finish_existing_setup() calls save_pi_choice()`
- c0044 ..> c0015: `_finish_existing_setup() calls selected_launch()`
- c0044 ..> c0015: `_launch_setup_foreman() calls prepare_setup_guidance()`
- c0044 ..> c0015: `_select_model() calls list_models()`
- c0044 ..> c0015: `_start_initial_setup() calls begin_setup()`
- c0044 ..> c0015: `_start_initial_setup() calls choose_pi_home()`
- c0044 ..> c0015: `_validate_initial_model() calls prepare_roles()`
- c0044 ..> c0026: `_configure_new_factory() constructs InitialAgentChoices`
- c0044 ..> c0026: `type in _configure_new_factory`
- c0044 ..> c0026: `type in _foreman_memory_choices`
- c0044 ..> c0026: `type in _owner_choices`
- c0044 ..> c0026: `type in _prompt_coordinator_choices`
- c0044 ..> c0026: `type in _validate_initial_model`
- c0044 ..> c0026: `type in _worker_choices`
- c0044 ..> c0027: `_start_initial_setup() calls validate_initial_agents()`
- c0044 ..> c0041: `_foreman() calls build_start_foreman()`
- c0044 ..> c0041: `_initialise() calls build_channel()`
- c0044 ..> c0041: `_initialise_locked() calls build_initialiser()`
- c0044 ..> c0041: `_launch_setup_foreman() calls build_host()`
- c0044 ..> c0041: `_launch_setup_foreman() calls prepare_foreman_launch()`
- c0044 ..> c0041: `_watch_locked() calls build_watcher()`
- c0044 ..> c0041: `_watch_status() calls build_watch_status()`
- c0044 ..> c0042: `main() constructs DeadlinePolicy`
- c0044 ..> c0042: `type in _finish_existing_setup`
- c0044 ..> c0042: `type in _foreman`
- c0044 ..> c0042: `type in _initialise`
- c0044 ..> c0042: `type in _initialise_locked`
- c0044 ..> c0042: `type in _start_initial_setup`
- c0044 ..> c0042: `type in _watch`
- c0044 ..> c0042: `type in _watch_locked`
- c0044 ..> c0042: `type in _watch_status`
- c0044 ..> c0042: `type in main`
- c0044 ..> c0043: `_start_initial_setup() constructs _InitialSetupState`
- c0044 ..> c0043: `type in _discover_worker_models`
- c0044 ..> c0043: `type in _validate_initial_model`
- c0044 ..> c0044: `_complete_setup() calls _managed_rest_mapping_available()`
- c0044 ..> c0044: `_configure_new_factory() calls _prepare_foreman()`
- c0044 ..> c0044: `_configure_new_factory() calls _select_model()`
- c0044 ..> c0044: `_configure_new_factory() calls _select_numbered()`
- c0044 ..> c0044: `_configure_new_factory() calls select_repositories()`
- c0044 ..> c0044: `_connection() calls _check_existing_connection()`
- c0044 ..> c0044: `_discover_worker_models() calls _prepare_foreman()`
- c0044 ..> c0044: `_finish_existing_setup() calls _complete_setup()`
- c0044 ..> c0044: `_finish_existing_setup() calls _confirm_pi_home()`
- c0044 ..> c0044: `_finish_existing_setup() calls _connection()`
- c0044 ..> c0044: `_finish_existing_setup() calls _launch_setup_foreman()`
- c0044 ..> c0044: `_foreman_memory_choices() calls _managed_rest_mapping_available()`
- c0044 ..> c0044: `_foreman_memory_choices() calls _select_numbered()`
- c0044 ..> c0044: `_initialise() calls _initialise_locked()`
- c0044 ..> c0044: `_initialise() calls _offer_factory_launch()`
- c0044 ..> c0044: `_initialise_locked() calls _finish_existing_setup()`
- c0044 ..> c0044: `_initialise_locked() calls _start_initial_setup()`
- c0044 ..> c0044: `_initialise_locked() calls _validate_setup_owner()`
- c0044 ..> c0044: `_prompt_coordinator_choices() calls _select_numbered()`
- c0044 ..> c0044: `_prompt_worker() calls _select_numbered()`
- c0044 ..> c0044: `_prompt_workers() calls _prompt_worker()`
- c0044 ..> c0044: `_select_model() calls _print_models()`
- c0044 ..> c0044: `_select_model() calls _select_numbered()`
- c0044 ..> c0044: `_select_project() calls _listed_project_id()`
- c0044 ..> c0044: `_select_setup_route() calls _select_numbered()`
- c0044 ..> c0044: `_start_initial_setup() calls _complete_setup()`
- c0044 ..> c0044: `_start_initial_setup() calls _configure_new_factory()`
- c0044 ..> c0044: `_start_initial_setup() calls _confirm_pi_home()`
- c0044 ..> c0044: `_start_initial_setup() calls _connection()`
- c0044 ..> c0044: `_start_initial_setup() calls _foreman_memory_choices()`
- c0044 ..> c0044: `_start_initial_setup() calls _launch_setup_foreman()`
- c0044 ..> c0044: `_start_initial_setup() calls _owner_choices()`
- c0044 ..> c0044: `_start_initial_setup() calls _research_choices()`
- c0044 ..> c0044: `_start_initial_setup() calls _worker_choices()`
- c0044 ..> c0044: `_validate_initial_model() calls _prepare_foreman()`
- c0044 ..> c0044: `_validate_initial_model() calls _select_model()`
- c0044 ..> c0044: `_validate_initial_model() calls _select_project()`
- c0044 ..> c0044: `_watch() calls _change_managed_watch()`
- c0044 ..> c0044: `_watch() calls _watch_locked()`
- c0044 ..> c0044: `_watch() calls _watch_status()`
- c0044 ..> c0044: `_watch_locked() calls _choose_existing()`
- c0044 ..> c0044: `_worker_choices() calls _prompt_coordinator_choices()`
- c0044 ..> c0044: `_worker_choices() calls _prompt_workers()`
- c0044 ..> c0044: `_worker_choices() calls _select_setup_route()`
- c0044 ..> c0044: `_worker_choices() calls _worker_arguments()`
- c0044 ..> c0044: `main() calls _foreman()`
- c0044 ..> c0044: `main() calls _initialise()`
- c0044 ..> c0044: `main() calls _parse_arguments()`
- c0044 ..> c0044: `main() calls _watch()`
- c0044 ..> c0045: `_select_numbered() calls parse_numbered_selection()`
- c0044 ..> c0046: `main() calls update_resources()`
- c0044 ..> c0047: `_watch_locked() calls stopped()`
- c0044 ..> c0047: `_watch_locked() calls warn()`
- c0044 ..> c0047: `_watch_locked() constructs WatchOutput`
- c0044 ..> c0048: `_watch_locked() calls load_configuration()`
- c0044 ..> c0049: `_initialise_locked() calls load()`
- c0044 ..> c0051: `_finish_existing_setup() constructs MarkdownAgreement`
- c0044 ..> c0051: `_start_initial_setup() constructs MarkdownAgreement`
- c0044 ..> c0053: `_initialise() calls quote()`
- c0044 ..> c0053: `_launch_setup_foreman() calls quote()`
- c0044 ..> c0053: `_select_model() calls quote()`
- c0044 ..> c0053: `_validate_setup_owner() calls quote()`
- c0044 ..> c0053: `_watch_locked() calls quote()`
- c0044 ..> c0054: `_initialise() calls hold()`
- c0044 ..> c0054: `_initialise() constructs WorkspaceWatchLease`
- c0044 ..> c0054: `_watch() calls hold()`
- c0044 ..> c0054: `_watch() constructs WorkspaceWatchLease`
- c0044 ..> c0059: `_prompt_workers() calls update()`
- c0044 ..> c0060: `_watch_locked() calls observe_plain_watch()`
- c0044 ..> c0061: `type in _complete_setup`
- c0044 ..> c0061: `type in _configure_new_factory`
- c0044 ..> c0061: `type in _finish_existing_setup`
- c0044 ..> c0061: `type in _validate_initial_model`
- c0044 ..> c0062: `_connection() calls validate()`
- c0044 ..> c0087: `_finish_existing_setup() calls agree_definition_of_done()`
- c0044 ..> c0087: `_start_initial_setup() calls agree_definition_of_done()`
- c0044 ..> c0089: `_complete_setup() calls check_foreman()`
- c0044 ..> c0089: `_configure_new_factory() calls configure()`
- c0044 ..> c0089: `_configure_new_factory() calls inspect()`
- c0044 ..> c0089: `_finish_existing_setup() calls initialise()`
- c0044 ..> c0089: `_initialise_locked() calls load_existing()`
- c0044 ..> c0089: `_launch_setup_foreman() calls check_foreman()`
- c0044 ..> c0089: `_prepare_foreman() calls prepare_foreman()`
- c0044 ..> c0089: `_start_initial_setup() calls initialise()`
- c0044 ..> c0089: `select_repositories() calls discover()`
- c0044 ..> c0089: `type in _complete_setup`
- c0044 ..> c0089: `type in _configure_new_factory`
- c0044 ..> c0089: `type in _discover_worker_models`
- c0044 ..> c0089: `type in _finish_existing_setup`
- c0044 ..> c0089: `type in _select_project`
- c0044 ..> c0089: `type in _start_initial_setup`
- c0044 ..> c0089: `type in _validate_initial_model`
- c0044 ..> c0089: `type in select_repositories`
- c0044 ..> c0102: `_complete_setup() calls uses_browser_login()`
- c0044 ..> c0103: `_select_project() calls create_project()`
- c0044 ..> c0103: `_select_project() calls projects()`
- c0044 ..> c0109: `_connection() constructs ForgetfulConnection`
- c0044 ..> c0109: `type in _check_existing_connection`
- c0044 ..> c0109: `type in _configure_new_factory`
- c0044 ..> c0109: `type in _connection`
- c0044 ..> c0109: `type in _foreman_memory_choices`
- c0044 ..> c0109: `type in _managed_rest_mapping_available`
- c0044 ..> c0109: `type in _select_project`
- c0044 ..> c0121: `_change_managed_watch() constructs FactoryError`
- c0044 ..> c0121: `_check_existing_connection() constructs FactoryError`
- c0044 ..> c0121: `_choose_existing() constructs FactoryError`
- c0044 ..> c0121: `_configure_new_factory() constructs FactoryError`
- c0044 ..> c0121: `_finish_existing_setup() constructs FactoryError`
- c0044 ..> c0121: `_foreman_memory_choices() constructs FactoryError`
- c0044 ..> c0121: `_initialise() constructs FactoryError`
- c0044 ..> c0121: `_initialise_locked() constructs FactoryError`
- c0044 ..> c0121: `_install_missing() constructs FactoryError`
- c0044 ..> c0121: `_listed_project_id() constructs FactoryError`
- c0044 ..> c0121: `_prompt_coordinator_choices() constructs FactoryError`
- c0044 ..> c0121: `_prompt_worker() constructs FactoryError`
- c0044 ..> c0121: `_select_model() constructs FactoryError`
- c0044 ..> c0121: `_select_project() constructs FactoryError`
- c0044 ..> c0121: `_validate_setup_owner() constructs FactoryError`
- c0044 ..> c0121: `_watch() constructs FactoryError`
- c0044 ..> c0121: `_watch_locked() constructs FactoryError`
- c0044 ..> c0121: `_worker_choices() constructs FactoryError`
- c0044 ..> c0121: `main() constructs FactoryError`
- c0044 ..> c0121: `select_repositories() constructs FactoryError`
- c0044 ..> c0124: `_print_models() calls printable()`
- c0044 ..> c0124: `_select_numbered() calls printable()`
- c0044 ..> c0124: `_select_project() calls printable()`
- c0044 ..> c0124: `main() calls printable()`
- c0044 ..> c0125: `_discover_worker_models() calls check_real_path()`
- c0044 ..> c0130: `_watch_locked() calls watch_stop_scope()`
- c0045 ..> c0121: `parse_numbered_selection() constructs FactoryError`
- c0046 ..> c0004: `update_resources() calls ready()`
- c0046 ..> c0010: `update_resources() calls read_state()`
- c0046 ..> c0011: `update_resources() calls install()`
- c0046 ..> c0011: `update_resources() constructs AgentShellRuntimeInstall`
- c0046 ..> c0015: `update_resources() calls validate_bundled_resources()`
- c0046 ..> c0020: `update_resources() calls apply_update()`
- c0046 ..> c0020: `update_resources() calls plan_update()`
- c0046 ..> c0041: `update_resources() calls build_team()`
- c0046 ..> c0042: `type in update_resources`
- c0046 ..> c0046: `update_resources() calls _report()`
- c0046 ..> c0054: `update_resources() calls hold()`
- c0046 ..> c0054: `update_resources() constructs WorkspaceWatchLease`
- c0046 ..> c0121: `_report() constructs FactoryError`
- c0046 ..> c0121: `update_resources() constructs FactoryError`
- c0047 ..> c0000: `close() calls close()`
- c0047 ..> c0001: `_log() calls write()`
- c0047 ..> c0047: `__init__() calls warn()`
- c0047 ..> c0047: `_log() calls close()`
- c0047 ..> c0047: `_log() calls warn()`
- c0047 ..> c0047: `close() calls warn()`
- c0047 ..> c0047: `complain() calls _log()`
- c0047 ..> c0047: `pi() calls _log()`
- c0047 ..> c0047: `say() calls _log()`
- c0047 ..> c0047: `stopped() calls _log()`
- c0047 ..> c0047: `warn() calls _log()`
- c0047 --> c0055: `field log`
- c0047 ..> c0055: `__init__() constructs WatchLog`
- c0047 ..> c0055: `complain() calls error()`
- c0047 ..> c0055: `pi() calls warning()`
- c0047 ..> c0055: `say() calls info()`
- c0047 ..> c0055: `stopped() calls error()`
- c0047 ..> c0055: `stopped() calls info()`
- c0047 ..> c0055: `type in _log`
- c0047 ..> c0055: `warn() calls warning()`
- c0047 ..> c0124: `complain() calls printable()`
- c0047 ..> c0124: `warn() calls printable()`
- c0048 ..> c0049: `load_configuration() calls load()`
- c0048 ..> c0052: `load_configuration() constructs TomlConfigurationStore`
- c0048 ..> c0061: `type in load_configuration`
- c0048 ..> c0121: `load_configuration() constructs FactoryError`
- c0049 ..> c0000: `_load() calls close()`
- c0049 ..> c0049: `confirm() calls _save()`
- c0049 ..> c0049: `confirm() calls load()`
- c0049 ..> c0049: `confirm_plans() calls _save()`
- c0049 ..> c0049: `confirm_plans() calls load()`
- c0049 ..> c0049: `load() calls _load()`
- c0049 ..> c0050: `_load() calls _rows()`
- c0049 ..> c0050: `_save() calls _sorted()`
- c0049 ..> c0051: `_load() calls read()`
- c0049 ..> c0072: `type in confirm_plans`
- c0049 ..> c0074: `type in confirm`
- c0049 ..> c0076: `_load() constructs FinishedCleanup`
- c0049 ..> c0076: `type in _load`
- c0049 ..> c0076: `type in load`
- c0049 ..> c0121: `_save() constructs FactoryError`
- c0049 ..> c0121: `load() constructs FactoryError`
- c0049 ..> c0125: `_load() calls check_real_path()`
- c0049 ..> c0125: `_save() calls replace_generated_json()`
- c0049 ..> c0130: `_save() calls check_watch_stop()`
- c0049 ..> c0130: `confirm() calls check_watch_stop()`
- c0049 ..> c0130: `confirm_plans() calls check_watch_stop()`
- c0050 ..> c0050: `_rows() calls _identity()`
- c0051 ..> c0125: `found() calls check_skill_file()`
- c0051 ..> c0125: `write() calls write_new()`
- c0052 ..> c0000: `load() calls close()`
- c0052 ..> c0000: `save() calls close()`
- c0052 ..> c0001: `save() calls flush()`
- c0052 ..> c0001: `save() calls write()`
- c0052 ..> c0049: `load() calls load()`
- c0052 ..> c0053: `save() calls quote()`
- c0052 ..> c0061: `type in load`
- c0052 ..> c0061: `type in save`
- c0052 ..> c0062: `load() calls from_mapping()`
- c0052 ..> c0121: `load() constructs FactoryError`
- c0052 ..> c0121: `save() constructs FactoryError`
- c0054 ..> c0000: `_hold_directory() calls close()`
- c0054 ..> c0054: `hold() calls _hold_directory()`
- c0054 ..> c0121: `_hold_directory() constructs FactoryError`
- c0055 ..> c0000: `close() calls close()`
- c0055 ..> c0055: `error() calls _write()`
- c0055 ..> c0055: `info() calls _write()`
- c0055 ..> c0055: `warning() calls _write()`
- c0055 ..> c0056: `__init__() constructs _Handler`
- c0055 ..> c0057: `__init__() constructs _PrintableFormatter`
- c0055 ..> c0060: `__init__() calls private_watch_directory()`
- c0057 ..> c0124: `format() calls printable()`
- c0058 ..> c0000: `close() calls close()`
- c0058 ..> c0000: `send() calls send()`
- c0058 ..> c0000: `start() calls start()`
- c0058 ..> c0000: `startup_hint() calls startup_hint()`
- c0058 ..> c0000: `wait() calls wait()`
- c0058 ..> c0025: `type in wait`
- c0058 ..> c0027: `__init__() calls unknown_status()`
- c0058 ..> c0029: `type in __init__`
- c0058 ..> c0059: `close() calls update()`
- c0058 ..> c0059: `start() calls update()`
- c0058 ..> c0059: `type in __init__`
- c0059 ..> c0032: `__enter__() calls listen()`
- c0059 ..> c0058: `__enter__() calls start()`
- c0059 ..> c0058: `_close_resources() calls close()`
- c0059 ..> c0059: `__enter__() calls _close_resources()`
- c0059 ..> c0059: `__enter__() calls snapshot()`
- c0059 ..> c0059: `__enter__() calls update()`
- c0059 ..> c0059: `__exit__() calls _close_resources()`
- c0059 ..> c0059: `__exit__() calls _publish_history()`
- c0059 ..> c0059: `__exit__() calls snapshot()`
- c0059 ..> c0059: `__exit__() calls update()`
- c0059 ..> c0059: `_serve() calls snapshot()`
- c0059 ..> c0059: `update() calls _publish_history()`
- c0059 ..> c0060: `__enter__() calls _discovery_path()`
- c0059 ..> c0060: `__enter__() calls _endpoint()`
- c0059 ..> c0060: `__enter__() calls private_watch_directory()`
- c0059 ..> c0060: `_publish_history() calls _discovery_path()`
- c0059 ..> c0060: `_publish_history() calls _read_discovery()`
- c0059 ..> c0060: `_serve() calls _frame()`
- c0059 ..> c0060: `_serve() calls _peer()`
- c0059 ..> c0125: `__enter__() calls replace_generated_json()`
- c0059 ..> c0125: `_publish_history() calls replace_generated_json()`
- c0060 ..> c0027: `plain_watch_status() calls unknown_status()`
- c0060 ..> c0032: `plain_watch_status() calls connect()`
- c0060 ..> c0051: `_read_discovery() calls read()`
- c0060 ..> c0059: `observe_plain_watch() calls __enter__()`
- c0060 ..> c0059: `observe_plain_watch() calls __exit__()`
- c0060 ..> c0059: `observe_plain_watch() constructs PlainWatchObservation`
- c0060 ..> c0059: `type in observe_plain_watch`
- c0060 ..> c0060: `_frame() calls _observation_json()`
- c0060 ..> c0060: `_read_discovery() calls _discovery_path()`
- c0060 ..> c0060: `_read_discovery() calls _observation_json()`
- c0060 ..> c0060: `plain_watch_status() calls _endpoint()`
- c0060 ..> c0060: `plain_watch_status() calls _frame()`
- c0060 ..> c0060: `plain_watch_status() calls _peer()`
- c0060 ..> c0060: `plain_watch_status() calls _read_discovery()`
- c0060 ..> c0060: `private_watch_directory() calls _discovery_path()`
- c0060 ..> c0121: `private_watch_directory() constructs FactoryError`
- c0060 ..> c0125: `_read_discovery() calls check_real_path()`
- c0060 ..> c0125: `private_watch_directory() calls check_real_path()`
- c0061 --> c0037: `field discord`
- c0061 --> c0063: `field repository`
- c0061 --> c0109: `field forgetful`
- c0062 ..> c0038: `from_mapping() calls discord_from_mapping()`
- c0062 ..> c0061: `from_mapping() constructs FactoryConfiguration`
- c0062 ..> c0061: `type in from_mapping`
- c0062 ..> c0061: `type in validate`
- c0062 ..> c0062: `from_mapping() calls validate()`
- c0062 ..> c0063: `from_mapping() constructs RepositoryReference`
- c0062 ..> c0109: `validate() calls validate()`
- c0062 ..> c0110: `from_mapping() calls connection_from_mapping()`
- c0062 ..> c0121: `from_mapping() constructs FactoryError`
- c0062 ..> c0121: `validate() constructs FactoryError`
- c0062 ..> c0128: `unique_labels() calls nonblank()`
- c0062 ..> c0128: `validate() calls nonblank()`
- c0062 ..> c0136: `from_mapping() constructs TicketSource`
- c0063 --> c0136: `field work_source`
- c0064 --|> c0066: `inherits`
- c0065 --|> c0066: `inherits`
- c0066 --|> c0121: `inherits`
- c0067 --|> c0066: `inherits`
- c0068 --|> c0066: `inherits`
- c0069 ..> c0000: `__init__() calls __init__()`
- c0069 ..> c0000: `send() calls send()`
- c0069 ..> c0069: `send() calls note()`
- c0069 ..> c0070: `send() calls _cleanup_recovery()`
- c0069 ..> c0070: `send() calls _source_recovery()`
- c0069 ..> c0121: `type in note`
- c0069 ..> c0121: `type in send`
- c0073 ..> c0072: `type in confirm_plans`
- c0073 ..> c0074: `type in confirm`
- c0073 ..> c0076: `type in load`
- c0075 ..> c0061: `type in load`
- c0075 ..> c0061: `type in save`
- c0076 --> c0072: `field plans`
- c0076 --> c0074: `field sets`
- c0079 ..> c0025: `type in _post`
- c0079 ..> c0029: `type in __init__`
- c0079 ..> c0031: `_deliver() calls mark()`
- c0079 ..> c0031: `_exchange() calls receive()`
- c0079 ..> c0031: `_post() calls post()`
- c0079 ..> c0031: `online() calls online()`
- c0079 ..> c0035: `type in _deliver`
- c0079 ..> c0040: `type in __init__`
- c0079 ..> c0079: `_exchange() calls _post()`
- c0079 ..> c0079: `_exchange() calls use_terminal()`
- c0079 ..> c0079: `_run() calls _exchange()`
- c0079 ..> c0079: `_run() calls _fail()`
- c0079 ..> c0079: `use_terminal() calls _fail()`
- c0079 ..> c0079: `use_terminal() calls check()`
- c0079 ..> c0080: `_deliver() calls send()`
- c0079 ..> c0080: `_run() calls wait()`
- c0079 ..> c0080: `online() calls start()`
- c0079 ..> c0080: `stop() calls close()`
- c0079 ..> c0081: `stop() calls stop_reason()`
- c0080 ..> c0000: `close() calls close()`
- c0080 ..> c0000: `start() calls start()`
- c0080 ..> c0000: `startup_hint() calls startup_hint()`
- c0080 ..> c0000: `wait() calls wait()`
- c0080 ..> c0025: `type in wait`
- c0080 ..> c0079: `send() calls use_terminal()`
- c0080 ..> c0079: `type in __init__`
- c0080 ..> c0079: `wait() calls check()`
- c0080 ..> c0079: `wait() calls use_terminal()`
- c0080 ..> c0080: `__init__() constructs _SharedTerminal`
- c0082 ..> c0000: `_candidates() calls send()`
- c0082 ..> c0000: `_dispose() calls send()`
- c0082 ..> c0000: `_finish_plans() calls send()`
- c0082 ..> c0000: `_read_problem() calls send()`
- c0082 ..> c0000: `_repository_identities() calls send()`
- c0082 ..> c0000: `poll() calls send()`
- c0082 ..> c0009: `_dispose() calls report()`
- c0082 ..> c0049: `_dispose() calls confirm()`
- c0082 ..> c0049: `_finish_plans() calls confirm_plans()`
- c0082 ..> c0049: `poll() calls load()`
- c0082 ..> c0059: `_candidate() calls snapshot()`
- c0082 ..> c0059: `_candidate() calls update()`
- c0082 ..> c0059: `_check_namespaces() calls update()`
- c0082 ..> c0059: `_still_completed() calls snapshot()`
- c0082 ..> c0066: `_candidate() constructs ScaffoldProblem`
- c0082 ..> c0066: `_check_namespaces() constructs ScaffoldProblem`
- c0082 ..> c0066: `_dispose() constructs ScaffoldProblem`
- c0082 ..> c0066: `_finish_plans() constructs ScaffoldProblem`
- c0082 ..> c0066: `_is_confirmed() constructs ScaffoldProblem`
- c0082 ..> c0066: `_still_completed() constructs ScaffoldProblem`
- c0082 ..> c0066: `_task_mappings() constructs ScaffoldProblem`
- c0082 ..> c0066: `_validate_claim_mapping() constructs ScaffoldProblem`
- c0082 ..> c0069: `_dispose() calls clear()`
- c0082 ..> c0069: `_finish_plans() calls clear()`
- c0082 ..> c0069: `_repository_identities() calls clear()`
- c0082 ..> c0069: `poll() calls clear()`
- c0082 ..> c0069: `type in _candidates`
- c0082 ..> c0069: `type in _claim_indexes`
- c0082 ..> c0069: `type in _dispose`
- c0082 ..> c0069: `type in _finish_plans`
- c0082 ..> c0069: `type in _read_plans`
- c0082 ..> c0069: `type in _read_problem`
- c0082 ..> c0069: `type in _repository_identities`
- c0082 ..> c0069: `type in poll`
- c0082 --> c0072: `field finished_plans`
- c0082 ..> c0072: `_plan_identity() constructs CleanupPlan`
- c0082 ..> c0072: `type in _plan_identity`
- c0082 ..> c0073: `type in __init__`
- c0082 --> c0074: `field confirmed`
- c0082 ..> c0074: `_is_confirmed() calls overlaps()`
- c0082 ..> c0074: `_mapping_identity() constructs CleanupSet`
- c0082 ..> c0074: `type in _mapping_identity`
- c0082 ..> c0082: `_candidate() calls _keys()`
- c0082 ..> c0082: `_candidates() calls _candidate()`
- c0082 ..> c0082: `_candidates() calls _open()`
- c0082 ..> c0082: `_check_namespaces() calls _keys()`
- c0082 ..> c0082: `_claim_indexes() calls _claims()`
- c0082 ..> c0082: `_claim_indexes() calls _read_problem()`
- c0082 ..> c0082: `_claim_indexes() calls _references()`
- c0082 ..> c0082: `_claims() calls _is_confirmed()`
- c0082 ..> c0082: `_claims() calls _keys()`
- c0082 ..> c0082: `_claims() calls _task_mappings()`
- c0082 ..> c0082: `_dispose() calls _check_namespaces()`
- c0082 ..> c0082: `_dispose() calls _keys()`
- c0082 ..> c0082: `_dispose() calls _mapping_identity()`
- c0082 ..> c0082: `_dispose() calls _overlaps()`
- c0082 ..> c0082: `_dispose() calls _read_problem()`
- c0082 ..> c0082: `_dispose() calls _still_completed()`
- c0082 ..> c0082: `_finish_plans() calls _plan_identity()`
- c0082 ..> c0082: `_is_confirmed() calls _mapping_identity()`
- c0082 ..> c0082: `_open() calls _in_scope()`
- c0082 ..> c0082: `_open() calls _plan_identity()`
- c0082 ..> c0082: `_read_plans() calls _read_problem()`
- c0082 ..> c0082: `_still_completed() calls _in_scope()`
- c0082 ..> c0082: `_task_mappings() calls _validate_claim_mapping()`
- c0082 ..> c0082: `poll() calls _candidates()`
- c0082 ..> c0082: `poll() calls _check_summaries()`
- c0082 ..> c0082: `poll() calls _claim_indexes()`
- c0082 ..> c0082: `poll() calls _dispose()`
- c0082 ..> c0082: `poll() calls _finish_plans()`
- c0082 ..> c0082: `poll() calls _is_confirmed()`
- c0082 ..> c0082: `poll() calls _mapping_identity()`
- c0082 ..> c0082: `poll() calls _open()`
- c0082 ..> c0082: `poll() calls _order()`
- c0082 ..> c0082: `poll() calls _read_plans()`
- c0082 ..> c0082: `poll() calls _references()`
- c0082 ..> c0082: `poll() calls _repository_identities()`
- c0082 ..> c0083: `_candidate() constructs CompletedWork`
- c0082 ..> c0083: `type in _candidate`
- c0082 ..> c0083: `type in _candidates`
- c0082 ..> c0083: `type in _dispose`
- c0082 ..> c0083: `type in _finish_plans`
- c0082 ..> c0083: `type in _order`
- c0082 ..> c0083: `type in _still_completed`
- c0082 ..> c0084: `_candidate() calls _claim_path()`
- c0082 ..> c0084: `_claims() calls _claim_path()`
- c0082 ..> c0084: `_dispose() calls _claim_path()`
- c0082 ..> c0084: `_keys() calls _claim_path()`
- c0082 ..> c0084: `_overlaps() calls _claim_path()`
- c0082 ..> c0084: `_repository_identities() calls _claim_path()`
- c0082 ..> c0088: `_candidate() calls check_source()`
- c0082 ..> c0088: `_candidate() calls context()`
- c0082 ..> c0088: `_candidate() calls mapping_repository()`
- c0082 ..> c0088: `_candidate() calls ownership_records()`
- c0082 ..> c0088: `_dispose() calls check_repository()`
- c0082 ..> c0088: `_dispose() calls mapping_repository()`
- c0082 ..> c0088: `_still_completed() calls context()`
- c0082 ..> c0088: `_still_completed() calls ownership()`
- c0082 ..> c0088: `type in __init__`
- c0082 ..> c0106: `_candidates() calls tasks()`
- c0082 ..> c0106: `_claim_indexes() calls tasks()`
- c0082 ..> c0106: `_in_scope() calls owns()`
- c0082 ..> c0106: `_mapping_identity() calls backend_identity()`
- c0082 ..> c0106: `_plan_identity() calls backend_identity()`
- c0082 ..> c0106: `_read_plans() calls get_plan()`
- c0082 ..> c0106: `_still_completed() calls get_plan()`
- c0082 ..> c0106: `poll() calls plans()`
- c0082 ..> c0112: `_check_summaries() constructs PlanningReadError`
- c0082 ..> c0121: `type in _read_problem`
- c0082 ..> c0131: `_in_scope() calls could_be_key()`
- c0082 ..> c0137: `type in __init__`
- c0082 ..> c0140: `_claims() calls repository_identity()`
- c0082 ..> c0140: `_dispose() calls dispose()`
- c0082 ..> c0140: `_repository_identities() calls repository_identity()`
- c0082 ..> c0140: `poll() calls begin_cleanup_cycle()`
- c0082 ..> c0145: `type in __init__`
- c0086 ..> c0085: `validate_cleanup_marker() constructs CleanupMarkerError`
- c0086 ..> c0099: `validate_cleanup_marker() calls is_change_request()`
- c0086 ..> c0100: `type in validate_cleanup_marker`
- c0086 ..> c0101: `type in validate_cleanup_marker`
- c0087 ..> c0001: `agree_definition_of_done() calls write()`
- c0087 ..> c0047: `_deployment_agreement() calls say()`
- c0087 ..> c0047: `agree_definition_of_done() calls say()`
- c0087 ..> c0051: `agree_definition_of_done() calls found()`
- c0087 ..> c0051: `agree_definition_of_done() calls read()`
- c0087 ..> c0061: `type in agree_definition_of_done`
- c0087 ..> c0071: `type in agree_definition_of_done`
- c0087 ..> c0087: `agree_definition_of_done() calls _deployment_agreement()`
- c0087 ..> c0121: `_deployment_agreement() constructs FactoryError`
- c0087 ..> c0121: `agree_definition_of_done() constructs FactoryError`
- c0088 ..> c0061: `type in __init__`
- c0088 ..> c0063: `type in check_repository`
- c0088 ..> c0063: `type in check_source`
- c0088 ..> c0063: `type in mapping_repository`
- c0088 ..> c0065: `check_repository() constructs RepositoryProblem`
- c0088 ..> c0065: `check_source() constructs RepositoryProblem`
- c0088 ..> c0066: `active() constructs ScaffoldProblem`
- c0088 ..> c0066: `context() constructs ScaffoldProblem`
- c0088 ..> c0066: `mapping_repository() constructs ScaffoldProblem`
- c0088 ..> c0066: `ownership_records() constructs ScaffoldProblem`
- c0088 ..> c0066: `snapshot() constructs ScaffoldProblem`
- c0088 ..> c0088: `check_repository() calls check_source()`
- c0088 ..> c0088: `ownership() calls ownership_records()`
- c0088 ..> c0099: `check_source() calls repository()`
- c0088 ..> c0100: `type in check_source`
- c0088 ..> c0101: `type in __init__`
- c0088 ..> c0106: `ownership() calls tasks()`
- c0088 ..> c0111: `type in __init__`
- c0088 ..> c0131: `context() calls could_be_key()`
- c0088 ..> c0131: `snapshot() calls is_key()`
- c0088 ..> c0135: `snapshot() constructs Ticket`
- c0088 ..> c0135: `type in snapshot`
- c0088 ..> c0136: `snapshot() constructs TicketSource`
- c0088 ..> c0137: `type in __init__`
- c0088 ..> c0138: `check_repository() calls origin()`
- c0088 ..> c0142: `type in __init__`
- c0089 ..> c0007: `initialise() calls save()`
- c0089 ..> c0011: `prepare_foreman() calls install()`
- c0089 ..> c0015: `prepare_foreman() calls prepare()`
- c0089 ..> c0028: `type in __init__`
- c0089 ..> c0049: `load_existing() calls load()`
- c0089 ..> c0049: `prepare_foreman() calls confirm()`
- c0089 ..> c0061: `configure() constructs FactoryConfiguration`
- c0089 ..> c0061: `type in _preflight`
- c0089 ..> c0061: `type in check_foreman`
- c0089 ..> c0061: `type in configure`
- c0089 ..> c0061: `type in initialise`
- c0089 ..> c0061: `type in load_existing`
- c0089 ..> c0062: `_preflight() calls validate()`
- c0089 ..> c0062: `configure() calls unique_labels()`
- c0089 ..> c0062: `load_existing() calls unique_labels()`
- c0089 ..> c0063: `inspect() constructs RepositoryReference`
- c0089 ..> c0063: `type in inspect`
- c0089 ..> c0075: `type in __init__`
- c0089 ..> c0077: `type in __init__`
- c0089 ..> c0079: `check_foreman() calls check()`
- c0089 ..> c0089: `configure() calls inspect()`
- c0089 ..> c0089: `initialise() calls _ensure_label()`
- c0089 ..> c0089: `initialise() calls _preflight()`
- c0089 ..> c0090: `prepare_foreman() calls _reviewed_install()`
- c0089 ..> c0090: `prepare_foreman() calls missing_tools()`
- c0089 ..> c0099: `_preflight() calls repository()`
- c0089 ..> c0099: `inspect() calls repository()`
- c0089 ..> c0101: `type in __init__`
- c0089 ..> c0103: `check_foreman() calls login()`
- c0089 ..> c0109: `type in __init__`
- c0089 ..> c0109: `type in prepare_foreman`
- c0089 ..> c0113: `type in __init__`
- c0089 ..> c0121: `_preflight() constructs FactoryError`
- c0089 ..> c0121: `initialise() constructs FactoryError`
- c0089 ..> c0121: `inspect() constructs FactoryError`
- c0089 ..> c0121: `load_existing() constructs FactoryError`
- c0089 ..> c0121: `prepare_foreman() constructs FactoryError`
- c0089 ..> c0131: `_ensure_label() calls create_label()`
- c0089 ..> c0131: `_preflight() calls check_access()`
- c0089 ..> c0131: `_preflight() calls list_labels()`
- c0089 ..> c0131: `_preflight() calls validate_source()`
- c0089 ..> c0133: `_ensure_label() constructs Label`
- c0089 ..> c0133: `type in _preflight`
- c0089 ..> c0136: `inspect() constructs TicketSource`
- c0089 ..> c0136: `type in _ensure_label`
- c0089 ..> c0136: `type in _preflight`
- c0089 ..> c0137: `type in __init__`
- c0089 ..> c0138: `_preflight() calls origin()`
- c0089 ..> c0138: `discover() calls discover()`
- c0089 ..> c0138: `inspect() calls origin()`
- c0089 ..> c0142: `type in __init__`
- c0090 ..> c0011: `_reviewed_install() calls describe()`
- c0090 ..> c0011: `missing_tools() calls absent()`
- c0090 ..> c0011: `missing_tools() calls unready()`
- c0090 ..> c0077: `type in _reviewed_install`
- c0090 ..> c0077: `type in missing_tools`
- c0091 ..> c0059: `recover() calls snapshot()`
- c0091 ..> c0061: `type in __init__`
- c0091 ..> c0063: `type in _ensure_validated_mapping`
- c0091 ..> c0063: `type in _repository`
- c0091 ..> c0063: `type in check_repository`
- c0091 ..> c0064: `preflight() constructs IntakeProblem`
- c0091 ..> c0066: `_create_plan() constructs ScaffoldProblem`
- c0091 ..> c0066: `_ensure_mapping() constructs ScaffoldProblem`
- c0091 ..> c0066: `_ensure_validated_mapping() constructs ScaffoldProblem`
- c0091 ..> c0066: `_recovery_plan() constructs ScaffoldProblem`
- c0091 ..> c0066: `_setup_ownership() constructs ScaffoldProblem`
- c0091 ..> c0066: `_sole_recovery_owner() constructs ScaffoldProblem`
- c0091 ..> c0066: `_validate_recovery_candidates() constructs ScaffoldProblem`
- c0091 ..> c0066: `lookup() constructs ScaffoldProblem`
- c0091 ..> c0067: `_create_plan() constructs ScaffoldReadProblem`
- c0091 ..> c0067: `_ensure_setup_worktrees() constructs ScaffoldReadProblem`
- c0091 ..> c0067: `lookup() constructs ScaffoldReadProblem`
- c0091 ..> c0067: `prepare() constructs ScaffoldReadProblem`
- c0091 ..> c0067: `recover() constructs ScaffoldReadProblem`
- c0091 ..> c0068: `_create_ownership() constructs UncertainScaffold`
- c0091 ..> c0068: `_create_plan() constructs UncertainScaffold`
- c0091 ..> c0068: `_setup_ownership() constructs UncertainScaffold`
- c0091 ..> c0068: `_sole_recovery_owner() constructs UncertainScaffold`
- c0091 ..> c0068: `prepare() constructs UncertainScaffold`
- c0091 ..> c0079: `check() calls check()`
- c0091 ..> c0086: `_ensure_mapping() calls validate_cleanup_marker()`
- c0091 ..> c0088: `__init__() constructs FactoryRecords`
- c0091 ..> c0088: `_create_ownership() calls ownership()`
- c0091 ..> c0088: `_ensure_mapping() calls check_source()`
- c0091 ..> c0088: `_ensure_worktrees() calls mapping_repository()`
- c0091 ..> c0088: `_prepare_plan() calls active()`
- c0091 ..> c0088: `_prepare_plan() calls context()`
- c0091 ..> c0088: `_setup_ownership() calls ownership()`
- c0091 ..> c0088: `check_repository() calls check_repository()`
- c0091 ..> c0088: `recover() calls active()`
- c0091 ..> c0088: `recover() calls context()`
- c0091 ..> c0088: `recover() calls ownership()`
- c0091 ..> c0089: `preflight() calls inspect()`
- c0091 ..> c0091: `_ensure_setup_worktrees() calls _ensure_worktrees()`
- c0091 ..> c0091: `_ensure_validated_mapping() calls _ensure_mapping()`
- c0091 ..> c0091: `_ensure_worktrees() calls _ensure_validated_mapping()`
- c0091 ..> c0091: `_initial_mappings() calls _repository()`
- c0091 ..> c0091: `_prepare_plan() calls _create_ownership()`
- c0091 ..> c0091: `_prepare_plan() calls _ensure_setup_worktrees()`
- c0091 ..> c0091: `_prepare_plan() calls _setup_ownership()`
- c0091 ..> c0091: `preflight() calls _initial_mappings()`
- c0091 ..> c0091: `preflight() calls _repository()`
- c0091 ..> c0091: `preflight() calls check_repository()`
- c0091 ..> c0091: `prepare() calls _create_plan()`
- c0091 ..> c0091: `prepare() calls _prepare_plan()`
- c0091 ..> c0091: `prepare() calls lookup()`
- c0091 ..> c0091: `prepare() calls preflight()`
- c0091 ..> c0091: `prepare() calls recover()`
- c0091 ..> c0091: `recover() calls _ensure_worktrees()`
- c0091 ..> c0091: `recover() calls _recovery_plan()`
- c0091 ..> c0091: `recover() calls _repository()`
- c0091 ..> c0091: `recover() calls _sole_recovery_owner()`
- c0091 ..> c0091: `recover() calls _validate_recovery_candidates()`
- c0091 ..> c0091: `recover() calls check_repository()`
- c0091 ..> c0091: `unfinished() calls _is_unfinished_factory_plan()`
- c0091 ..> c0092: `_initial_mappings() calls worktree_name()`
- c0091 ..> c0101: `type in __init__`
- c0091 ..> c0106: `_create_ownership() calls create_task()`
- c0091 ..> c0106: `_create_ownership() calls update_plan()`
- c0091 ..> c0106: `_create_plan() calls create_plan()`
- c0091 ..> c0106: `_create_plan() calls get_plan()`
- c0091 ..> c0106: `_create_plan() calls owns()`
- c0091 ..> c0106: `_create_plan() calls plans()`
- c0091 ..> c0106: `_is_unfinished_factory_plan() calls owns()`
- c0091 ..> c0106: `_recovery_plan() calls get_plan()`
- c0091 ..> c0106: `_recovery_plan() calls owns()`
- c0091 ..> c0106: `_recovery_plan() calls plans()`
- c0091 ..> c0106: `lookup() calls plans()`
- c0091 ..> c0106: `unfinished() calls plans()`
- c0091 ..> c0111: `type in __init__`
- c0091 ..> c0121: `_is_unfinished_factory_plan() constructs FactoryError`
- c0091 ..> c0135: `type in _create_plan`
- c0091 ..> c0135: `type in _initial_mappings`
- c0091 ..> c0135: `type in _prepare_plan`
- c0091 ..> c0135: `type in _setup_ownership`
- c0091 ..> c0135: `type in lookup`
- c0091 ..> c0135: `type in preflight`
- c0091 ..> c0135: `type in prepare`
- c0091 ..> c0135: `type in recover`
- c0091 ..> c0136: `type in _repository`
- c0091 ..> c0137: `type in __init__`
- c0091 ..> c0140: `_ensure_mapping() calls ensure()`
- c0091 ..> c0140: `_ensure_mapping() calls verify_removed()`
- c0091 ..> c0140: `_initial_mappings() calls target_branch()`
- c0091 ..> c0142: `type in __init__`
- c0091 ..> c0145: `type in __init__`
- c0092 ..> c0135: `type in worktree_name`
- c0093 ..> c0000: `run() calls start()`
- c0093 ..> c0009: `run() calls saved()`
- c0093 ..> c0009: `run() calls status()`
- c0093 ..> c0015: `run() calls prepare()`
- c0093 ..> c0030: `type in __init__`
- c0093 ..> c0039: `type in __init__`
- c0093 ..> c0054: `run() calls hold()`
- c0093 ..> c0078: `type in __init__`
- c0093 ..> c0121: `run() constructs FactoryError`
- c0094 --> c0135: `field issue`
- c0095 ..> c0000: `_alert_plan() calls send()`
- c0095 ..> c0000: `_check_pending_repositories() calls send()`
- c0095 ..> c0000: `_check_planning_access() calls send()`
- c0095 ..> c0000: `_handle_intake_read_problem() calls send()`
- c0095 ..> c0000: `_handle_intake_repository_problem() calls send()`
- c0095 ..> c0000: `_handle_recovery_read_problem() calls send()`
- c0095 ..> c0000: `_load_inventory() calls send()`
- c0095 ..> c0000: `_process_issue() calls send()`
- c0095 ..> c0000: `_read_issues() calls send()`
- c0095 ..> c0000: `_recover_work() calls send()`
- c0095 ..> c0000: `_submit() calls send()`
- c0095 ..> c0000: `_watch() calls close()`
- c0095 ..> c0000: `_watch() calls start()`
- c0095 ..> c0000: `_watch() calls wait()`
- c0095 ..> c0000: `run() calls startup_hint()`
- c0095 ..> c0009: `_baseline_source() calls report()`
- c0095 ..> c0009: `_check_planning_access() calls report()`
- c0095 ..> c0009: `_read_issues() calls report()`
- c0095 ..> c0009: `_submit() calls report()`
- c0095 ..> c0009: `_watch() calls report()`
- c0095 ..> c0009: `run() calls report()`
- c0095 ..> c0015: `_process_issue() calls prepare()`
- c0095 ..> c0029: `type in __init__`
- c0095 ..> c0031: `_watch() calls online()`
- c0095 ..> c0032: `_watch() calls stop()`
- c0095 ..> c0040: `type in __init__`
- c0095 ..> c0061: `type in _process_sources`
- c0095 ..> c0061: `type in _read_issues`
- c0095 ..> c0061: `type in _read_sources`
- c0095 ..> c0061: `type in _repository_for_source`
- c0095 ..> c0061: `type in _watch`
- c0095 ..> c0061: `type in run`
- c0095 ..> c0063: `type in _handle_intake_repository_problem`
- c0095 ..> c0063: `type in _process_issue`
- c0095 ..> c0063: `type in _process_issues`
- c0095 ..> c0063: `type in _process_source`
- c0095 ..> c0063: `type in _repository_for_source`
- c0095 ..> c0065: `type in _handle_intake_repository_problem`
- c0095 ..> c0065: `type in _handle_recovery_repository_problem`
- c0095 ..> c0066: `_remember_inventory_candidate() constructs ScaffoldProblem`
- c0095 ..> c0066: `type in _alert_plan`
- c0095 ..> c0066: `type in _handle_intake_scaffold_problem`
- c0095 ..> c0067: `type in _handle_intake_read_problem`
- c0095 ..> c0067: `type in _handle_recovery_read_problem`
- c0095 ..> c0069: `_check_pending_repositories() calls clear()`
- c0095 ..> c0069: `_check_planning_access() calls clear()`
- c0095 ..> c0069: `_complete_intake() calls clear()`
- c0095 ..> c0069: `_complete_recovery() calls clear()`
- c0095 ..> c0069: `_load_inventory() calls clear()`
- c0095 ..> c0069: `_process_issue() calls clear()`
- c0095 ..> c0069: `_read_issues() calls clear()`
- c0095 ..> c0069: `_read_issues() calls note()`
- c0095 ..> c0069: `_watch() calls clear()`
- c0095 ..> c0069: `_watch() constructs WatcherAlerts`
- c0095 ..> c0069: `type in _alert_plan`
- c0095 ..> c0069: `type in _check_pending_repositories`
- c0095 ..> c0069: `type in _check_planning_access`
- c0095 ..> c0069: `type in _complete_intake`
- c0095 ..> c0069: `type in _complete_recovery`
- c0095 ..> c0069: `type in _handle_intake_read_problem`
- c0095 ..> c0069: `type in _handle_intake_repository_problem`
- c0095 ..> c0069: `type in _handle_intake_scaffold_problem`
- c0095 ..> c0069: `type in _handle_recovery_read_problem`
- c0095 ..> c0069: `type in _handle_recovery_repository_problem`
- c0095 ..> c0069: `type in _load_inventory`
- c0095 ..> c0069: `type in _process_issue`
- c0095 ..> c0069: `type in _process_issues`
- c0095 ..> c0069: `type in _process_source`
- c0095 ..> c0069: `type in _process_sources`
- c0095 ..> c0069: `type in _read_issues`
- c0095 ..> c0069: `type in _read_sources`
- c0095 ..> c0069: `type in _recover_blocked`
- c0095 ..> c0069: `type in _recover_work`
- c0095 ..> c0069: `type in _remember_inventory_candidate`
- c0095 ..> c0079: `__init__() constructs ChatRelay`
- c0095 ..> c0079: `_check_planning_access() calls check()`
- c0095 ..> c0079: `_watch() calls halt()`
- c0095 ..> c0082: `_watch() calls poll()`
- c0095 ..> c0082: `type in __init__`
- c0095 ..> c0088: `_check_pending_repositories() calls check_repository()`
- c0095 ..> c0091: `_load_inventory() calls unfinished()`
- c0095 ..> c0091: `_process_issue() calls lookup()`
- c0095 ..> c0091: `_process_issue() calls recover()`
- c0095 ..> c0091: `_recover_work() calls recover()`
- c0095 ..> c0091: `type in __init__`
- c0095 ..> c0094: `_complete_intake() constructs BlockedWork`
- c0095 ..> c0094: `_handle_intake_read_problem() constructs BlockedWork`
- c0095 ..> c0094: `_handle_intake_repository_problem() constructs BlockedWork`
- c0095 ..> c0094: `_handle_intake_scaffold_problem() constructs BlockedWork`
- c0095 ..> c0094: `_process_issue() constructs BlockedWork`
- c0095 ..> c0094: `_remember_inventory_candidate() constructs BlockedWork`
- c0095 ..> c0094: `type in _alert_plan`
- c0095 ..> c0094: `type in _complete_intake`
- c0095 ..> c0094: `type in _complete_recovery`
- c0095 ..> c0094: `type in _handle_recovery_read_problem`
- c0095 ..> c0094: `type in _handle_recovery_repository_problem`
- c0095 ..> c0094: `type in _recover_work`
- c0095 ..> c0094: `type in _remember_task_ids`
- c0095 ..> c0095: `_complete_intake() calls _submit()`
- c0095 ..> c0095: `_complete_recovery() calls _submit()`
- c0095 ..> c0095: `_handle_intake_read_problem() calls _sole_task_id()`
- c0095 ..> c0095: `_handle_intake_repository_problem() calls _alert_plan()`
- c0095 ..> c0095: `_handle_intake_scaffold_problem() calls _alert_plan()`
- c0095 ..> c0095: `_handle_recovery_read_problem() calls _remember_task_ids()`
- c0095 ..> c0095: `_handle_recovery_read_problem() calls _sole_task_id()`
- c0095 ..> c0095: `_handle_recovery_repository_problem() calls _alert_plan()`
- c0095 ..> c0095: `_handle_recovery_repository_problem() calls _remember_task_ids()`
- c0095 ..> c0095: `_load_inventory() calls _remember_inventory_candidate()`
- c0095 ..> c0095: `_process_issue() calls _complete_intake()`
- c0095 ..> c0095: `_process_issue() calls _handle_intake_read_problem()`
- c0095 ..> c0095: `_process_issue() calls _handle_intake_repository_problem()`
- c0095 ..> c0095: `_process_issue() calls _handle_intake_scaffold_problem()`
- c0095 ..> c0095: `_process_issues() calls _process_issue()`
- c0095 ..> c0095: `_process_issues() calls _skip_issue()`
- c0095 ..> c0095: `_process_source() calls _include_pending_lookups()`
- c0095 ..> c0095: `_process_source() calls _process_issues()`
- c0095 ..> c0095: `_process_sources() calls _process_source()`
- c0095 ..> c0095: `_process_sources() calls _repository_for_source()`
- c0095 ..> c0095: `_read_sources() calls _baseline_source()`
- c0095 ..> c0095: `_read_sources() calls _read_issues()`
- c0095 ..> c0095: `_recover_blocked() calls _recover_work()`
- c0095 ..> c0095: `_recover_work() calls _alert_plan()`
- c0095 ..> c0095: `_recover_work() calls _complete_recovery()`
- c0095 ..> c0095: `_recover_work() calls _handle_recovery_read_problem()`
- c0095 ..> c0095: `_recover_work() calls _handle_recovery_repository_problem()`
- c0095 ..> c0095: `_recover_work() calls _remember_task_ids()`
- c0095 ..> c0095: `_remember_inventory_candidate() calls _alert_plan()`
- c0095 ..> c0095: `_watch() calls _check_pending_repositories()`
- c0095 ..> c0095: `_watch() calls _check_planning_access()`
- c0095 ..> c0095: `_watch() calls _load_inventory()`
- c0095 ..> c0095: `_watch() calls _process_sources()`
- c0095 ..> c0095: `_watch() calls _read_sources()`
- c0095 ..> c0095: `_watch() calls _recover_blocked()`
- c0095 ..> c0095: `run() calls _watch()`
- c0095 ..> c0096: `_watch() constructs _WatchState`
- c0095 ..> c0096: `type in _baseline_source`
- c0095 ..> c0096: `type in _check_pending_repositories`
- c0095 ..> c0096: `type in _check_planning_access`
- c0095 ..> c0096: `type in _complete_intake`
- c0095 ..> c0096: `type in _complete_recovery`
- c0095 ..> c0096: `type in _handle_intake_read_problem`
- c0095 ..> c0096: `type in _handle_intake_repository_problem`
- c0095 ..> c0096: `type in _handle_intake_scaffold_problem`
- c0095 ..> c0096: `type in _handle_recovery_repository_problem`
- c0095 ..> c0096: `type in _load_inventory`
- c0095 ..> c0096: `type in _process_issue`
- c0095 ..> c0096: `type in _process_issues`
- c0095 ..> c0096: `type in _process_source`
- c0095 ..> c0096: `type in _process_sources`
- c0095 ..> c0096: `type in _read_issues`
- c0095 ..> c0096: `type in _read_sources`
- c0095 ..> c0096: `type in _recover_blocked`
- c0095 ..> c0096: `type in _recover_work`
- c0095 ..> c0096: `type in _remember_inventory_candidate`
- c0095 ..> c0096: `type in _skip_issue`
- c0095 ..> c0097: `type in _process_issue`
- c0095 ..> c0097: `type in _recover_work`
- c0095 ..> c0121: `_read_issues() constructs FactoryError`
- c0095 ..> c0130: `_submit() calls check_watch_stop()`
- c0095 ..> c0130: `_watch() calls check_watch_stop()`
- c0095 ..> c0130: `run() calls check_watch_stop()`
- c0095 ..> c0131: `_read_issues() calls list_open()`
- c0095 ..> c0135: `type in _baseline_source`
- c0095 ..> c0135: `type in _complete_intake`
- c0095 ..> c0135: `type in _complete_recovery`
- c0095 ..> c0135: `type in _handle_intake_read_problem`
- c0095 ..> c0135: `type in _handle_intake_repository_problem`
- c0095 ..> c0135: `type in _handle_intake_scaffold_problem`
- c0095 ..> c0135: `type in _include_pending_lookups`
- c0095 ..> c0135: `type in _process_issue`
- c0095 ..> c0135: `type in _process_issues`
- c0095 ..> c0135: `type in _process_source`
- c0095 ..> c0135: `type in _process_sources`
- c0095 ..> c0135: `type in _read_issues`
- c0095 ..> c0135: `type in _read_sources`
- c0095 ..> c0135: `type in _skip_issue`
- c0095 ..> c0135: `type in _submit`
- c0095 ..> c0136: `_watch() constructs TicketSource`
- c0095 ..> c0136: `type in _baseline_source`
- c0095 ..> c0136: `type in _include_pending_lookups`
- c0095 ..> c0136: `type in _process_source`
- c0095 ..> c0136: `type in _process_sources`
- c0095 ..> c0136: `type in _read_issues`
- c0095 ..> c0136: `type in _read_sources`
- c0095 ..> c0136: `type in _repository_for_source`
- c0095 ..> c0137: `type in __init__`
- c0096 --> c0063: `field pending_repositories`
- c0096 --> c0094: `field blocked`
- c0096 --> c0094: `field known`
- c0096 --> c0135: `field pending_lookup`
- c0096 --> c0136: `field baselined`
- c0096 --> c0136: `field source_failures`
- c0098 ..> c0015: `_setup() calls validate_completion()`
- c0098 ..> c0027: `_without_live_plain() calls unknown_status()`
- c0098 ..> c0028: `type in __init__`
- c0098 ..> c0030: `type in __init__`
- c0098 ..> c0049: `_setup() calls load()`
- c0098 ..> c0075: `type in __init__`
- c0098 ..> c0098: `_without_live_plain() calls report()`
- c0098 ..> c0098: `report() calls _setup()`
- c0098 ..> c0098: `report() calls _without_live_plain()`
- c0099 ..> c0100: `repository() constructs RepositoryRef`
- c0099 ..> c0100: `type in is_change_request`
- c0099 ..> c0100: `type in repository`
- c0099 ..> c0121: `repository() constructs FactoryError`
- c0101 ..> c0100: `type in is_change_request`
- c0101 ..> c0100: `type in repository`
- c0102 ..> c0010: `uses_browser_login() calls request()`
- c0102 ..> c0051: `uses_browser_login() calls read()`
- c0102 ..> c0109: `type in uses_browser_login`
- c0103 ..> c0103: `call() calls command()`
- c0103 ..> c0103: `check() calls call()`
- c0103 ..> c0103: `check() calls command()`
- c0103 ..> c0103: `command() calls _environment()`
- c0103 ..> c0103: `create_project() calls call()`
- c0103 ..> c0103: `login() calls _environment()`
- c0103 ..> c0103: `projects() calls command()`
- c0103 ..> c0104: `_environment() calls role_environment()`
- c0103 ..> c0104: `check() calls _catalog_tools()`
- c0103 ..> c0109: `type in _environment`
- c0103 ..> c0109: `type in call`
- c0103 ..> c0109: `type in check`
- c0103 ..> c0109: `type in command`
- c0103 ..> c0109: `type in create_project`
- c0103 ..> c0109: `type in login`
- c0103 ..> c0109: `type in projects`
- c0103 ..> c0121: `check() constructs FactoryError`
- c0103 ..> c0121: `command() constructs FactoryError`
- c0103 ..> c0121: `create_project() constructs FactoryError`
- c0103 ..> c0121: `login() constructs FactoryError`
- c0103 ..> c0121: `projects() constructs FactoryError`
- c0103 ..> c0127: `command() calls run_owned()`
- c0103 ..> c0127: `login() calls run_owned()`
- c0103 ..> c0130: `command() calls check_watch_stop()`
- c0104 ..> c0059: `role_environment() calls update()`
- c0104 ..> c0109: `type in role_environment`
- c0104 ..> c0122: `role_environment() calls executable_path()`
- c0105 ..> c0105: `absent() calls _required()`
- c0105 ..> c0105: `absent() calls _selected()`
- c0105 ..> c0105: `describe() calls _python()`
- c0105 ..> c0105: `install() calls _python()`
- c0105 ..> c0105: `unready() calls _required()`
- c0105 ..> c0105: `unready() calls _selected()`
- c0105 ..> c0109: `type in __init__`
- c0105 ..> c0121: `_python() constructs FactoryError`
- c0105 ..> c0122: `_selected() calls executable_path()`
- c0105 ..> c0123: `_python() calls check_uv()`
- c0105 ..> c0123: `_python() calls install_environment()`
- c0105 ..> c0123: `install() calls install_locks()`
- c0105 ..> c0123: `install() calls no_installer()`
- c0105 ..> c0123: `install() calls require_manager()`
- c0105 ..> c0123: `install() calls run_install()`
- c0105 ..> c0123: `unready() calls runtime_ready()`
- c0105 ..> c0127: `_python() calls run_owned()`
- c0106 ..> c0079: `check() calls check()`
- c0106 ..> c0103: `__init__() constructs AgentForgetfulConnection`
- c0106 ..> c0103: `_call() calls call()`
- c0106 ..> c0106: `_read() calls _call()`
- c0106 ..> c0106: `_task() calls _read()`
- c0106 ..> c0106: `create_plan() calls _call()`
- c0106 ..> c0106: `create_task() calls _call()`
- c0106 ..> c0106: `get_plan() calls _read()`
- c0106 ..> c0106: `plans() calls _read()`
- c0106 ..> c0106: `plans() calls _rows()`
- c0106 ..> c0106: `tasks() calls _read()`
- c0106 ..> c0106: `tasks() calls _rows()`
- c0106 ..> c0106: `tasks() calls _task()`
- c0106 ..> c0106: `update_plan() calls _call()`
- c0106 ..> c0106: `update_task() calls _call()`
- c0106 ..> c0107: `_rows() calls _positive_id()`
- c0106 ..> c0107: `_task() calls _positive_id()`
- c0106 ..> c0107: `get_plan() calls _positive_id()`
- c0106 ..> c0109: `type in __init__`
- c0106 ..> c0112: `_read() constructs PlanningReadError`
- c0106 ..> c0112: `_rows() constructs PlanningReadError`
- c0106 ..> c0112: `_task() constructs PlanningReadError`
- c0106 ..> c0112: `get_plan() constructs PlanningReadError`
- c0108 ..> c0079: `check() calls check()`
- c0108 ..> c0102: `uses_browser_login() calls uses_browser_login()`
- c0108 ..> c0103: `_native() constructs AgentForgetfulConnection`
- c0108 ..> c0103: `create_project() calls create_project()`
- c0108 ..> c0103: `login() calls login()`
- c0108 ..> c0103: `projects() calls projects()`
- c0108 ..> c0103: `type in _native`
- c0108 ..> c0108: `check() calls _native()`
- c0108 ..> c0108: `create_project() calls _native()`
- c0108 ..> c0108: `login() calls _native()`
- c0108 ..> c0108: `projects() calls _native()`
- c0108 ..> c0109: `type in check`
- c0108 ..> c0109: `type in create_project`
- c0108 ..> c0109: `type in login`
- c0108 ..> c0109: `type in prepare`
- c0108 ..> c0109: `type in projects`
- c0108 ..> c0109: `type in uses_browser_login`
- c0109 ..> c0109: `validate() calls _validate_server()`
- c0109 ..> c0110: `_validate_server() calls loopback_host()`
- c0109 ..> c0121: `_validate_server() constructs FactoryError`
- c0109 ..> c0121: `validate() constructs FactoryError`
- c0109 ..> c0128: `_validate_server() calls nonblank()`
- c0109 ..> c0128: `validate() calls nonblank()`
- c0110 ..> c0109: `connection_from_mapping() calls validate()`
- c0110 ..> c0109: `connection_from_mapping() constructs ForgetfulConnection`
- c0110 ..> c0109: `type in connection_from_mapping`
- c0110 ..> c0121: `connection_from_mapping() constructs FactoryError`
- c0112 --|> c0121: `inherits`
- c0113 ..> c0109: `type in check`
- c0113 ..> c0109: `type in create_project`
- c0113 ..> c0109: `type in login`
- c0113 ..> c0109: `type in prepare`
- c0113 ..> c0109: `type in projects`
- c0113 ..> c0109: `type in uses_browser_login`
- c0114 ..> c0007: `enter() calls run()`
- c0114 ..> c0121: `enter() constructs FactoryError`
- c0115 ..> c0116: `describe() calls ubuntu_tmux()`
- c0115 ..> c0116: `install() calls ubuntu_tmux()`
- c0115 ..> c0121: `install() constructs FactoryError`
- c0115 ..> c0122: `absent() calls executable_path()`
- c0115 ..> c0123: `install() calls no_installer()`
- c0115 ..> c0123: `install() calls run_install()`
- c0118 ..> c0000: `__init__() calls __init__()`
- c0118 --|> c0121: `inherits`
- c0119 ..> c0007: `run_command() calls run()`
- c0119 ..> c0118: `run_command() constructs CommandFailed`
- c0119 ..> c0121: `run_command() constructs FactoryError`
- c0119 ..> c0130: `run_command() calls check_watch_stop()`
- c0120 ..> c0120: `find_secret() calls read_env_file()`
- c0123 ..> c0051: `install_locks() calls read()`
- c0123 ..> c0121: `check_uv() constructs FactoryError`
- c0123 ..> c0121: `install_locks() constructs FactoryError`
- c0123 ..> c0121: `no_installer() constructs FactoryError`
- c0123 ..> c0121: `require_manager() constructs FactoryError`
- c0123 ..> c0121: `run_install() constructs FactoryError`
- c0123 ..> c0121: `type in no_installer`
- c0123 ..> c0123: `check_uv() calls install_environment()`
- c0123 ..> c0123: `install_locks() calls sync_fingerprint()`
- c0123 ..> c0123: `run_install() calls install_environment()`
- c0123 ..> c0123: `runtime_ready() calls sync_fingerprint()`
- c0123 ..> c0125: `install_locks() calls write_new()`
- c0123 ..> c0127: `check_uv() calls run_owned()`
- c0123 ..> c0127: `run_install() calls run_owned()`
- c0123 ..> c0127: `runtime_ready() calls run_owned()`
- c0125 ..> c0000: `_generated_parent() calls close()`
- c0125 ..> c0000: `check_skill_file() calls close()`
- c0125 ..> c0001: `replace_generated_json() calls flush()`
- c0125 ..> c0001: `replace_generated_json() calls write()`
- c0125 ..> c0001: `write_new() calls write()`
- c0125 ..> c0049: `read_generated_json() calls load()`
- c0125 ..> c0121: `_generated_parent() constructs FactoryError`
- c0125 ..> c0121: `check_real_path() constructs FactoryError`
- c0125 ..> c0121: `check_skill_file() constructs FactoryError`
- c0125 ..> c0121: `read_generated_json() constructs FactoryError`
- c0125 ..> c0121: `write_definition() constructs FactoryError`
- c0125 ..> c0121: `write_new() constructs FactoryError`
- c0125 ..> c0125: `_generated_parent() calls check_real_path()`
- c0125 ..> c0125: `check_skill_file() calls check_real_path()`
- c0125 ..> c0125: `read_generated_json() calls _generated_parent()`
- c0125 ..> c0125: `remove_generated() calls _generated_parent()`
- c0125 ..> c0125: `replace_generated_json() calls _generated_parent()`
- c0125 ..> c0125: `write_definition() calls read_generated_json()`
- c0125 ..> c0125: `write_definition() calls write_json()`
- c0125 ..> c0125: `write_json() calls write_new()`
- c0125 ..> c0125: `write_new() calls check_real_path()`
- c0127 ..> c0000: `_close_capture_streams() calls close()`
- c0127 ..> c0000: `_terminate_owned_process() calls wait()`
- c0127 ..> c0121: `run_owned() constructs FactoryError`
- c0127 ..> c0127: `_terminate_owned_process() calls _close_capture_streams()`
- c0127 ..> c0127: `run_owned() calls _terminate_owned_process()`
- c0127 ..> c0130: `run_owned() calls check_watch_stop()`
- c0128 ..> c0121: `nonblank() constructs FactoryError`
- c0130 ..> c0129: `watch_stop_scope() constructs WatchStop`
- c0131 ..> c0119: `_api() calls run_command()`
- c0131 ..> c0119: `check_ready() calls run_command()`
- c0131 ..> c0121: `check_ready() constructs FactoryError`
- c0131 ..> c0121: `create_label() constructs FactoryError`
- c0131 ..> c0121: `validate_source() constructs FactoryError`
- c0131 ..> c0131: `_comments() calls _api()`
- c0131 ..> c0131: `_ticket() calls _comments()`
- c0131 ..> c0131: `_ticket() calls _milestone()`
- c0131 ..> c0131: `check_access() calls _api()`
- c0131 ..> c0131: `create_label() calls _api()`
- c0131 ..> c0131: `list_labels() calls _api()`
- c0131 ..> c0131: `list_open() calls _api()`
- c0131 ..> c0131: `list_open() calls _ticket()`
- c0131 ..> c0131: `list_open() calls _validate_issue()`
- c0131 ..> c0132: `_api() calls _reason()`
- c0131 ..> c0132: `_comments() calls _malformed()`
- c0131 ..> c0132: `_validate_issue() calls _malformed()`
- c0131 ..> c0132: `check_access() calls _malformed()`
- c0131 ..> c0132: `create_label() calls _malformed()`
- c0131 ..> c0132: `list_labels() calls _malformed()`
- c0131 ..> c0132: `list_open() calls _malformed()`
- c0131 ..> c0133: `list_labels() constructs Label`
- c0131 ..> c0133: `type in create_label`
- c0131 ..> c0133: `type in list_labels`
- c0131 ..> c0134: `_api() constructs SourceReadError`
- c0131 ..> c0135: `_ticket() constructs Ticket`
- c0131 ..> c0135: `type in _ticket`
- c0131 ..> c0135: `type in list_open`
- c0131 ..> c0136: `type in _api`
- c0131 ..> c0136: `type in _comments`
- c0131 ..> c0136: `type in _ticket`
- c0131 ..> c0136: `type in _validate_issue`
- c0131 ..> c0136: `type in check_access`
- c0131 ..> c0136: `type in create_label`
- c0131 ..> c0136: `type in list_labels`
- c0131 ..> c0136: `type in list_open`
- c0131 ..> c0136: `type in validate_source`
- c0132 ..> c0134: `_malformed() constructs SourceReadError`
- c0132 ..> c0134: `type in _malformed`
- c0132 ..> c0136: `type in _malformed`
- c0134 ..> c0000: `__init__() calls __init__()`
- c0134 --|> c0121: `inherits`
- c0135 --> c0136: `field source`
- c0137 ..> c0133: `type in create_label`
- c0137 ..> c0133: `type in list_labels`
- c0137 ..> c0135: `type in list_open`
- c0137 ..> c0136: `type in check_access`
- c0137 ..> c0136: `type in create_label`
- c0137 ..> c0136: `type in list_labels`
- c0137 ..> c0136: `type in list_open`
- c0137 ..> c0136: `type in validate_source`
- c0138 ..> c0119: `origin() calls run_command()`
- c0138 ..> c0121: `origin() constructs FactoryError`
- c0138 ..> c0139: `origin() calls _resolve_repository()`
- c0139 ..> c0121: `_resolve_repository() constructs FactoryError`
- c0140 ..> c0001: `ensure() calls write()`
- c0140 ..> c0053: `_network_git() calls quote()`
- c0140 ..> c0069: `begin_cleanup_cycle() calls clear()`
- c0140 ..> c0119: `_dispose() calls run_command()`
- c0140 ..> c0119: `_network_git() calls run_command()`
- c0140 ..> c0119: `_read_git() calls run_command()`
- c0140 ..> c0119: `ensure() calls run_command()`
- c0140 --> c0121: `field cleanup_defaults`
- c0140 ..> c0121: `ensure() constructs FactoryError`
- c0140 ..> c0130: `ensure() calls check_watch_stop()`
- c0140 ..> c0140: `_disposal_state() calls _repository_entries()`
- c0140 ..> c0140: `_disposal_state() calls _validate_disposal_origin()`
- c0140 ..> c0140: `_disposal_state() calls _validate_disposal_path()`
- c0140 ..> c0140: `_disposal_state() calls _validate_disposal_refs()`
- c0140 ..> c0140: `_disposal_state() calls _validate_registered_worktree()`
- c0140 ..> c0140: `_dispose() calls _disposal_state()`
- c0140 ..> c0140: `_dispose() calls _network_git()`
- c0140 ..> c0140: `_dispose() calls _network_read()`
- c0140 ..> c0140: `_dispose() calls _read_git()`
- c0140 ..> c0140: `_dispose() calls _repository_entries()`
- c0140 ..> c0140: `_dispose() calls _verify_local_ref_absent()`
- c0140 ..> c0140: `_inspect() calls _read_git()`
- c0140 ..> c0140: `_inspect() calls _repository_entries()`
- c0140 ..> c0140: `_inspect() calls _validate_registered_worktree()`
- c0140 ..> c0140: `_network_git() calls _read_git()`
- c0140 ..> c0140: `_network_read() calls _network_git()`
- c0140 ..> c0140: `_remote_default() calls _network_read()`
- c0140 ..> c0140: `_repository_entries() calls _read_git()`
- c0140 ..> c0140: `_validate_common_directory() calls _read_git()`
- c0140 ..> c0140: `_validate_disposal_origin() calls _read_git()`
- c0140 ..> c0140: `_validate_disposal_path() calls _read_git()`
- c0140 ..> c0140: `_validate_disposal_refs() calls _read_git()`
- c0140 ..> c0140: `_validate_disposal_refs() calls _remote_default()`
- c0140 ..> c0140: `_validate_registered_worktree() calls _validate_common_directory()`
- c0140 ..> c0140: `_validate_registered_worktree() calls _validate_registration()`
- c0140 ..> c0140: `_validate_registered_worktree() calls _validate_target_identity()`
- c0140 ..> c0140: `_validate_target_identity() calls _read_git()`
- c0140 ..> c0140: `_verify_local_ref_absent() calls _read_git()`
- c0140 ..> c0140: `_verify_removed() calls _repository_entries()`
- c0140 ..> c0140: `dispose() calls _dispose()`
- c0140 ..> c0140: `ensure() calls _inspect()`
- c0140 ..> c0140: `inspect() calls _inspect()`
- c0140 ..> c0140: `repository_identity() calls _read_git()`
- c0140 ..> c0140: `target_branch() calls _read_git()`
- c0140 ..> c0140: `verify_removed() calls _verify_removed()`
- c0140 ..> c0141: `_repository_entries() calls _worktree_entries()`
- c0140 ..> c0143: `_disposal_state() constructs WorktreeProblem`
- c0140 ..> c0143: `_dispose() constructs WorktreeProblem`
- c0140 ..> c0143: `_inspect() constructs WorktreeProblem`
- c0140 ..> c0143: `_network_read() constructs WorktreeProblem`
- c0140 ..> c0143: `_repository_entries() constructs WorktreeProblem`
- c0140 ..> c0143: `_validate_common_directory() constructs WorktreeProblem`
- c0140 ..> c0143: `_validate_disposal_origin() constructs WorktreeProblem`
- c0140 ..> c0143: `_validate_disposal_path() constructs WorktreeProblem`
- c0140 ..> c0143: `_validate_disposal_refs() constructs WorktreeProblem`
- c0140 ..> c0143: `_validate_registration() constructs WorktreeProblem`
- c0140 ..> c0143: `_validate_target_identity() constructs WorktreeProblem`
- c0140 ..> c0143: `_verify_local_ref_absent() constructs WorktreeProblem`
- c0140 ..> c0143: `_verify_removed() constructs WorktreeProblem`
- c0140 ..> c0143: `dispose() constructs WorktreeProblem`
- c0140 ..> c0144: `_read_git() constructs WorktreeReadError`
- c0140 ..> c0144: `ensure() constructs WorktreeReadError`
- c0140 ..> c0144: `inspect() constructs WorktreeReadError`
- c0140 ..> c0144: `repository_identity() constructs WorktreeReadError`
- c0140 ..> c0144: `target_branch() constructs WorktreeReadError`
- c0140 ..> c0144: `verify_removed() constructs WorktreeReadError`
- c0143 ..> c0000: `__init__() calls __init__()`
- c0143 --|> c0121: `inherits`
- c0144 --|> c0121: `inherits`

## Type key

- Type1: `int | None`
- Type2: `object | None`
- Type3: `str | None`
- Type4: `tuple[Path, Path, int]`
- Type5: `dict | None`
- Type6: `dict[str, str]`
- Type7: `tuple[Path, Path]`
- Type8: `dict[str, str] | None`
- Type9: `Callable[[str], None] | None`
- Type10: `threading.Thread | None`
- Type11: `subprocess.Popen | None`
- Type12: `Callable[[ForgetfulConnection, str], dict[str, str]]`
- Type13: `Callable[[ForgetfulConnection], list[str]]`
- Type14: `dict[tuple[str, Path], list[str]]`
- Type15: `bool | None`
- Type16: `Path | None`
- Type17: `dict[str, bytes]`
- Type18: `tuple[str, ...]`
- Type19: `dict[Path, None]`
- Type20: `frozenset[tuple[int, int]]`
- Type21: `Callable[[str], bool]`
- Type22: `Callable[[str], None]`
- Type23: `tuple[str, ...] | list[str]`
- Type24: `Mapping[str, str]`
- Type25: `socket.socket | None`
- Type26: `DiscordSettings | None`
- Type27: `DiscordLink | None`
- Type28: `tuple[FactoryConfiguration, InitialAgentChoices]`
- Type29: `list[Path] | None`
- Type30: `ForgetfulConnection | None`
- Type31: `list[str] | tuple[str, ...]`
- Type32: `int | dict`
- Type33: `int | dict | str`
- Type34: `WatchLog | None`
- Type35: `BaseException | None`
- Type36: `Callable[[WatchLog], None]`
- Type37: `str | Path`
- Type38: `FactoryConfiguration | None`
- Type39: `tuple[int, int]`
- Type40: `Iterator[PlainWatchObservation | None]`
- Type41: `tuple[RepositoryReference, ...]`
- Type42: `tuple[int, ...] | None`
- Type43: `'CleanupSet'`
- Type44: `ChatChannel | None`
- Type45: `dict[int, int]`
- Type46: `tuple | None`
- Type47: `dict[str, set[int]]`
- Type48: `tuple[dict, dict] | None`
- Type49: `dict[int, list[dict]]`
- Type50: `list[dict] | None`
- Type51: `list[CompletedWork] | None`
- Type52: `CleanupState | None`
- Type53: `Callable[[str], str]`
- Type54: `Callable[[ForgetfulConnection], Sequence[ToolInstaller]]`
- Type55: `Callable[[list[str]], None]`
- Type56: `Callable[[str, str], bool]`
- Type57: `list[str] | None`
- Type58: `dict[str, RepositoryReference]`
- Type59: `dict[TicketSource, tuple[Label, ...]]`
- Type60: `Callable[[], FactoryConfiguration | None]`
- Type61: `tuple[ToolInstaller | None, str | None]`
- Type62: `tuple[list[dict], list[dict]]`
- Type63: `tuple[Ticket, dict] | None`
- Type64: `Ticket | None`
- Type65: `tuple[int, ...]`
- Type66: `Callable[[], Launch]`
- Type67: `Callable[[], bool]`
- Type68: `Callable[[str, BaseException | None], None]`
- Type69: `tuple[set[str], bool]`
- Type70: `dict[TicketSource, tuple[Ticket, ...]]`
- Type71: `tuple[TicketSource, ...]`
- Type72: `tuple[Ticket, ...]`
- Type73: `dict[str, Ticket]`
- Type74: `BlockedWork | None`
- Type75: `tuple[Ticket, ...] | None`
- Type76: `dict[str, BlockedWork]`
- Type77: `dict[TicketSource, int]`
- Type78: `Callable[[], dict | None]`
- Type79: `tuple[str | None, str | None]`
- Type80: `tuple[Path, ...]`
- Type81: `float | None`
- Type82: `tuple[Label, ...]`
- Type83: `list[tuple[int, str, str]]`
- Type84: `dict[str, list[str] | FactoryError]`
- Type85: `tuple[Path, list[dict]]`
- Type86: `tuple[Path, Path] | None`
- Type87: `tuple[Path, Path, dict | None]`

## Signature key

- Signature1: `+interact(session: unknown, reader: unknown, reply: unknown, name: unknown,
  deadlines: unknown, persistent: unknown, startup_warning: unknown, replies: unknown) None`
- Signature2: `+send_line(session: unknown, line: unknown, reply: unknown, deadlines: unknown,
  persistent: unknown) bool`
- Signature3: `+open_session(state: unknown, shell: unknown, resources_type: unknown, config:
  unknown, reply: unknown, opened: unknown) None`
- Signature4: `+replace_failed_exit_task(state: unknown, exit_task: unknown, session: unknown,
  config: unknown, reply: unknown, failed: unknown) unknown`
- Signature5: `+supervise_session(state: unknown, reader: unknown, config: unknown, reply: unknown)
  None`
- Signature6: `-_remove_control_socket(server: unknown, endpoint: unknown, socket_identity: unknown)
  None`
- Signature7: `-_cleanup(server: unknown, endpoint: unknown, socket_identity: unknown, observer:
  unknown, disconnected: unknown) None`
- Signature8: `+main(workspace: unknown, python: unknown, directory: unknown, endpoint: unknown,
  handover: unknown) unknown`
- Signature9: `-__init__(workspace: Path, python: str, deadlines: AgentShellLifecycleDeadlines,
  host: SessionHost) unknown`
- Signature10: `+start_owner(workspace: Path, python: str, environment: dict, launch: dict,
  deadlines: AgentShellLifecycleDeadlines, host: SessionHost) dict`
- Signature11: `-__init__(python: str, environment: dict[str, str] | None, resources: dict | None,
  prompt: str | None, cwd: str | None, model: str | None, effort: str | None, deadlines:
  AgentShellLifecycleDeadlines, host: SessionHost, channel: Channel, replies: bool, output:
  Callable[[str], None] | None) unknown`
- Signature12: `-__init__(workspace: Path, term_grace: float, role_environment:
  Callable[[ForgetfulConnection, str], dict[str, str]], missing_tools:
  Callable[[ForgetfulConnection], list[str]]) unknown`
- Signature13: `+validate_setup(connection: ForgetfulConnection, include_home_system_prompt: bool,
  include_memory_extension: bool) None`
- Signature14: `+prepare_roles(choices: InitialAgentChoices, execution_enabled: bool, repositories:
  Sequence[str], connection: ForgetfulConnection) None`
- Signature15: `+validate_worker_models(choices: InitialAgentChoices, repositories: Sequence[str],
  connection: ForgetfulConnection) None`
- Signature16: `-_write_agent(name: unknown, model: unknown, effort: unknown, description: unknown,
  children: unknown, resources: unknown) unknown`
- Signature17: `-__init__(settings: DiscordSettings, env_file: Path, explicit_env_file: bool, warn:
  Callable[[str], None], command: tuple[str, ...] | list[str], environment: Mapping[str, str],
  close_wait: float) unknown`
- Signature18: `+build_tools(workspace: Path, connection: ForgetfulConnection, term_grace: float)
  unknown`
- Signature19: `+build_watcher(python: str, config: FactoryConfiguration, workspace: Path, terminal:
  unknown, deadlines: DeadlinePolicy, observation: unknown, warn: Callable[[str], None],
  chat_interval: float, pi_output: Callable[[str], None] | None) WatchFactory`
- Signature20: `+prepare_foreman_launch(config: FactoryConfiguration, workspace: Path, complete:
  unknown, term_grace: float) unknown`
- Signature21: `+build_start_foreman(workspace: Path, python: str, deadlines: DeadlinePolicy)
  StartForeman`
- Signature22: `-_configure_new_factory(application: InitialiseFactory, workspace: Path, args:
  argparse.Namespace, paths: list[Path] | None, connection: ForgetfulConnection, home: str)
  tuple[FactoryConfiguration, InitialAgentChoices]`
- Signature23: `-_check_existing_connection(args: argparse.Namespace, existing: ForgetfulConnection,
  executable: str | None) None`
- Signature24: `-_connection(args: argparse.Namespace, workspace: Path, existing:
  ForgetfulConnection | None) ForgetfulConnection`
- Signature25: `-_prepare_foreman(application: unknown, connection: unknown, args: unknown,
  prepared: unknown) unknown`
- Signature26: `-_select_model(application: unknown, connection: unknown, home: str, requested: str
  | None, owner: str | None) str`
- Signature27: `-_select_project(application: InitialiseFactory, connection: ForgetfulConnection,
  workspace: Path) int`
- Signature28: `-_owner_choices(args: argparse.Namespace, choices: InitialAgentChoices)
  InitialAgentChoices`
- Signature29: `-_prompt_coordinator_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature30: `-_foreman_memory_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, connection: ForgetfulConnection) InitialAgentChoices`
- Signature31: `-_worker_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature32: `-_complete_setup(application: InitialiseFactory, config: FactoryConfiguration,
  workspace: Path, login: bool, initial: bool) None`
- Signature33: `-_finish_existing_setup(application: InitialiseFactory, config:
  FactoryConfiguration, args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int |
  dict`
- Signature34: `-_discover_worker_models(harness: unknown, role: unknown, application:
  InitialiseFactory, args: argparse.Namespace, workspace: Path, state: _InitialSetupState) unknown`
- Signature35: `-_validate_initial_model(application: InitialiseFactory, args: argparse.Namespace,
  choices: InitialAgentChoices, home: str, workspace: Path, state: _InitialSetupState)
  FactoryConfiguration`
- Signature36: `-_start_initial_setup(application: InitialiseFactory, args: argparse.Namespace,
  workspace: Path, paths: list[Path] | None, deadlines: DeadlinePolicy) int | dict`
- Signature37: `-_initialise_locked(args: argparse.Namespace, workspace: Path, deadlines:
  DeadlinePolicy) int | dict | str`
- Signature38: `-_launch_setup_foreman(application: unknown, config: unknown, workspace: unknown,
  args: unknown, deadlines: unknown) unknown`
- Signature39: `+update_resources(args: argparse.Namespace, workspace: Path, deadlines:
  DeadlinePolicy) int`
- Signature40: `-__init__(code: str, diagnostic: str, plan_id: int | None, plan_ids: tuple[int, ...]
  | None, task_ids: tuple[int, ...] | None, candidate_task_ids: tuple[int, ...] | None, paths:
  tuple[str, ...], cause: str | None) unknown`
- Signature41: `+send(subject: str, error: FactoryError, scope: str, code: str, retry: str,
  identities: unknown) None`
- Signature42: `-__init__(records: FactoryRecords, worktrees: Worktrees, receipts: CleanupReceipts,
  ticketing: Ticketing) unknown`
- Signature43: `-_finish_plans(done: list[CompletedWork], references: dict[str, set[int]], alerts:
  WatcherAlerts) bool`
- Signature44: `-_claim_indexes(inventory: list[dict], plans: list[dict], tasks: dict[int,
  list[dict]], identities: dict[str, str], alerts: WatcherAlerts) tuple[dict, dict] | None`
- Signature45: `-_dispose(work: CompletedWork, mapping: dict, claims: dict, references: dict,
  identities: dict[str, str], alerts: WatcherAlerts, report: unknown) bool`
- Signature46: `-_mapping_identity(plan_id: int, reference: str, mapping: dict, workspace: str |
  None) CleanupSet`
- Signature47: `+agree_definition_of_done(agreement: AgreementStore, config: FactoryConfiguration,
  ask: Callable[[str], str], say: Callable[[str], None]) bool`
- Signature48: `-__init__(planning: PlanStore, workspace: Path, config: FactoryConfiguration,
  repositories: LocalRepositories, forge: Forge, ticketing: Ticketing) unknown`
- Signature49: `-__init__(tracking: Ticketing, storage: ConfigurationStore, repositories:
  LocalRepositories, forge: Forge, team: AgentTeam, planning: PlanningSetup, tools:
  Callable[[ForgetfulConnection], Sequence[ToolInstaller]]) unknown`
- Signature50: `-__init__(planning: PlanStore, worktrees: Worktrees, workspace: Path, config:
  FactoryConfiguration, repositories: LocalRepositories, forge: Forge, ticketing: Ticketing)
  unknown`
- Signature51: `-_setup_ownership(plan_id: int, issue: Ticket, context: dict, initial_mappings:
  list[dict]) tuple[list[dict], list[dict]]`
- Signature52: `-_create_ownership(plan_id: int, external_ref: str, context: dict, mappings:
  list[dict]) list[dict]`
- Signature53: `-_validate_recovery_candidates(owners: list[dict], current_ids: tuple[int, ...],
  known_ids: tuple[int, ...] | None) None`
- Signature54: `-_ensure_validated_mapping(repository: RepositoryReference, mapping: dict, recorded:
  bool) None`
- Signature55: `-__init__(lease: WatchLease, owner: PersistentForeman, channel: Channel, prepare:
  Callable[[], Launch]) unknown`
- Signature56: `-__init__(tracking: Ticketing, terminal: ForemanTerminal, scaffold: ScaffoldIssue,
  cleanup: CleanupCompleted, chat: ChatChannel | None, chat_interval: float) unknown`
- Signature57: `+run(config: FactoryConfiguration, workspace: Path, interval: float,
  choose_existing: Callable[[], bool], report: Callable[[str], None], report_error: Callable[[str,
  BaseException | None], None]) None`
- Signature58: `-_watch(config: FactoryConfiguration, interval: float, existing: bool, report:
  Callable[[str], None], report_error: Callable[[str, BaseException | None], None]) None`
- Signature59: `-_remember_inventory_candidate(reference: str, plan_ids: list[int], state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature60: `-_recover_work(subject: str, work: BlockedWork, state: _WatchState, alerts:
  WatcherAlerts, report: Callable[[str], None]) _WorkAction`
- Signature61: `-_handle_recovery_repository_problem(work: BlockedWork, error: RepositoryProblem,
  state: _WatchState, alerts: WatcherAlerts) None`
- Signature62: `-_handle_recovery_read_problem(work: BlockedWork, error: ScaffoldReadProblem,
  alerts: WatcherAlerts) None`
- Signature63: `-_complete_recovery(subject: str, work: BlockedWork, result: tuple[Ticket, dict] |
  None, state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) None`
- Signature64: `-_read_sources(sources: tuple[TicketSource, ...], config: FactoryConfiguration,
  existing: bool, state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None])
  dict[TicketSource, tuple[Ticket, ...]]`
- Signature65: `-_process_sources(current: dict[TicketSource, tuple[Ticket, ...]], config:
  FactoryConfiguration, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature66: `-_process_source(source: TicketSource, issues: tuple[Ticket, ...], repository:
  RepositoryReference, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature67: `-_baseline_source(source: TicketSource, issues: tuple[Ticket, ...], state:
  _WatchState, report: Callable[[str], None]) None`
- Signature68: `-_repository_for_source(config: FactoryConfiguration, source: TicketSource)
  RepositoryReference`
- Signature69: `-_include_pending_lookups(source: TicketSource, current: dict[str, Ticket],
  pending_lookup: dict[str, Ticket]) None`
- Signature70: `-_process_issues(issues: tuple[Ticket, ...], eligible: set[str], repository:
  RepositoryReference, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature71: `-_process_issue(issue: Ticket, eligible: set[str], repository: RepositoryReference,
  state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) _WorkAction`
- Signature72: `-_handle_intake_repository_problem(issue: Ticket, repository: RepositoryReference,
  error: RepositoryProblem, state: _WatchState, alerts: WatcherAlerts) None`
- Signature73: `-_handle_intake_read_problem(issue: Ticket, error: ScaffoldReadProblem, state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature74: `-_handle_intake_scaffold_problem(issue: Ticket, error: ScaffoldProblem, state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature75: `-_complete_intake(issue: Ticket, scaffold: dict | None, work: BlockedWork | None,
  state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) None`
- Signature76: `-_submit(issue: Ticket, scaffold: dict | None, seen: dict[str, str], report:
  Callable[[str], None], recovered: bool) None`
- Signature77: `-_read_issues(source: TicketSource, config: FactoryConfiguration, state:
  _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) tuple[Ticket, ...] | None`
- Signature78: `-__init__(plain: Callable[[], dict | None], owner: PersistentForeman, storage:
  ConfigurationStore, team: AgentTeam) unknown`
- Signature79: `+role_environment(workspace: Path, connection: ForgetfulConnection, pi_home: str |
  None, hidden: Iterable[str]) dict[str, str]`
- Signature80: `-__init__(workspace: Path, connection: ForgetfulConnection, execution_enabled: bool,
  term_grace: float) unknown`
- Signature81: `+run_install(args: list[str], cwd: Path, term_grace: float, interactive: bool,
  extra_env: dict[str, str] | None) str`
- Signature82: `+run_owned(args: list[str], cwd: Path, env: dict[str, str], login: bool, timeout:
  float | None, term_grace: float) str`
- Signature83: `-_validate_registered_worktree(root: Path, target: Path, branch: str, path: str,
  match: dict) None`
- Signature84: `-_disposal_state(repository: str, branch: str, path: str, remote: str,
  target_branch: str) tuple[Path, Path, dict | None]`

## Extraction warnings

- `Unresolved or out-of-scope base: AgentTeam -> Protocol`
- `Unresolved or out-of-scope base: AgreementStore -> Protocol`
- `Unresolved or out-of-scope base: Channel -> Protocol`
- `Unresolved or out-of-scope base: ChatChannel -> Protocol`
- `Unresolved or out-of-scope base: CleanupMarkerError -> ValueError`
- `Unresolved or out-of-scope base: CleanupReceipts -> Protocol`
- `Unresolved or out-of-scope base: ConfigurationStore -> Protocol`
- `Unresolved or out-of-scope base: Delivery -> Enum`
- `Unresolved or out-of-scope base: FactoryError -> Exception`
- `Unresolved or out-of-scope base: ForemanTerminal -> Protocol`
- `Unresolved or out-of-scope base: Forge -> Protocol`
- `Unresolved or out-of-scope base: LocalRepositories -> Protocol`
- `Unresolved or out-of-scope base: PersistentForeman -> Protocol`
- `Unresolved or out-of-scope base: PlanStore -> Protocol`
- `Unresolved or out-of-scope base: PlanningSetup -> Protocol`
- `Unresolved or out-of-scope base: SessionHost -> Protocol`
- `Unresolved or out-of-scope base: Ticketing -> Protocol`
- `Unresolved or out-of-scope base: ToolInstaller -> Protocol`
- `Unresolved or out-of-scope base: WatchLease -> Protocol`
- `Unresolved or out-of-scope base: Worktrees -> Protocol`
- `Unresolved or out-of-scope base: _Handler -> TimedRotatingFileHandler`
- `Unresolved or out-of-scope base: _PrintableFormatter -> logging.Formatter`
- `Unresolved or out-of-scope base: _UncachedLoader -> importlib.machinery.SourceFileLoader`
- `Unresolved or out-of-scope base: _WorkAction -> Enum`
