# Mermaid class diagrams

Declared types and signatures; unknown types are `unknown`. Receivers are omitted.
Fields are associations, not lifetime ownership. Calls are static heuristic estimates.
Members and connections within each view are uncapped.
Parallel arrows are summarized.
Cross-diagram relationships are retained in the complete relationship list.

Included: 175 boxes. Calls without in-scope endpoints: 0.

## Test filtering

Mode: exclude.
Saved detector version: 2.
Test paths: `tests`.
Keep paths: none.
Calls removed by test filtering: 7286. Type relationships removed: 151.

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
- `tests/fake_hc.py`: 94 source occurrences (test-path).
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
- `tests/test_herdr_client.py`: 40 source occurrences (test-path).
- `tests/test_herdr_foreman_owner.py`: 71 source occurrences (test-path).
- `tests/test_herdr_forgetful_memory.py`: 23 source occurrences (test-path).
- `tests/test_herdr_launcher.py`: 56 source occurrences (test-path).
- `tests/test_herdr_lifecycle.py`: 70 source occurrences (test-path).
- `tests/test_herdr_mod.py`: 15 source occurrences (test-path).
- `tests/test_herdr_multi_harness_owners.py`: 76 source occurrences (test-path).
- `tests/test_herdr_runtime_config.py`: 27 source occurrences (test-path).
- `tests/test_herdr_zero_pi_lifecycle.py`: 80 source occurrences (test-path).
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
- `tests/test_runtime_host.py`: 32 source occurrences (test-path).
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
    class c0000["ForgetfulFactoryMod"] {
        <<class>>
        init(_props: unknown, cx: unknown) unknown
        activeWorkspace(workspaces: unknown) unknown
        resolveExecutable(workspace: unknown, config: unknown, machine: unknown) unknown
        runForgetful(Signature1)
        fetchWorkspacePlans(active: unknown, config: unknown, exe: unknown) unknown
        loadWorkspaceState(active: unknown, seq: unknown) unknown
        refresh(cx: unknown) unknown
        renderBadge(t: unknown, text: unknown, color: unknown) unknown
        renderTaskRow(t: unknown, planId: unknown, task: unknown) unknown
        renderPlanCard(t: unknown, plan: unknown) unknown
        renderFleetMember(Signature2)
        renderHeader(t: unknown, overlayId: unknown) unknown
        renderWorkspaceTabs(t: unknown, workspaces: unknown, active: unknown) unknown
        renderWorkspaceBody(Signature3)
        render(cx: unknown) unknown
    }
    class c0001["docs/herdr-mod/forgetful-factory/main.js"] {
        <<module>>
        trimTrailingSlashes(path: unknown) unknown
        stepTomlQuote(ch: unknown, state: unknown) unknown
        stripTomlComment(line: unknown) unknown
        parseTomlValue(raw: unknown) unknown
        validateSafeString(Signature4)
        validateForgetfulExecutable(raw: unknown) unknown
        isLoopbackHost(hostname: unknown) unknown
        validateServerUrl(raw: unknown) unknown
        parseTomlHeader(line: unknown) unknown
        extractForgetfulSection(tomlText: unknown) unknown
        buildForgetfulConfig(raw: unknown) unknown
        parseForgetfulToml(tomlText: unknown) unknown
        inferRole(term: unknown, depth: unknown) unknown
        inferMachine(term: unknown, spaceById: unknown) unknown
        readTermStatus(term: unknown) unknown
        readTermReport(term: unknown) unknown
        normalizeTrustedWorkspaces(trustedWorkspaces: unknown) unknown
        resolveWorkspaceForTerm(term: unknown, byAddr: unknown) unknown
        groupTerminalsByWorkspace(Signature5)
        sortWorkspaceTerms(a: unknown, b: unknown) unknown
        appendFleetNode(Signature6)
        buildSortedFleet(group: unknown) unknown
        discoverWorkspaces(Signature7)
        resolveExecutablePath(Signature8)
        buildForgetfulCommand(Signature9)
        tryParseForgetfulObject(text: unknown) unknown
        parseForgetfulJson(stdout: unknown) unknown
        accumulateTask(counts: unknown, task: unknown) unknown
        summarizeTasks(tasks #61; #91;#93;: unknown) unknown
        openTerminal(Signature10)
        statusColor(t: unknown, status: unknown) unknown
        taskRowColor(t: unknown, state: unknown, blocked: unknown) unknown
        planStatusColor(t: unknown, status: unknown) unknown
    }
    class c0002["BorrowedForemanTerminal"] {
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
    class c0003["CopiedStderr"] {
        <<class>>
        -__init__(stream: unknown, descriptor: int) unknown
        +stream: unknown
        +copy: Type1
        +lock: unknown
        +write(text: str) int
        +flush() None
        -__getattr__(name: unknown) unknown
    }
    class c0004["SessionState"] {
        <<class>>
        +host: object
        +session: Type2
        +worker: Type1
        +worker_error: Type3
        +cleanup_known: bool
    }
    class c0005["_UncachedLoader"] {
        <<class>>
        +set_data(path: unknown, data: unknown, _mode: unknown) unknown
    }
    class c0006["src/forgetful_factory/agents/adapters/agentshell/controller.py"] {
        <<module>>
        +ready(session: unknown) None
        +forward_replies(session: unknown, reply: unknown) None
        +interact(Signature11)
        +become_ready(session: unknown, name: unknown, deadlines: unknown) None
        +send_line(Signature12)
        +worker_exited(descriptor: unknown) None
        +resume_exit_observation(session: unknown) int
        +runtime() unknown
        +load_host(kind: str) unknown
        +validate_launch_config(config: unknown) None
        +build_shell(config: unknown) unknown
        +open_session(Signature13)
        +capture_worker(state: unknown, reply: unknown) None
        +replace_failed_exit_task(Signature14)
        +cancel_tasks(tasks: unknown) None
        +supervise_session(Signature15)
        +close_session(state: unknown, config: unknown, reply: unknown) None
        +serve(reader: unknown, config: unknown, reply: unknown, opened: unknown) None
        +control(reply: unknown) None
        +main(reply: unknown) int
        +reply(value: unknown) unknown
    }
    class c0007["src/forgetful_factory/agents/adapters/agentshell/foreman_runtime.py"] {
        <<module>>
        +runtime_directory(workspace: Path, create: bool) Path
        +factory_launcher(workspace: Path, python: str) Path
    }
    class c0008["src/forgetful_factory/agents/adapters/agentshell/model_catalog.py"] {
        <<module>>
        +main() None
    }
    class c0009["ForemanOwner"] {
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
        -_remove_control_socket(Signature16)
        -_cleanup(Signature17)
        +run(handover: unknown, endpoint: unknown) unknown
    }
    class c0010["src/forgetful_factory/agents/adapters/agentshell/owner.py"] {
        <<module>>
        -_validate_target(target: unknown) None
        -_controller_event(line: bytes) dict
        -_watcher_request(line: bytes) dict
        -_acquire_owner_lock(directory: Path, workspace: Path) int
        -_prepare_owner_startup(workspace: Path) Type4
        +main(Signature18)
        -_report_startup_error(handover: unknown, error: unknown) None
        +entrypoint() None
    }
    class c0011["AgentShellOwner"] {
        <<class>>
        -__init__(Signature19)
        +workspace: unknown
        +python: unknown
        +deadlines: unknown
        +host: unknown
        +saved() Type5
        +status() dict
        +start(environment: Type6, launch: dict) dict
        +report() Type5
    }
    class c0012["src/forgetful_factory/agents/adapters/agentshell/owner_client.py"] {
        <<module>>
        -_is_tmux_target(target: dict) bool
        -_is_herdr_target(target: dict) bool
        -_is_valid_target(target: object) bool
        -_reply(stream: unknown) dict
        +read_state(workspace: Path) Type5
        +request(workspace: Path, operation: str, fields: unknown) dict
        +start_owner(Signature20)
        +report_owner_status(workspace: Path, recovery_target: str) Type5
    }
    class c0013["AgentShellRuntimeInstall"] {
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
    class c0014["AgentShellTerminal"] {
        <<class>>
        -__init__(Signature21)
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
    class c0015["src/forgetful_factory/agents/adapters/agentshell/tmux_host.py"] {
        <<module>>
        +retain_identity(session: unknown, reply: unknown) None
        +pin_worker(target: unknown) int
    }
    class c0016["HarnessCliInstall"] {
        <<class>>
        -__init__(workspace: Path, harnesses: Type12) None
        +workspace: unknown
        +executables: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0017["src/forgetful_factory/agents/adapters/herdr/cli_install.py"] {
        <<module>>
        +required_harness_executables(harnesses: Type12) list[str]
    }
    class c0018["HerdrClient"] {
        <<class>>
        -__init__(Signature22)
        +workspace: unknown
        +session: unknown
        +hc_executable: unknown
        +env: unknown
        +request_timeout: unknown
        -_conn: Type16
        -_rpc_lock: Type17
        -_rpc_lock_loop: Type18
        -_next_id: unknown
        -__aenter__() Self
        -__aexit__(#42;exc: object) None
        -_lock() asyncio.Lock
        -_resolved_session() str
        -_resolve_executable() str
        -_connect_command() list[str]
        -_drain_stderr(stream: Type19, lines: collections.deque[str]) None
        -_open_connection() _ConnectProcess
        -_close_connection(conn: Type16) None
        +close() None
        -_drop_connection() None
        -_ensure_connection() _ConnectProcess
        -_eof_error(conn: _ConnectProcess, context: str) HerdrError
        -_decode_json_line(raw: bytes, context: str) Type20
        -_match_rpc_reply(message: Type20, req_id: int, method: str) Type21
        -_send_and_await(conn: _ConnectProcess, method: str, params: Type22, budget: float) Any
        -_rpc_once(method: str, params: Type22, budget: float) Any
        -_rpc(method: str, params: Type22, idempotent: bool, budget: Type23) Any
        +server_status() Type20
        +get_terminal(terminal_id: str) Type20
        -_extract_core_id(status: Type20) Type3
        +inspect_terminal(terminal_id: str) Type20
        -_validate_captured_target(terminal_id: str, status: Type20, info: Type20) HerdrTarget
        +capture_target(terminal_id: str) HerdrTarget
        -_build_run_params(Signature23)
        -_cleanup_failed_run(address: str) None
        +run_terminal(Signature24)
        +verify_target(target: HerdrTarget) Type20
        +send_text(Signature25)
        +send_keys(target: HerdrTarget, keys: Sequence[str], caller: Type3) Type20
        +read_terminal(target: HerdrTarget, lines: int, caller: Type3) str
        +kill_terminal(terminal_id: str, caller: Type3) None
        +remove_terminal(terminal_id: str, caller: Type3) None
        -_process_notification(message: Type20, last_seq: int, finished_seen: set[str]) Type25
        -_subscribe_params(terminal_id: Type3, children_of: Type3, labels: Type8) Type20
        -_open_subscription(conn: _ConnectProcess, params: Type20) Type26
        +subscribe_events(terminal_id: Type3, children_of: Type3, labels: Type8) Type27
        -_run_sync(factory: Type28) T
        +server_status_sync() Type20
        +get_terminal_sync(terminal_id: str) Type20
        +inspect_terminal_sync(terminal_id: str) Type20
        +capture_target_sync(terminal_id: str) HerdrTarget
        +run_terminal_sync(Signature26)
        +verify_target_sync(target: HerdrTarget) Type20
        +send_text_sync(Signature27)
        +send_keys_sync(target: HerdrTarget, keys: Sequence[str], caller: Type3) Type20
        +read_terminal_sync(target: HerdrTarget, lines: int, caller: Type3) str
        +kill_terminal_sync(terminal_id: str, caller: Type3) None
        +remove_terminal_sync(terminal_id: str, caller: Type3) None
    }
    class c0019["HerdrError"] {
        <<class>>
        -__init__(message: str, code: Type1, kind: Type3, hint: Type3, data: Any) None
        +code: unknown
        +kind: unknown
        +hint: unknown
        +data: unknown
    }
    class c0020["HerdrTarget"] {
        <<class>>
        +session: str
        +core_id: str
        +server_pid: int
        +terminal_id: str
        +created_ms: int
        +terminal_pid: int
        -__post_init__() None
        +to_dict() Type29
    }
    class c0021["_ConnectProcess"] {
        <<class>>
        +process: asyncio.subprocess.Process
        +loop: asyncio.AbstractEventLoop
        +stderr_lines: collections.deque[str]
        +stderr_task: asyncio.Task[None]
        +is_usable(current_loop: asyncio.AbstractEventLoop) bool
    }
    class c0022["_RpcReplyError"] {
        <<class>>
        -__init__(error: HerdrError) None
        +error: unknown
    }
    class c0023["_UnexpectedEof"] {
        <<class>>
        -__init__(error: HerdrError) None
        +error: unknown
    }
    class c0024["src/forgetful_factory/agents/adapters/herdr/client.py"] {
        <<module>>
        -_require_nonempty_str(value: object, field: str) str
        -_require_positive_int(value: object, field: str) int
        +validate_herdr_target(value: object) HerdrTarget
        -_sanitize_workspace_name(workspace: Path) str
        +foreman_labels(workspace: Path, space: Type3, tab: Type3, ui_labels: bool) Type6
        -_validate_send_text(text: str) str
        -_rpc_error_from_payload(error: object) HerdrError
        -_synthetic_finished_events(terminals: object, seq: int, finished_seen: set[str]) Type30
    }
    class c0025["RoleDefinition"] {
        <<class>>
        +name: str
        +description: str
        +agent_type: Type3
        +model: Type3
        +effort: Type3
        +directory: Path
        +cwd: Type31
        +can_delegate: bool
        +resources: dict
        +skill_sources: Type32
        +skill_files: Type33
        +agents_md: Type31
    }
    class c0026["src/forgetful_factory/agents/adapters/herdr/launcher.py"] {
        <<module>>
        -_js_hook_preamble(app_name: str) str
        -_encode_b64(text: str) str
        -_normalize_app(app: Type3) Type3
        +format_osc7501(state: str, app: Type3, title: Type3, msg: Type3, kind: Type3) str
        -_runtime_directory(workspace: Path, create: bool) Path
        +herdr_role_launcher(workspace: Path, python: str) Path
        -_resolve_osc_target(env: Type34) Type3
        -_emit_osc7501(sequence: str, target: Type3) None
        -_append_event(events_file: Type3, record: dict) None
        -_local_path(directory: Path, value: str, field: str) Path
        -_agents_md_description(path: Path) str
        -_validate_resources(value: object) dict
        -_read_agent_json(path: Path) dict
        -_resolve_role_skills(role_dir: Path, resources: dict) Type35
        -_validate_selector(value: Type3, field: str) Type3
        -_resolve_agent_type(Signature28)
        -_resolve_model_and_effort(Signature29)
        -_validate_loaded_role(name: str, agent_type: Type3, model: Type3, effort: Type3) None
        -_role_name_and_description(raw: dict, role_dir: Path, agents_md: Path) Type37
        -_load_role_dir(Signature30)
        +discover_roles(workspace: Path, environment: Type34) list[dict]
        -_find_path_role(candidate: Path, raw_ws: Type31) Type38
        -_infer_workspace_from_role(resolved_dir: Path, raw_ws: Type31) Path
        -_find_named_role_dir(ws: Path, role_arg: str, environment: Type34) Type31
        -_resolve_role_target(role_arg: str, workspace: Type31, environment: Type34) Type39
        -_parse_depth(value: str, name: str) int
        -_workspace_secret_names(workspace: Path) set[str]
        -_safe_child_record_path(directory: Path, record_id: str) Path
        -_terminals_directory(workspace: Path, create: bool) Path
        -_read_private_json(path: Path) Type5
        -_probe_hc_terminal(Signature31)
        -_inspect_previous_terminal(Signature32)
        -_save_root_env(workspace: Path, env: Type34, hc_snapshot: Type5) None
        -_merge_saved_root_env(workspace: Path, environment: Type34) Type6
        -_verify_parent_record(Signature33)
        -_lookup_parent_terminal_policy(Signature34)
        -_record_terminal_policy(Signature35)
        -_sessions_directory(workspace: Path, create: bool) Path
        -_session_record_path(workspace: Path, session_id: str, create: bool) Path
        -_lock_session_file(workspace: Path, session_id: str) unknown
        -_write_session_record(path: Path, record: dict) None
        -_read_session_record(workspace: Path, session_id: str) Type5
        -_update_native_session_id(session_file: Type3, native_id: object) None
        -_strip_hidden_secrets(env: Type6, workspace: Path) None
        -_prepend_runtime_bins(env: Type6, workspace: Path) None
        -_apply_root_defaults(env: Type6, role: RoleDefinition) None
        -_scoped_environment(Signature36)
        -_role_guidance_text(Signature37)
        -_prompt_with_skills(role: RoleDefinition, launch_cwd: Path, prompt: Type3) Type3
        -_append_pi_isolation_flags(Signature38)
        -_build_pi_command(Signature39)
        -_build_claude_command(Signature40)
        -_build_codex_command(Signature41)
        -_prepare_opencode_config(Signature42)
        -_build_opencode_command(Signature43)
        -_write_antigravity_skills(role: RoleDefinition, agents_cfg_dir: Path) None
        -_build_antigravity_command(Signature44)
        -_copy_winsize(src_fd: int, dst_fd: int) None
        -_poll_startup_ready(process: subprocess.Popen, on_ready: Type42) bool
        -_run_subprocess(Signature45)
        -_write_all(fd: int, payload: bytes) None
        -_open_agy_pty(command: list[str], cwd: Path, env: Type6, role_name: str) Type43
        -_read_pty_master(master: int, stdout_fd: int) bool
        -_read_pty_stdin(stdin_fd: int, pending_to_master: bytearray, osc_target: Type3) bool
        -_write_pty_master(master: int, pending_to_master: bytearray) None
        -_maybe_fire_pty_ready(Signature46)
        -_should_stop_pty(Signature47)
        -_pump_agy_pty_step(Signature48)
        -_pump_agy_pty(Signature49)
        -_run_agy_pty(Signature50)
        -_extract_hc_parent_id(current_hc_snapshot: Type5) Type3
        -_enforce_pi_consent(resolved_ws: Path, role: RoleDefinition, effective_env: Type6) None
        -_resolve_current_depth(Signature51)
        -_resolve_delegation_depth(Signature52)
        -_is_live_matching_terminal(prev_snap: dict, saved_session: dict) bool
        -_check_previous_terminal_liveness(Signature53)
        -_validate_resumed_session(Signature54)
        -_resolve_launch_cwd(Signature55)
        -_attach_hc_metadata(record: Type46, current_tid: str, current_hc_snapshot: Type5) None
        -_write_initial_session_record(Signature56)
        -_build_post_spawn_ready_callback(Signature57)
        -_execute_role_command(Signature58)
        -_resolve_root_context(resolved_ws: Path, environment: Type34, root: bool) Type48
        -_prepare_locked_session(Signature59)
        +launch_role(Signature60)
        -_handle_claude_notification(payload: dict, osc_target: Type3) None
        -_handle_claude_hook(Signature61)
        -_handle_codex_hook(Signature62)
        -_extract_agy_tool_name(payload: dict) Type3
        -_read_agy_full_line(transcript: Path, index: int, fallback: dict) dict
        -_inspect_agy_entry(path: Path, index: int, raw: str) Type50
        -_agy_reply_from_transcript(transcript_path: object) Type3
        -_handle_antigravity_hook(Signature63)
        -_parse_hook_payload(raw: str) Type5
        -_run_internal_hook(harness: str, extra: list[str]) None
        -_print_role_list(roles: list[dict], as_json: bool) None
        +main(argv: Type51) int
    }
    class c0027["src/forgetful_factory/agents/adapters/herdr/model_catalog.py"] {
        <<module>>
        -_terminate_group(process: subprocess.Popen, term_grace: float) None
        -_run_discovery(Signature64)
        -_parse_pi(stdout: str, stderr: str, returncode: int) list[str]
        -_extract_claude_model_values(models: object) list[str]
        -_extract_claude_models(event: object) Type51
        -_parse_claude_code(stdout: str, _stderr: str, returncode: int) list[str]
        -_parse_codex(stdout: str, _stderr: str, returncode: int) list[str]
        -_parse_opencode(stdout: str, _stderr: str, returncode: int) list[str]
        -_split_agy_effort(slug: str) str
        -_parse_antigravity(stdout: str, _stderr: str, returncode: int) list[str]
        +list_native_models(Signature65)
        +main(argv: Type51) int
    }
    class c0028["HerdrForemanOwner"] {
        <<class>>
        -__init__(Signature66)
        +workspace: unknown
        +python: unknown
        +deadlines: unknown
        +host: unknown
        +saved() Type5
        +status() dict
        +start(environment: Type6, launch: dict) dict
        +report() Type5
    }
    class c0029["HerdrOwnerDaemon"] {
        <<class>>
        -__init__(workspace: Path, python: str, directory: Path) None
        +workspace: unknown
        +python: unknown
        +directory: unknown
        +state: dict
        +deadlines: unknown
        +ready: unknown
        +stopped: unknown
        +watcher: unknown
        +watcher_done: unknown
        +watcher_ready: unknown
        +channel: unknown
        +delivery: unknown
        +delivery_error: Type3
        +spawned: unknown
        -_sending: unknown
        +client: Type53
        +send_client: Type53
        +target: Type54
        -_pending_session_name: Type3
        +pidfd: Type1
        +startup_warning: Type3
        +events_dir: Type31
        +events_path: Type31
        -_tailer: Type55
        +adopted: unknown
        -_finalizing: unknown
        -_terminal_confirmed_stopped: unknown
        -_terminal_uncertain: unknown
        -_finished_confirmed: unknown
        -_supervision_tasks: list[asyncio.Task[None]]
        +save() None
        -_check_confirmed_finished(target: HerdrTarget) bool
        -_confirm_foreman_stopped() None
        +state#91;#39;foreman#39;#93;: unknown
        -_latch_unknown(message: str) None
        +state#91;#39;warning#39;#93;: unknown
        -_recheck_after_stream_drop(target: HerdrTarget, error: Type56) bool
        -_consume_subscribe_stream(target: HerdrTarget) bool
        -_subscribe_loop(target: HerdrTarget) None
        -_await_exit_confirmation(target: HerdrTarget, deadline: float) bool
        -_watch_pidfd(target: HerdrTarget, descriptor: int) None
        -_handle_verify_failure(target: HerdrTarget, error: HerdrError) None
        -_verify_loop(target: HerdrTarget) None
        -_start_supervision(target: HerdrTarget) None
        -_relay_request(value: dict) None
        +state#91;#39;watcher#39;#93;: unknown
        +relay(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) None
        +reap_watcher(child: unknown, relay: asyncio.Task[None]) None
        +start_watcher(value: dict) None
        +stop_watcher() None
        +control(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) None
        -_prepare_launch_resources(launch: dict) Type57
        +events_dir#44; self.events_path#44; self._tailer: unknown
        -_spawn_foreman_target(Signature67)
        +state#91;#39;target#39;#93;: unknown
        -_poll_owner_ready_event() bool
        -_wait_for_owner_ready(disconnected: asyncio.Task[bytes]) None
        -_launch_foreman(launch: dict, disconnected: asyncio.Task[bytes]) None
        +pidfd#44; self.startup_warning: unknown
        -_complete_handover(Signature68)
        -_remove_control_socket(server: unknown, endpoint: Path, socket_identity: unknown) None
        -_terminate_owned_foreman() None
        -_close_clients() None
        -_cleanup(Signature69)
        +run(handover: socket.socket, endpoint: Path) None
    }
    class c0030["src/forgetful_factory/agents/adapters/herdr/owner.py"] {
        <<module>>
        +start_herdr_owner(Signature70)
        +subprocess_popen_owner(Signature71)
        -_reap_unadopted(process: unknown, timeout: float) None
        +main(Signature72)
        -_report_startup_error(handover: socket.socket, error: BaseException) None
        +entrypoint() None
    }
    class c0031["EventLogTailer"] {
        <<class>>
        -__init__(verified_fd: int) None
        -_fd: Type1
        -_buffer: unknown
        +poll() list[dict]
        +is_drained() bool
        +truncate() None
        +reset() None
        +close() None
    }
    class c0032["src/forgetful_factory/agents/adapters/herdr/supervision.py"] {
        <<module>>
        +send_rpc_timeout(controller_send: float) float
        +open_pidfd(pid: int) int
        +pidfd_exited(pidfd: Type1) bool
        +close_pidfd(pidfd: Type1) None
        +pin_herdr_pidfd(client: HerdrClient, target: HerdrTarget) Type59
        +create_events_log(workspace: Path, prefix: str) Type60
        +drain_and_truncate_log(tailer: Type55) None
        +remove_events_dir(events_dir: Type31, tailer: Type55) None
        +foreman_role_arg(workspace: Path, environment: Type15) str
        +foreman_argv(Signature73)
        -_verify_owned_info(info: dict, target: HerdrTarget) None
        -_kill_and_remove_terminal(client: HerdrClient, terminal_id: str, kill_first: bool) None
        +cleanup_owned_target(client: HerdrClient, target: HerdrTarget, budget: float) None
        +cleanup_terminal(client: HerdrClient, terminal_id: str, budget: float) None
    }
    class c0033["HerdrForemanTerminal"] {
        <<class>>
        -__init__(Signature74)
        +workspace: unknown
        +python: unknown
        +environment: unknown
        +prompt: unknown
        +cwd: unknown
        +deadlines: unknown
        +host: unknown
        +channel: unknown
        +replies: unknown
        +output: unknown
        +session_name: unknown
        +target: Type54
        +pidfd: Type1
        +events_dir: Type31
        +events_path: Type31
        -_tailer: Type55
        -_received: list[ForemanReply]
        -_startup_cleanup_error: Type61
        -_identity_uncertain: unknown
        +startup_hint() str
        -_client(request_timeout: float) HerdrClient
        -_warn(message: str) None
        -_consume_event(record: dict) None
        -_poll_until_ready() bool
        -_poll_replies() None
        -_cleanup_after_failed_start() Type3
        -_sleep_or_watch_pidfd(duration: float) bool
        -_launch_terminal(events_path: Path, labels: Type6) None
        +target#44; self.pidfd#44; warning: unknown
        -_raise_startup_exited() NoReturn
        -_raise_startup_timeout() NoReturn
        -_maybe_verify_startup(last_verify: float) float
        -_await_startup_ready() None
        +start() None
        +send(message: str) None
        -_maybe_verify_during_wait(last_verify: float) float
        +wait(interval: float) list[ForemanReply]
        -_verify_target_or_raise() None
        -_is_confirmed_own_exit(client: HerdrClient, target: HerdrTarget) bool
        +close() None
    }
    class c0034["src/forgetful_factory/agents/adapters/pi/agent_definitions.py"] {
        <<module>>
        +relative_path(directory: Path, value: str) Path
        -_local_selection(value: object, field: str, message: str) str
        -_validate_agent(value: object) dict
        -_validate_roster(path: Path, value: object, agent_type: str) None
        -_validate_resources(value: object) None
        +read_definition(path: Path) dict
        -_read_foreman_agent(path: Path, runtime_kind: str) dict
        -_resolve_resource_path(base_dir: Path, key: str, value: str) str
        -_resolve_foreman_resources(base_dir: Path, raw_resources: dict) dict
        +foreman_launch(path: Path, runtime_kind: str) dict
        -_agent_file_harness(path: Path) Type3
        -_configured_foreman_ref(factory_dir: Path) Type31
        -_dedupe_harnesses(candidates: list[Path]) Type32
        +configured_workspace_harnesses(workspace: Path, foreman_agent_file: Type3) Type32
    }
    class c0035["PiAgentTeam"] {
        <<class>>
        -__init__(Signature75)
        +workspace: unknown
        +term_grace: unknown
        +role_environment: unknown
        +missing_tools: unknown
        +runtime_kind: unknown
        +directory: unknown
        +foreman_skill: unknown
        +bundle_directory: unknown
        -_pi_choice: Type5
        -_model_catalogs: Type64
        -_managed_memory_selected: Type65
        +prepare_setup_guidance() None
        +validate_setup(Signature76)
        +validate_bundled_resources(include_memory_extension: bool) None
        -_install_resources() None
        -_protect_runtime() None
        +prepare() None
        +save_profile_choice() None
        -_selected_role_harnesses(choices: InitialAgentChoices, execution_enabled: bool) Type66
        -_ensure_herdr_clis(choices: InitialAgentChoices, execution_enabled: bool) None
        -_validate_role_catalog(Signature77)
        -_validate_herdr_role_catalogs(Signature78)
        +prepare_roles(Signature79)
        +validate_worker_models(Signature80)
        +choose_shared_profile(requested: Type3, confirm: unknown) str
        +require_pi_home(directory: str) None
        +shared_profile() str
        +uses_pi_profile(extra_harnesses: Type67, foreman_agent_file: Type3) bool
        +uses_shared_profile(harnesses: Type67) bool
        +optional_shared_profile(foreman_agent_file: Type3) Type3
        -_existing_pi_home() Type3
        +list_models(connection: ForgetfulConnection, harness: str, cwd: Type31) list[str]
        -_model_catalogs#91;key#93;: unknown
        -_resolve_required_foreman_skills(skills: Sequence[Path]) Type68
        -_validate_claude_foreman_md() None
        -_validate_claude_foreman_plugin(launch: dict, required: Type68) None
        -_validate_herdr_foreman_files(launch: dict, required: Type68) None
        +selected_launch(agent_file: str, connection: ForgetfulConnection) dict
        +managed_memory_notice() Type3
        +record_completion(agent_file: str, connection: ForgetfulConnection) bool
        +begin_setup() None
        +validate_completion() None
        -_read_guidance(path: Path) str
        +validate_guidance(include_home_system_prompt: bool) None
    }
    class c0036["CoordinatorProfiles"] {
        <<class>>
        -__init__(workspace: Path, runtime_kind: str) unknown
        +workers: unknown
        +directory: unknown
        +runtime_kind: unknown
        +validate_depth(pi_home: Type3) None
        -_write_role_templates(grill_me_skill: Type3) None
        -_write_herdr_skills() None
        -_resolve_owner_and_research_choices(Signature81)
        +prepare(execution_enabled: bool, choices: unknown) None
        -_prepare_foreman_resources(foreman_harness: str, owner_extensions: list[str]) dict
        -_write_foreman_memory(choices: unknown) None
        -_write_agent(Signature82)
        +validate_guidance(execution_enabled: bool) None
    }
    class c0037["src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py"] {
        <<module>>
        +selected_resources(skills: list[str], extensions: list[str]) dict
        +role_resources(harness: str, skills: list[str], extensions: list[str]) dict
        -_inherited_effort(Signature83)
    }
    class c0038["src/forgetful_factory/agents/adapters/pi/native_home.py"] {
        <<module>>
        +saved_pi_home(workspace: Path) str
    }
    class c0039["ResourceUpdate"] {
        <<class>>
        +directory: Path
        +files: Type70
        +add: Type32
        +replace: Type32
        +edited: Type32
    }
    class c0040["src/forgetful_factory/agents/adapters/pi/role_resources.py"] {
        <<module>>
        -_digest(data: bytes) str
        +bundled_files(include_agentshell: bool, include_pi_forgetful: bool) Type70
        +plan_update(Signature84)
        -_back_up(update: ResourceUpdate, backups: Path) Path
        +apply_update(update: ResourceUpdate, backups: Path) Type31
    }
    class c0041["PiInstall"] {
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
    class c0042["src/forgetful_factory/agents/adapters/pi/selected_skills.py"] {
        <<module>>
        -_add_skill_file(path: Path, files: Type71) None
        -_walk_skill_directory(directory: Path, ancestors: Type72, files: Type71) None
        +selected_skill_files(values: list[str]) list[Path]
    }
    class c0043["WorkerProfiles"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +directory: unknown
        +prepare(choices: InitialAgentChoices, runtime_kind: str) None
    }
    class c0044["AgentShellLifecycleDeadlines"] {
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
    class c0045["ForemanReply"] {
        <<class>>
        +text: str
        +error: Type3
    }
    class c0046["InitialAgentChoices"] {
        <<class>>
        +foreman_agent_model: str
        +foreman_agent_effort: Type3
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
        +implementation_skills: Type32
        +review_skills: Type32
        +research_agent_model: Type3
        +research_agent_harness: Type3
        +research_agent_effort: Type3
        +foreman_agent_harness: str
        +execution_enabled: bool
    }
    class c0047["src/forgetful_factory/agents/model.py"] {
        <<module>>
        +validate_role_app(harness: str, role: str) None
        -_validate_native_selector(value: str, label: str) str
        -_validate_role_effort(harness: str, effort: Type3, role: str) None
        -_validate_single_worker(Signature85)
        +validate_workers(configuration: InitialAgentChoices, allow_effortless: bool) None
        +skill_paths(data: dict, field: str) Type32
        -_validate_foreman_memory(configuration: InitialAgentChoices) None
        -_validate_non_pi_research(Signature86)
        -_validate_non_pi_owners(configuration: InitialAgentChoices) None
        +validate_initial_agents(Signature87)
        +unknown_status(source: str, observation: str) dict
    }
    class c0048["AgentTeam"] {
        <<class>>
        +prepare() None
        +prepare_setup_guidance() None
        +choose_shared_profile(requested: Type3, confirm: Type73) str
        +save_profile_choice() None
        +shared_profile() str
        +uses_shared_profile(harnesses: Type67) bool
        +list_models(connection: ForgetfulConnection, harness: str, cwd: Type31) list[str]
        +prepare_roles(Signature79)
        +selected_launch(agent_file: str, connection: ForgetfulConnection) dict
        +managed_memory_notice() Type3
        +begin_setup() None
        +record_completion(agent_file: str, connection: ForgetfulConnection) bool
        +validate_completion() None
        +validate_bundled_resources(include_memory_extension: bool) None
    }
    class c0049["ForemanTerminal"] {
        <<class>>
        +startup_hint() str
        +start() None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0050["PersistentForeman"] {
        <<class>>
        +saved() Type5
        +status() dict
        +report() Type5
        +start(environment: Type6, launch: dict) dict
    }
    class c0051["DiscordLink"] {
        <<class>>
        +name: unknown
        -__init__(Signature88)
        +settings: unknown
        +env_file: unknown
        +explicit_env_file: unknown
        +warn: unknown
        +command: unknown
        +environment: unknown
        +close_wait: unknown
        +process: Type11
        +connection: Type76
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
    class c0052["Relay"] {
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
    class c0053["src/forgetful_factory/channels/adapters/discord/relay.py"] {
        <<module>>
        +split_reply(text: str) list[str]
        +intents(discord: unknown) unknown
        +client_type(discord: unknown) unknown
        +serve(connection: socket.socket) int
        +main(argv: list[str]) int
    }
    class c0054["TerminalChannel"] {
        <<class>>
        -__init__(host: SessionHost) unknown
        +host: unknown
        +how_to_reach(session_name: str) str
        +open(target: dict) None
    }
    class c0055["ChatMessage"] {
        <<class>>
        +id: str
        +author: str
        +text: str
    }
    class c0056["Delivery"] {
        <<class>>
        +SENT: unknown
        +UNCERTAIN: unknown
        +NOT_READY: unknown
    }
    class c0057["DiscordSettings"] {
        <<class>>
        +channel_id: str
        +allowed_users: Type32
        +token_variable: str
    }
    class c0058["src/forgetful_factory/channels/model.py"] {
        <<module>>
        +discord_from_mapping(data: object) DiscordSettings
        +secret_names(settings: Type77) Type32
    }
    class c0059["Channel"] {
        <<class>>
        +how_to_reach(session_name: str) str
        +open(target: dict) None
    }
    class c0060["ChatChannel"] {
        <<class>>
        +name: str
        +start() None
        +online() None
        +post(text: str) None
        +receive() list[ChatMessage]
        +mark(message_id: str, delivery: Delivery) None
        +close(reason: str) None
    }
    class c0061["src/forgetful_factory/cli/bootstrap.py"] {
        <<module>>
        +select_runtime(runtime: Type78) unknown
        +loaded_runtime(workspace: Path) Type78
        +build_host(runtime: Type78) SessionHost
        +build_channel(runtime: Type78) TerminalChannel
        +build_owner(Signature89)
        +build_tools(Signature90)
        +build_team(Signature91)
        +build_initialiser(Signature92)
        +select_ticketing(config: FactoryConfiguration, command_timeout: float) Ticketing
        -_warn(message: str) None
        +build_chat(config: FactoryConfiguration, warn: Type74) Type82
        +build_watcher(Signature93)
        +prepare_foreman_launch(Signature94)
        +build_watch_status(Signature95)
        +build_start_foreman(Signature96)
    }
    class c0062["DeadlinePolicy"] {
        <<class>>
        +external_command: float
        +owned_process_term_grace: float
        +agentshell: AgentShellLifecycleDeadlines
        -__post_init__() None
    }
    class c0063["src/forgetful_factory/cli/herdr_mod.py"] {
        <<module>>
        -_read_bundled_mod_files() Type70
        -_ensure_safe_target_dir(target_dir: Path) None
        -_read_existing_file(path: Path) Type83
        -_write_atomic(directory_fd: int, filename: str, payload: bytes) None
        +export_herdr_mod(destination: Path, force: bool) Path
        +run_herdr_mod_command(export_dir: Path, force: bool) int
        -_build_parser() argparse.ArgumentParser
        +main(argv: Type51) int
    }
    class c0064["_InitialSetupState"] {
        <<class>>
        +connection: ForgetfulConnection
        +config: FactoryConfiguration
        +prepared: bool
    }
    class c0065["_PiSetupTracker"] {
        <<class>>
        -__init__(Signature97)
        +application: unknown
        +args: unknown
        +is_herdr: unknown
        +active: unknown
        +home: Type3
        +pi_checked: unknown
        +record(harnesses: Type84) None
        +ensure_pi_profile() str
        +ensure_pi_prepared(state: _InitialSetupState) None
        +ensure_harness(harness: str, state: _InitialSetupState) None
    }
    class c0066["src/forgetful_factory/cli/main.py"] {
        <<module>>
        +select_repositories(application: InitialiseFactory, workspace: Path) list[Path]
        -_parse_arguments() argparse.Namespace
        -_selected_runtime(args: argparse.Namespace) Type78
        -_foreman_model_cwd(workspace: Path, is_herdr: bool, harness: str) Type31
        -_confirm_discovered_repositories(Signature98)
        -_select_role_effort(label: str, harness: str, requested: Type3) Type3
        -_select_foreman_effort(args: argparse.Namespace, foreman_harness: str) Type3
        -_configure_new_factory(Signature99)
        -_check_existing_connection(Signature100)
        -_connection(Signature101)
        -_prepare_foreman(Signature102)
        -_print_models(models: list[str]) None
        -_select_numbered(label: str, choices: Type88, show_choices: bool, prompt: Type3) str
        -_select_model(Signature103)
        -_confirm_pi_home(home: str, args: argparse.Namespace) bool
        -_install_missing(commands: list[str]) None
        -_choose_existing(args: argparse.Namespace) bool
        -_change_managed_watch(args: argparse.Namespace, workspace: Path) int
        -_watch_status(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_watch(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_foreman(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_watch_locked(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_listed_project_id(answer: str, projects: list[dict]) int
        -_select_project(Signature104)
        -_owner_choices(Signature105)
        -_worker_arguments(args: argparse.Namespace) dict
        -_research_choices(Signature106)
        -_prompt_worker(role: str, discover_models: unknown, is_herdr: bool) dict
        -_prompt_workers(discover_models: unknown, is_herdr: bool) dict
        -_select_setup_route(args: argparse.Namespace) bool
        -_prompt_herdr_owner(Signature107)
        -_prompt_herdr_research(Signature108)
        -_prompt_herdr_coordinators(Signature109)
        -_prompt_coordinator_choices(Signature110)
        -_validate_server_memory_target(connection: ForgetfulConnection) None
        -_prompt_foreman_memory_enabled(args: argparse.Namespace) bool
        -_foreman_memory_choices(Signature111)
        -_managed_rest_mapping_available(connection: ForgetfulConnection) bool
        -_worker_choices(Signature112)
        -_complete_setup(Signature113)
        -_initialise(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_offer_factory_launch(args: argparse.Namespace, workspace: Path) int
        -_validate_setup_owner(args: argparse.Namespace, workspace: Path, state: Type5) None
        -_finish_existing_setup(Signature114)
        -_discover_worker_models(Signature115)
        -_validate_initial_model(Signature116)
        -_validate_runtime_harness_flags(args: argparse.Namespace, is_herdr: bool) None
        -_choices_harnesses(choices: InitialAgentChoices) list[str]
        -_choose_initial_foreman_harness(args: argparse.Namespace, is_herdr: bool) str
        -_finalize_initial_setup(Signature117)
        -_start_initial_setup(Signature118)
        -_initialise_locked(Signature119)
        -_launch_setup_foreman(Signature120)
        +main(deadlines: DeadlinePolicy) int
    }
    class c0067["src/forgetful_factory/cli/numbered_selection.py"] {
        <<module>>
        +parse_numbered_selection(label: str, answer: str, choice_count: int) int
    }
    class c0068["src/forgetful_factory/cli/resource_update.py"] {
        <<module>>
        -_report(update: unknown, force: bool) None
        -_refresh_role_runtime(Signature121)
        +update_resources(Signature122)
    }
    class c0069["WatchOutput"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +log: Type92
        +say(message: str) None
        +warn(message: str) None
        +complain(message: str, error: Type93) None
        +pi(line: str) None
        +stopped(error: BaseException) None
        +close() None
        -_log(write: Type94) None
    }
    class c0070["src/forgetful_factory/configuration.py"] {
        <<module>>
        +load_configuration(workspace: Type24) FactoryConfiguration
    }
    class c0071["FileCleanupReceipts"] {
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
    class c0072["src/forgetful_factory/factory/adapters/cleanup_receipts.py"] {
        <<module>>
        -_unique_object(pairs: unknown) unknown
        -_identity(value: object, kind: type, paths: Type32) unknown
        -_rows(value: dict, key: str, kind: type, paths: Type32, workspace: str) list
        -_sorted(rows: unknown) list[dict]
    }
    class c0073["MarkdownAgreement"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +path: unknown
        +location: str
        +found() bool
        +write(text: str) None
        +read() str
    }
    class c0074["TomlConfigurationStore"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +path: unknown
        +load() Type95
        +save(configuration: FactoryConfiguration) None
    }
    class c0075["src/forgetful_factory/factory/adapters/toml_configuration.py"] {
        <<module>>
        +quote(value: str) str
        -_append_runtime_section(lines: list[str], runtime: unknown) None
        -_append_optional_sections(lines: list[str], configuration: FactoryConfiguration) None
        -_render_toml_lines(configuration: FactoryConfiguration, config_dir: Path) list[str]
    }
    class c0076["WorkspaceWatchLease"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +workspace: unknown
        +directory: unknown
        +hold() Iterator[None]
        -_hold_directory(directory: Path) Iterator[None]
    }
    class c0077["WatchLog"] {
        <<class>>
        -__init__(workspace: Path) unknown
        -_handler: unknown
        +info(text: str) None
        +warning(text: str) None
        +error(text: str, error: Type93) None
        +close() None
        -_write(level: int, text: str, error: Type93) None
    }
    class c0078["_Handler"] {
        <<class>>
        +handleError(record: logging.LogRecord) None
    }
    class c0079["_PrintableFormatter"] {
        <<class>>
        +format(record: logging.LogRecord) str
    }
    class c0080["ObservedTerminal"] {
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
    class c0081["PlainWatchObservation"] {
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
    class c0082["src/forgetful_factory/factory/adapters/watch_status.py"] {
        <<module>>
        -_observation_json(data: bytes) object
        -_discovery_path(workspace: Path) Path
        +private_watch_directory(workspace: Path) Path
        -_endpoint(run_id: str) str
        -_frame(connection: socket.socket) dict
        -_peer(connection: socket.socket) Type96
        -_read_discovery(workspace: Path) dict
        +plain_watch_status(workspace: Path) Type5
        +observe_plain_watch(workspace: Path, report_unavailable: Type74) Type97
    }
    class c0083["FactoryConfiguration"] {
        <<class>>
        +watcher_label: Type32
        +foreman_agent_file: str
        +repository: Type98
        +forgetful: Type87
        +execution_enabled: bool
        +env_file: Type3
        +discord: Type77
        +alert_after_failed_polls: int
        +runtime: Type78
    }
    class c0084["src/forgetful_factory/factory/model/configuration.py"] {
        <<module>>
        +validate(configuration: FactoryConfiguration) None
        +from_mapping(data: dict) FactoryConfiguration
        +unique_labels(labels: list[str]) Type32
    }
    class c0085["RepositoryReference"] {
        <<class>>
        +local_dir: str
        +remote: str
        +work_source: TicketSource
    }
    class c0086["IntakeProblem"] {
        <<class>>
    }
    class c0087["RepositoryProblem"] {
        <<class>>
    }
    class c0088["ScaffoldProblem"] {
        <<class>>
        -__init__(Signature123)
        +code: unknown
        +plan_id: unknown
        +plan_ids: unknown
        +task_ids: unknown
        +candidate_task_ids: unknown
        +paths: unknown
        +cause: unknown
    }
    class c0089["ScaffoldReadProblem"] {
        <<class>>
    }
    class c0090["UncertainScaffold"] {
        <<class>>
    }
    class c0091["WatcherAlerts"] {
        <<class>>
        -__init__(terminal: unknown, report_error: unknown) unknown
        +terminal: unknown
        +report_error: unknown
        +sent: Type6
        +last_diagnostic: Type6
        +clear(subject: str) None
        +note(subject: str, error: FactoryError) None
        +last_diagnostic#91;subject#93;: unknown
        +send(Signature124)
        +sent#91;subject#93;: unknown
    }
    class c0092["src/forgetful_factory/factory/model/watcher_problems.py"] {
        <<module>>
        -_source_recovery(cause: Type3) str
        -_cleanup_recovery(code: str) str
    }
    class c0093["AgreementStore"] {
        <<class>>
        +location: str
        +found() bool
        +write(text: str) None
        +read() str
    }
    class c0094["CleanupPlan"] {
        <<class>>
        +workspace: str
        +backend: str
        +plan_id: int
        +external_ref: str
    }
    class c0095["CleanupReceipts"] {
        <<class>>
        +load() FinishedCleanup
        +confirm(resource: CleanupSet) None
        +confirm_plans(plans: Collection[CleanupPlan]) None
    }
    class c0096["CleanupSet"] {
        <<class>>
        +workspace: str
        +backend: str
        +plan_id: int
        +external_ref: str
        +repository: str
        +local_dir: str
        +branch: str
        +path: str
        +overlaps(other: Type100) bool
    }
    class c0097["ConfigurationStore"] {
        <<class>>
        +load() Type95
        +save(configuration: FactoryConfiguration) None
    }
    class c0098["FinishedCleanup"] {
        <<class>>
        +sets: frozenset[CleanupSet]
        +plans: frozenset[CleanupPlan]
    }
    class c0099["ToolInstaller"] {
        <<class>>
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0100["WatchLease"] {
        <<class>>
        +hold() AbstractContextManager[None]
    }
    class c0101["ChatRelay"] {
        <<class>>
        -__init__(terminal: ForemanTerminal, chat: Type101, interval: float) unknown
        +terminal: unknown
        +chat: unknown
        +interval: unknown
        +lock: unknown
        +turn: unknown
        +foreman: unknown
        +thread: Type10
        +stopping: unknown
        +failed: unknown
        +failure: Type93
        +start() None
        +online() None
        +wait(interval: float) None
        +check() None
        +halt() None
        +stop(error: Type93) None
        +use_terminal(action: unknown, arguments: unknown) unknown
        -_fail(error: BaseException) None
        -_run() None
        -_exchange() None
        -_post(reply: ForemanReply) None
        -_deliver(message: ChatMessage) None
    }
    class c0102["_SharedTerminal"] {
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
    class c0103["src/forgetful_factory/factory/services/chat_relay.py"] {
        <<module>>
        +stop_reason(error: Type93) str
    }
    class c0104["CleanupCompleted"] {
        <<class>>
        -__init__(Signature125)
        +records: unknown
        +ticketing: unknown
        +worktrees: unknown
        +owners: Type102
        +receipts: unknown
        +confirmed: set[CleanupSet]
        +finished_plans: frozenset[CleanupPlan]
        +cursor: Type103
        +poll(alerts: WatcherAlerts, report: unknown) None
        -_check_summaries(inventory: list[dict]) None
        -_references(inventory: list[dict], plans: list[dict]) Type104
        -_open(plan: dict) bool
        -_plan_identity(plan_id: int, reference: str) CleanupPlan
        -_finish_plans(Signature126)
        -_claim_indexes(Signature127)
        -_read_plans(inventory: list[dict], alerts: WatcherAlerts) Type107
        -_candidates(plans: list[dict], tasks: Type106, alerts: WatcherAlerts) Type108
        -_candidate(plan: dict, tasks: list[dict]) CompletedWork
        -_read_problem(plan_id: int, error: FactoryError, alerts: WatcherAlerts) None
        -_in_scope(plan: dict) bool
        -_repository_identities(alerts: WatcherAlerts) Type8
        -_keys(mapping: dict, identities: Type6) set[tuple]
        -_claims(tasks: list[dict], plan_id: int, claims: dict, identities: Type6) None
        -_task_mappings(task: dict) list[dict]
        -_validate_claim_mapping(mapping: object) None
        -_overlaps(mapping: dict, claims: dict) bool
        -_dispose(Signature128)
        -_order(work: CompletedWork, mapping: dict) tuple
        -_check_namespaces(mappings: list[dict], identities: Type6) None
        -_mapping_identity(Signature129)
        -_is_confirmed(plan_id: int, reference: str, mapping: dict, workspace: Type3) bool
        -_still_completed(work: CompletedWork) bool
    }
    class c0105["CompletedWork"] {
        <<class>>
        +plan_id: int
        +reference: str
        +task_id: int
        +mappings: list[dict]
    }
    class c0106["src/forgetful_factory/factory/services/cleanup_completed.py"] {
        <<module>>
        -_claim_path(value: str) str
    }
    class c0107["CleanupMarkerError"] {
        <<class>>
    }
    class c0108["src/forgetful_factory/factory/services/cleanup_marker.py"] {
        <<module>>
        +validate_cleanup_marker(mapping: dict, forge: Forge, repository: RepositoryRef) Type109
    }
    class c0109["src/forgetful_factory/factory/services/definition_of_done.py"] {
        <<module>>
        +agree_definition_of_done(Signature130)
        -_deployment_agreement(answer: str, ask: Type110, say: Type74) str
    }
    class c0110["FactoryRecords"] {
        <<class>>
        -__init__(Signature131)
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
    class c0111["InitialiseFactory"] {
        <<class>>
        -__init__(Signature132)
        +tracking: unknown
        +storage: unknown
        +repositories: unknown
        +forge: unknown
        +team: unknown
        +planning: unknown
        +tools: unknown
        +prepare_foreman(Signature133)
        +check_foreman(config: FactoryConfiguration, login: bool) str
        +load_existing(paths: Type86, labels: Type51) Type95
        +discover(workspace: Path) list[Path]
        +inspect(paths: list[Path]) Type114
        +configure(paths: list[Path], labels: list[str], agent_file: str) FactoryConfiguration
        -_preflight(config: FactoryConfiguration) Type115
        -_ensure_label(source: TicketSource, name: str, existing: set[str]) str
        +initialise(config: FactoryConfiguration, before_writes: Type116, save: bool) list[str]
    }
    class c0112["src/forgetful_factory/factory/services/initialise_factory.py"] {
        <<module>>
        +missing_tools(tools: Sequence[ToolInstaller]) list[str]
        -_reviewed_install(tools: Sequence[ToolInstaller], name: str) Type117
    }
    class c0113["ScaffoldIssue"] {
        <<class>>
        -__init__(Signature134)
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
        -_setup_ownership(Signature135)
        -_ensure_setup_worktrees(mappings: list[dict], tasks: list[dict]) None
        -_create_ownership(Signature136)
        +lookup(issue: Ticket) Type1
        -_create_plan(issue: Ticket) dict
        +unfinished() list[dict]
        +recover(plan_id: int, external_ref: str, issue: Type120, task_ids: Type99) Type119
        -_recovery_plan(plan_id: int, external_ref: str) dict
        -_validate_recovery_candidates(Signature137)
        -_sole_recovery_owner(owners: list[dict], context: dict) dict
        -_is_unfinished_factory_plan(summary: dict, prefixes: set[str]) bool
        -_ensure_worktrees(mappings: list[dict], recorded: bool) None
        -_ensure_validated_mapping(Signature138)
        -_ensure_mapping(repository: unknown, mapping: dict, recorded: bool) None
    }
    class c0114["src/forgetful_factory/factory/services/scaffold_issue.py"] {
        <<module>>
        +worktree_name(ticket: Ticket) str
    }
    class c0115["StartForeman"] {
        <<class>>
        -__init__(Signature139)
        +lease: unknown
        +owner: unknown
        +channel: unknown
        +prepare: unknown
        +run(attach: bool, notify: Type74) None
    }
    class c0116["BlockedWork"] {
        <<class>>
        +reference: str
        +plan_id: Type1
        +issue: Type120
        +task_ids: Type99
        +recovered: bool
        +setup_paths: Type32
        +setup_cause: Type3
    }
    class c0117["WatchFactory"] {
        <<class>>
        -__init__(Signature140)
        +tracking: unknown
        +relay: unknown
        +terminal: unknown
        +scaffold: unknown
        +cleanup: unknown
        +run(Signature141)
        -_watch(Signature142)
        -_check_pending_repositories(state: _WatchState, alerts: WatcherAlerts) None
        -_check_planning_access(state: _WatchState, alerts: WatcherAlerts, report: Type74) bool
        -_load_inventory(state: _WatchState, alerts: WatcherAlerts) bool
        -_remember_inventory_candidate(Signature143)
        -_recover_blocked(state: _WatchState, alerts: WatcherAlerts, report: Type74) Type125
        -_recover_work(Signature144)
        -_handle_recovery_repository_problem(Signature145)
        -_handle_recovery_read_problem(Signature146)
        -_remember_task_ids(work: BlockedWork, task_ids: Type99) None
        -_complete_recovery(Signature147)
        -_read_sources(Signature148)
        -_process_sources(Signature149)
        -_process_source(Signature150)
        -_baseline_source(Signature151)
        -_repository_for_source(Signature152)
        -_include_pending_lookups(Signature153)
        -_process_issues(Signature154)
        -_skip_issue(issue: Ticket, state: _WatchState, attempted: set[str]) bool
        -_process_issue(Signature155)
        -_handle_intake_repository_problem(Signature156)
        -_handle_intake_read_problem(Signature157)
        -_handle_intake_scaffold_problem(Signature158)
        -_complete_intake(Signature159)
        -_sole_task_id(task_ids: Type99) Type1
        -_alert_plan(alerts: WatcherAlerts, work: BlockedWork, error: ScaffoldProblem) None
        -_submit(Signature160)
        -_read_issues(Signature161)
    }
    class c0118["_WatchState"] {
        <<class>>
        +seen: Type6
        +baseline: Type6
        +baselined: set[TicketSource]
        +blocked: Type132
        +pending_lookup: Type129
        +known: Type132
        +recovered: set[str]
        +pending_repositories: Type114
        +checked: bool
        +inventoried: bool
        +manual_pause: bool
        +source_failures: Type133
    }
    class c0119["_WorkAction"] {
        <<class>>
        +COMPLETE: unknown
        +RETRY: unknown
        +PAUSE_READS: unknown
        +PAUSE_MANUAL: unknown
    }
    class c0120["WatchStatus"] {
        <<class>>
        -__init__(Signature162)
        +plain: unknown
        +owner: unknown
        +storage: unknown
        +team: unknown
        +report() dict
        -_without_live_plain(plain: Type5) dict
        -_setup() str
    }
    class c0121["GitHubForge"] {
        <<class>>
        +repository(remote: str) RepositoryRef
        +is_change_request(repository: RepositoryRef, url: str) bool
    }
    class c0122["RepositoryRef"] {
        <<class>>
        +forge: str
        +reference: str
    }
    class c0123["Forge"] {
        <<class>>
        +repository(remote: str) RepositoryRef
        +is_change_request(repository: RepositoryRef, url: str) bool
    }
    class c0124["src/forgetful_factory/planning/adapters/forgetful/authentication.py"] {
        <<module>>
        +uses_browser_login(connection: ForgetfulConnection) bool
    }
    class c0125["AgentForgetfulConnection"] {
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
    class c0126["src/forgetful_factory/planning/adapters/forgetful/connection.py"] {
        <<module>>
        +role_environment(Signature163)
        -_catalog_tools(catalog: object) dict
    }
    class c0127["ForgetfulInstall"] {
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
    class c0128["ForgetfulPlanStore"] {
        <<class>>
        -__init__(Signature164)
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
    class c0129["src/forgetful_factory/planning/adapters/forgetful/plan_store.py"] {
        <<module>>
        -_positive_id(value: object) bool
    }
    class c0130["ForgetfulSetup"] {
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
    class c0131["ForgetfulConnection"] {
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
    class c0132["src/forgetful_factory/planning/model.py"] {
        <<module>>
        +loopback_host(host: str) bool
        +connection_from_mapping(data: object) Type87
    }
    class c0133["PlanStore"] {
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
    class c0134["PlanningReadError"] {
        <<class>>
    }
    class c0135["PlanningSetup"] {
        <<class>>
        +projects(connection: ForgetfulConnection) list[dict]
        +create_project(connection: ForgetfulConnection, name: str) int
        +prepare(connection: ForgetfulConnection) None
        +uses_browser_login(connection: ForgetfulConnection) bool
        +login(connection: ForgetfulConnection) None
        +check(connection: ForgetfulConnection, execution_enabled: bool) str
    }
    class c0136["ForgetfulFactoryMod"] {
        <<class>>
        init(_props: unknown, cx: unknown) unknown
        activeWorkspace(workspaces: unknown) unknown
        resolveExecutable(workspace: unknown, config: unknown, machine: unknown) unknown
        runForgetful(Signature1)
        fetchWorkspacePlans(active: unknown, config: unknown, exe: unknown) unknown
        loadWorkspaceState(active: unknown, seq: unknown) unknown
        refresh(cx: unknown) unknown
        renderBadge(t: unknown, text: unknown, color: unknown) unknown
        renderTaskRow(t: unknown, planId: unknown, task: unknown) unknown
        renderPlanCard(t: unknown, plan: unknown) unknown
        renderFleetMember(Signature2)
        renderHeader(t: unknown, overlayId: unknown) unknown
        renderWorkspaceTabs(t: unknown, workspaces: unknown, active: unknown) unknown
        renderWorkspaceBody(Signature3)
        render(cx: unknown) unknown
    }
    class c0137["src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js"] {
        <<module>>
        trimTrailingSlashes(path: unknown) unknown
        stepTomlQuote(ch: unknown, state: unknown) unknown
        stripTomlComment(line: unknown) unknown
        parseTomlValue(raw: unknown) unknown
        validateSafeString(Signature4)
        validateForgetfulExecutable(raw: unknown) unknown
        isLoopbackHost(hostname: unknown) unknown
        validateServerUrl(raw: unknown) unknown
        parseTomlHeader(line: unknown) unknown
        extractForgetfulSection(tomlText: unknown) unknown
        buildForgetfulConfig(raw: unknown) unknown
        parseForgetfulToml(tomlText: unknown) unknown
        inferRole(term: unknown, depth: unknown) unknown
        inferMachine(term: unknown, spaceById: unknown) unknown
        readTermStatus(term: unknown) unknown
        readTermReport(term: unknown) unknown
        normalizeTrustedWorkspaces(trustedWorkspaces: unknown) unknown
        resolveWorkspaceForTerm(term: unknown, byAddr: unknown) unknown
        groupTerminalsByWorkspace(Signature5)
        sortWorkspaceTerms(a: unknown, b: unknown) unknown
        appendFleetNode(Signature6)
        buildSortedFleet(group: unknown) unknown
        discoverWorkspaces(Signature7)
        resolveExecutablePath(Signature8)
        buildForgetfulCommand(Signature9)
        tryParseForgetfulObject(text: unknown) unknown
        parseForgetfulJson(stdout: unknown) unknown
        accumulateTask(counts: unknown, task: unknown) unknown
        summarizeTasks(tasks #61; #91;#93;: unknown) unknown
        openTerminal(Signature10)
        statusColor(t: unknown, status: unknown) unknown
        taskRowColor(t: unknown, state: unknown, blocked: unknown) unknown
        planStatusColor(t: unknown, status: unknown) unknown
    }
    class c0138["HerdrHost"] {
        <<class>>
        -__init__(settings: Type78) unknown
        +settings: unknown
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0139["HerdrInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +term_grace: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(_name: str) Type3
        +install(_name: str) None
    }
    class c0140["src/forgetful_factory/runtime/adapters/herdr.py"] {
        <<module>>
        -_attach_command(target_id: str, session: Type3) str
    }
    class c0141["TmuxHost"] {
        <<class>>
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0142["TmuxInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +term_grace: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0143["src/forgetful_factory/runtime/adapters/tmux.py"] {
        <<module>>
        +ubuntu_tmux() bool
    }
    class c0144["RuntimeSettings"] {
        <<class>>
        +kind: str
        +session: Type3
        +space: Type3
        +tab: Type3
        +ui_labels: bool
        +validate() None
    }
    class c0145["src/forgetful_factory/runtime/model.py"] {
        <<module>>
        +runtime_from_mapping(value: object) Type78
    }
    class c0146["SessionHost"] {
        <<class>>
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0147["CommandFailed"] {
        <<class>>
        -__init__(message: str, stderr: str, timed_out: bool) unknown
        +stderr: unknown
        +timed_out: unknown
    }
    class c0148["src/forgetful_factory/shared/command.py"] {
        <<module>>
        +run_command(arguments: list[str], timeout: float, env: Type8, stdin: Type1) str
    }
    class c0149["src/forgetful_factory/shared/env_file.py"] {
        <<module>>
        +read_env_file(path: Path) Type6
        +find_secret(name: str, env_file: Path, explicit: bool, environment: Type34) Type36
    }
    class c0150["FactoryError"] {
        <<class>>
    }
    class c0151["src/forgetful_factory/shared/executables.py"] {
        <<module>>
        +executable_path(workspace: Path) str
    }
    class c0152["src/forgetful_factory/shared/installation.py"] {
        <<module>>
        +sync_fingerprint(inputs: Type33) str
        +runtime_ready(runtime: Path, inputs: Type33, probe: str, term_grace: float) bool
        +install_environment(extra: Type8) Type6
        +run_install(Signature165)
        +check_uv(workspace: Path, term_grace: float) None
        +require_manager(manager: str) None
        +install_locks(directory: Path, names: Type32) str
        +no_installer() FactoryError
    }
    class c0153["src/forgetful_factory/shared/printable.py"] {
        <<module>>
        +printable(text: str) str
    }
    class c0154["src/forgetful_factory/shared/resource_files.py"] {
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
    class c0155["src/forgetful_factory/shared/resources.py"] {
        <<module>>
        +resource_root() Path
    }
    class c0156["src/forgetful_factory/shared/sensitive_command.py"] {
        <<module>>
        -_close_capture_streams(process: subprocess.Popen) None
        -_terminate_owned_process(process: subprocess.Popen, term_grace: float) None
        +run_owned(Signature166)
    }
    class c0157["src/forgetful_factory/shared/validation.py"] {
        <<module>>
        +nonblank(value: object, field: str) str
        +positive_duration(name: str, value: object) None
    }
    class c0158["WatchStop"] {
        <<class>>
        +requested: bool
        +interrupt(_signum: unknown, _frame: unknown) None
    }
    class c0159["src/forgetful_factory/shared/watch_stop.py"] {
        <<module>>
        +watch_stop_scope() unknown
        +check_watch_stop() None
    }
    class c0160["GitHubTicketing"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +check_ready() None
        +validate_source(source: TicketSource) None
        +is_key(text: str) bool
        +could_be_key(text: str) bool
        -_api(source: TicketSource, suffix: str, #42;arguments: str) object
        +check_access(source: TicketSource) None
        +list_labels(source: TicketSource) Type135
        +create_label(source: TicketSource, label: Label) None
        +list_open(source: TicketSource, labels: Type32) Type128
        -_ticket(source: TicketSource, item: dict) Ticket
        -_comments(source: TicketSource, number: int) Type136
        -_milestone(item: object) object
        -_validate_issue(source: TicketSource, item: dict) None
    }
    class c0161["src/forgetful_factory/ticketing/adapters/github.py"] {
        <<module>>
        -_reason(error: Exception) str
        -_malformed(source: TicketSource, what: str) SourceReadError
    }
    class c0162["Label"] {
        <<class>>
        +name: str
    }
    class c0163["SourceReadError"] {
        <<class>>
        -__init__(message: str, reason: str) unknown
        +reason: unknown
    }
    class c0164["Ticket"] {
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
    class c0165["TicketSource"] {
        <<class>>
        +provider: str
        +reference: str
        +id_prefix: str
    }
    class c0166["Ticketing"] {
        <<class>>
        +check_ready() None
        +validate_source(source: TicketSource) None
        +is_key(text: str) bool
        +could_be_key(text: str) bool
        +check_access(source: TicketSource) None
        +list_labels(source: TicketSource) Type135
        +create_label(source: TicketSource, label: Label) None
        +list_open(source: TicketSource, labels: Type32) Type128
    }
    class c0167["GitRepositories"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +origin(path: Path) str
        +discover(workspace: Path) list[Path]
    }
    class c0168["src/forgetful_factory/workspace/adapters/git/repositories.py"] {
        <<module>>
        -_resolve_repository(path: Path) Path
    }
    class c0169["GitWorktrees"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +cleanup_defaults: Type137
        +begin_cleanup_cycle() None
        +repository_identity(repository: str) str
        +target_branch(repository: str) str
        -_read_git(arguments: list[str]) str
        +inspect(repository: str, branch: str, path: str, remote: str) None
        -_repository_entries(repository: str, remote: str) Type138
        +verify_removed(repository: str, branch: str, path: str, remote: str) None
        -_verify_removed(repository: str, branch: str, path: str, remote: str) None
        +ensure(repository: str, branch: str, path: str, recorded: bool, remote: str) None
        -_inspect(repository: str, branch: str, path: str, recorded: bool, remote: str) Type139
        -_validate_registered_worktree(Signature167)
        -_validate_registration(target: Path, branch: str, path: str, match: dict) None
        -_validate_common_directory(root: Path, target: Path, path: str) str
        -_validate_target_identity(target: Path, path: str, match: dict, expected: str) None
        +dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
        -_disposal_state(Signature168)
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
    class c0170["src/forgetful_factory/workspace/adapters/git/worktrees.py"] {
        <<module>>
        -_worktree_entries(output: str) list[dict]
    }
    class c0171["LocalRepositories"] {
        <<class>>
        +origin(path: Path) str
        +discover(workspace: Path) list[Path]
    }
    class c0172["WorktreeProblem"] {
        <<class>>
        -__init__(code: str, diagnostic: str, path: Type3) unknown
        +code: unknown
        +paths: unknown
    }
    class c0173["WorktreeReadError"] {
        <<class>>
    }
    class c0174["Worktrees"] {
        <<class>>
        +begin_cleanup_cycle() None
        +repository_identity(repository: str) str
        +target_branch(repository: str) str
        +inspect(repository: str, branch: str, path: str, remote: str) None
        +ensure(repository: str, branch: str, path: str, recorded: bool, remote: str) None
        +verify_removed(repository: str, branch: str, path: str, remote: str) None
        +dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
    }
    c0000 ..> c0000 : 20 relationships (see list)
    c0000 ..> c0001 : 13 relationships (see list)
    c0001 ..> c0001 : 33 relationships (see list)
    c0001 ..> c0137 : appendFleetNode() calls appendFleetNode()
    c0002 ..> c0002 : 2 relationships (see list)
    c0002 ..> c0014 : close() calls close()
    c0002 ..> c0045 : type in wait
    c0002 ..> c0150 : 2 relationships (see list)
    c0002 ..> c0159 : 2 relationships (see list)
    c0003 ..> c0002 : write() calls close()
    c0003 ..> c0073 : write() calls write()
    c0006 ..> c0002 : 5 relationships (see list)
    c0006 ..> c0004 : serve() constructs SessionState
    c0006 ..> c0005 : load_host() constructs _UncachedLoader
    c0006 ..> c0006 : 20 relationships (see list)
    c0006 ..> c0015 : 2 relationships (see list)
    c0006 ..> c0018 : send_line() calls send_text()
    c0006 ..> c0128 : 5 relationships (see list)
    c0007 ..> c0003 : factory_launcher() calls write()
    c0007 ..> c0007 : factory_launcher() calls runtime_directory()
    c0007 ..> c0075 : factory_launcher() calls quote()
    c0007 ..> c0150 : 2 relationships (see list)
    c0007 ..> c0154 : runtime_directory() calls check_real_path()
    c0008 ..> c0035 : main() calls list_models()
    c0009 ..> c0002 : 11 relationships (see list)
    c0009 ..> c0003 : 6 relationships (see list)
    c0009 ..> c0009 : 27 relationships (see list)
    c0009 ..> c0010 : 2 relationships (see list)
    c0009 ..> c0044 : 2 relationships (see list)
    c0009 ..> c0075 : _apply_controller_problem() calls quote()
    c0009 ..> c0128 : 2 relationships (see list)
    c0009 ..> c0150 : 10 relationships (see list)
    c0009 ..> c0154 : save() calls replace_generated_json()
    c0010 ..> c0002 : 3 relationships (see list)
    c0010 ..> c0007 : _prepare_owner_startup() calls runtime_directory()
    c0010 ..> c0009 : 3 relationships (see list)
    c0010 ..> c0010 : 5 relationships (see list)
    c0010 ..> c0012 : _prepare_owner_startup() calls read_state()
    c0010 ..> c0075 : _acquire_owner_lock() calls quote()
    c0010 ..> c0128 : main() calls create_task()
    c0010 ..> c0150 : 3 relationships (see list)
    c0011 ..> c0012 : 4 relationships (see list)
    c0011 ..> c0044 : 2 relationships (see list)
    c0011 ..> c0146 : type in __init__
    c0012 ..> c0002 : 2 relationships (see list)
    c0012 ..> c0007 : 3 relationships (see list)
    c0012 ..> c0009 : start_owner() calls run()
    c0012 ..> c0012 : 8 relationships (see list)
    c0012 ..> c0044 : 2 relationships (see list)
    c0012 ..> c0047 : report_owner_status() calls unknown_status()
    c0012 ..> c0052 : request() calls connect()
    c0012 ..> c0075 : 2 relationships (see list)
    c0012 ..> c0138 : start_owner() calls spec()
    c0012 ..> c0146 : type in start_owner
    c0012 ..> c0150 : 4 relationships (see list)
    c0012 ..> c0154 : read_state() calls read_generated_json()
    c0013 ..> c0013 : 3 relationships (see list)
    c0013 ..> c0150 : install() constructs FactoryError
    c0013 ..> c0152 : 5 relationships (see list)
    c0014 ..> c0002 : 2 relationships (see list)
    c0014 ..> c0003 : _write() calls write()
    c0014 ..> c0014 : 11 relationships (see list)
    c0014 ..> c0044 : 2 relationships (see list)
    c0014 --> c0045 : field received
    c0014 ..> c0045 : 2 relationships (see list)
    c0014 ..> c0054 : startup_hint() calls how_to_reach()
    c0014 ..> c0059 : type in __init__
    c0014 ..> c0073 : _receive() calls read()
    c0014 ..> c0138 : start() calls spec()
    c0014 ..> c0146 : type in __init__
    c0014 ..> c0150 : 7 relationships (see list)
    c0014 ..> c0159 : 3 relationships (see list)
    c0015 ..> c0002 : pin_worker() calls close()
    c0016 ..> c0017 : __init__() calls required_harness_executables()
    c0016 ..> c0151 : absent() calls executable_path()
    c0016 ..> c0152 : install() calls no_installer()
    c0018 ..> c0002 : _close_connection() calls wait()
    c0018 ..> c0003 : _send_and_await() calls write()
    c0018 ..> c0009 : _run_sync() calls run()
    c0018 ..> c0018 : 79 relationships (see list)
    c0018 ..> c0019 : 18 relationships (see list)
    c0018 ..> c0020 : 13 relationships (see list)
    c0018 --> c0021 : field _conn
    c0018 ..> c0021 : 8 relationships (see list)
    c0018 ..> c0022 : _match_rpc_reply() constructs _RpcReplyError
    c0018 ..> c0023 : _send_and_await() constructs _UnexpectedEof
    c0018 ..> c0024 : 12 relationships (see list)
    c0018 ..> c0128 : _open_connection() calls create_task()
    c0018 ..> c0151 : _resolve_executable() calls executable_path()
    c0019 --|> c0150 : inherits
    c0020 ..> c0024 : 2 relationships (see list)
    c0022 ..> c0002 : __init__() calls __init__()
    c0022 ..> c0019 : type in __init__
    c0022 ..> c0024 : __init__() calls _require_nonempty_str()
    c0023 ..> c0019 : type in __init__
    c0024 ..> c0019 : 7 relationships (see list)
    c0024 ..> c0020 : 2 relationships (see list)
    c0024 ..> c0024 : foreman_labels() calls _sanitize_workspace_name()
    c0026 ..> c0002 : 8 relationships (see list)
    c0026 ..> c0003 : 7 relationships (see list)
    c0026 ..> c0018 : 5 relationships (see list)
    c0026 ..> c0025 : 21 relationships (see list)
    c0026 ..> c0026 : 135 relationships (see list)
    c0026 ..> c0031 : 3 relationships (see list)
    c0026 ..> c0038 : _enforce_pi_consent() calls saved_pi_home()
    c0026 ..> c0042 : _resolve_role_skills() calls selected_skill_files()
    c0026 ..> c0071 : _read_private_json() calls load()
    c0026 ..> c0073 : 3 relationships (see list)
    c0026 ..> c0075 : herdr_role_launcher() calls quote()
    c0026 ..> c0077 : main() calls error()
    c0026 ..> c0081 : 2 relationships (see list)
    c0026 ..> c0091 : _write_pty_master() calls clear()
    c0026 ..> c0150 : 28 relationships (see list)
    c0026 ..> c0154 : 7 relationships (see list)
    c0026 ..> c0157 : 5 relationships (see list)
    c0027 ..> c0002 : 2 relationships (see list)
    c0027 ..> c0027 : 6 relationships (see list)
    c0027 ..> c0150 : 9 relationships (see list)
    c0027 ..> c0159 : _run_discovery() calls check_watch_stop()
    c0028 ..> c0012 : 3 relationships (see list)
    c0028 ..> c0030 : start() calls start_herdr_owner()
    c0028 ..> c0044 : type in __init__
    c0028 ..> c0146 : type in __init__
    c0029 ..> c0002 : 11 relationships (see list)
    c0029 ..> c0003 : 4 relationships (see list)
    c0029 ..> c0010 : relay() calls _watcher_request()
    c0029 --> c0018 : 2 relationships (see list)
    c0029 ..> c0018 : 9 relationships (see list)
    c0029 ..> c0019 : 2 relationships (see list)
    c0029 --> c0020 : field target
    c0029 ..> c0020 : 12 relationships (see list)
    c0029 ..> c0024 : _prepare_launch_resources() calls foreman_labels()
    c0029 ..> c0029 : 48 relationships (see list)
    c0029 --> c0031 : field _tailer
    c0029 ..> c0031 : _poll_owner_ready_event() calls poll()
    c0029 ..> c0032 : 11 relationships (see list)
    c0029 ..> c0044 : 2 relationships (see list)
    c0029 ..> c0075 : _relay_request() calls quote()
    c0029 ..> c0128 : 4 relationships (see list)
    c0029 ..> c0150 : 11 relationships (see list)
    c0029 ..> c0154 : save() calls replace_generated_json()
    c0030 ..> c0002 : 3 relationships (see list)
    c0030 ..> c0007 : start_herdr_owner() calls runtime_directory()
    c0030 ..> c0010 : entrypoint() calls _prepare_owner_startup()
    c0030 ..> c0012 : start_herdr_owner() calls _reply()
    c0030 ..> c0018 : 2 relationships (see list)
    c0030 ..> c0029 : 3 relationships (see list)
    c0030 ..> c0030 : 4 relationships (see list)
    c0030 ..> c0044 : 2 relationships (see list)
    c0030 ..> c0128 : main() calls create_task()
    c0030 ..> c0138 : start_herdr_owner() calls spec()
    c0030 ..> c0146 : type in start_herdr_owner
    c0030 ..> c0150 : 2 relationships (see list)
    c0031 ..> c0002 : close() calls close()
    c0031 ..> c0073 : poll() calls read()
    c0032 ..> c0018 : 9 relationships (see list)
    c0032 ..> c0020 : 3 relationships (see list)
    c0032 ..> c0026 : 2 relationships (see list)
    c0032 ..> c0031 : 9 relationships (see list)
    c0032 ..> c0032 : 7 relationships (see list)
    c0032 ..> c0150 : 5 relationships (see list)
    c0032 ..> c0154 : create_events_log() calls check_real_path()
    c0033 ..> c0009 : 3 relationships (see list)
    c0033 ..> c0018 : 8 relationships (see list)
    c0033 --> c0020 : field target
    c0033 ..> c0020 : type in _is_confirmed_own_exit
    c0033 ..> c0024 : start() calls foreman_labels()
    c0033 --> c0031 : field _tailer
    c0033 ..> c0031 : 4 relationships (see list)
    c0033 ..> c0032 : 11 relationships (see list)
    c0033 ..> c0033 : 21 relationships (see list)
    c0033 ..> c0044 : 2 relationships (see list)
    c0033 --> c0045 : field _received
    c0033 ..> c0045 : 2 relationships (see list)
    c0033 ..> c0054 : 4 relationships (see list)
    c0033 ..> c0059 : type in __init__
    c0033 ..> c0138 : 2 relationships (see list)
    c0033 ..> c0146 : type in __init__
    c0033 --> c0150 : field _startup_cleanup_error
    c0033 ..> c0150 : 7 relationships (see list)
    c0033 ..> c0159 : 4 relationships (see list)
    c0034 ..> c0034 : 17 relationships (see list)
    c0034 ..> c0150 : 5 relationships (see list)
    c0034 ..> c0157 : 4 relationships (see list)
    c0035 ..> c0003 : _protect_runtime() calls write()
    c0035 ..> c0013 : _ensure_herdr_clis() calls absent()
    c0035 ..> c0016 : _ensure_herdr_clis() constructs HarnessCliInstall
    c0035 ..> c0027 : list_models() calls list_native_models()
    c0035 ..> c0034 : 2 relationships (see list)
    c0035 ..> c0035 : 38 relationships (see list)
    c0035 ..> c0036 : 4 relationships (see list)
    c0035 ..> c0038 : shared_profile() calls saved_pi_home()
    c0035 ..> c0040 : _install_resources() calls bundled_files()
    c0035 ..> c0042 : selected_launch() calls selected_skill_files()
    c0035 ..> c0046 : 5 relationships (see list)
    c0035 ..> c0071 : choose_shared_profile() calls confirm()
    c0035 ..> c0075 : require_pi_home() calls quote()
    c0035 ..> c0112 : validate_setup() calls missing_tools()
    c0035 ..> c0126 : list_models() calls role_environment()
    c0035 ..> c0131 : 9 relationships (see list)
    c0035 ..> c0150 : 19 relationships (see list)
    c0035 ..> c0151 : require_pi_home() calls executable_path()
    c0035 ..> c0154 : 13 relationships (see list)
    c0035 ..> c0156 : list_models() calls run_owned()
    c0036 ..> c0035 : prepare() calls prepare()
    c0036 ..> c0036 : 7 relationships (see list)
    c0036 ..> c0037 : 4 relationships (see list)
    c0036 ..> c0043 : __init__() constructs WorkerProfiles
    c0036 ..> c0150 : 4 relationships (see list)
    c0036 ..> c0154 : 10 relationships (see list)
    c0037 ..> c0037 : role_resources() calls selected_resources()
    c0038 ..> c0150 : saved_pi_home() constructs FactoryError
    c0038 ..> c0154 : saved_pi_home() calls read_generated_json()
    c0040 ..> c0003 : apply_update() calls write()
    c0040 ..> c0039 : 4 relationships (see list)
    c0040 ..> c0040 : 4 relationships (see list)
    c0040 ..> c0073 : bundled_files() calls read()
    c0040 ..> c0150 : 2 relationships (see list)
    c0040 ..> c0154 : plan_update() calls check_real_path()
    c0041 ..> c0038 : unready() calls saved_pi_home()
    c0041 ..> c0041 : unready() calls ready()
    c0041 ..> c0151 : 2 relationships (see list)
    c0041 ..> c0152 : 6 relationships (see list)
    c0041 ..> c0156 : ready() calls run_owned()
    c0042 ..> c0002 : _add_skill_file() calls close()
    c0042 ..> c0042 : 3 relationships (see list)
    c0042 ..> c0150 : 3 relationships (see list)
    c0043 ..> c0046 : type in prepare
    c0043 ..> c0081 : prepare() calls update()
    c0043 ..> c0154 : 3 relationships (see list)
    c0044 ..> c0157 : __post_init__() calls positive_duration()
    c0047 ..> c0046 : 6 relationships (see list)
    c0047 ..> c0047 : 15 relationships (see list)
    c0047 ..> c0150 : 10 relationships (see list)
    c0047 ..> c0157 : 8 relationships (see list)
    c0048 ..> c0046 : type in prepare_roles
    c0048 ..> c0131 : 4 relationships (see list)
    c0049 ..> c0045 : type in wait
    c0051 ..> c0002 : 2 relationships (see list)
    c0051 ..> c0051 : 15 relationships (see list)
    c0051 --> c0055 : field inbox
    c0051 ..> c0055 : 2 relationships (see list)
    c0051 ..> c0056 : type in mark
    c0051 ..> c0057 : type in __init__
    c0051 ..> c0069 : 5 relationships (see list)
    c0051 ..> c0149 : start() calls find_secret()
    c0052 ..> c0002 : 7 relationships (see list)
    c0052 ..> c0003 : tell() calls write()
    c0052 ..> c0052 : 16 relationships (see list)
    c0052 ..> c0053 : 3 relationships (see list)
    c0052 ..> c0091 : stop() calls clear()
    c0052 ..> c0128 : run() calls create_task()
    c0053 ..> c0002 : serve() calls close()
    c0053 ..> c0003 : serve() calls write()
    c0053 ..> c0052 : 3 relationships (see list)
    c0053 ..> c0053 : main() calls serve()
    c0054 ..> c0138 : 2 relationships (see list)
    c0054 ..> c0146 : type in __init__
    c0058 ..> c0057 : 3 relationships (see list)
    c0058 ..> c0150 : discord_from_mapping() constructs FactoryError
    c0060 ..> c0055 : type in receive
    c0060 ..> c0056 : type in mark
    c0061 ..> c0007 : prepare_foreman_launch() calls factory_launcher()
    c0061 ..> c0011 : 2 relationships (see list)
    c0061 ..> c0013 : build_tools() constructs AgentShellRuntimeInstall
    c0061 ..> c0014 : build_watcher() constructs AgentShellTerminal
    c0061 ..> c0016 : build_tools() constructs HarnessCliInstall
    c0061 ..> c0017 : build_tools() calls required_harness_executables()
    c0061 ..> c0026 : prepare_foreman_launch() calls herdr_role_launcher()
    c0061 ..> c0028 : 2 relationships (see list)
    c0061 ..> c0033 : build_watcher() constructs HerdrForemanTerminal
    c0061 ..> c0034 : build_tools() calls configured_workspace_harnesses()
    c0061 ..> c0035 : 6 relationships (see list)
    c0061 ..> c0041 : build_tools() constructs PiInstall
    c0061 ..> c0051 : 2 relationships (see list)
    c0061 ..> c0054 : 2 relationships (see list)
    c0061 ..> c0058 : 2 relationships (see list)
    c0061 ..> c0061 : 23 relationships (see list)
    c0061 ..> c0062 : 10 relationships (see list)
    c0061 ..> c0069 : build_watcher() calls warn()
    c0061 ..> c0071 : build_watcher() constructs FileCleanupReceipts
    c0061 ..> c0074 : 2 relationships (see list)
    c0061 ..> c0076 : build_start_foreman() constructs WorkspaceWatchLease
    c0061 ..> c0080 : build_watcher() constructs ObservedTerminal
    c0061 ..> c0083 : 4 relationships (see list)
    c0061 ..> c0104 : build_watcher() constructs CleanupCompleted
    c0061 ..> c0111 : 2 relationships (see list)
    c0061 ..> c0112 : build_team() calls missing_tools()
    c0061 ..> c0113 : build_watcher() constructs ScaffoldIssue
    c0061 ..> c0115 : 2 relationships (see list)
    c0061 ..> c0117 : 2 relationships (see list)
    c0061 ..> c0120 : 2 relationships (see list)
    c0061 ..> c0121 : 2 relationships (see list)
    c0061 ..> c0126 : prepare_foreman_launch() calls role_environment()
    c0061 ..> c0127 : build_tools() constructs ForgetfulInstall
    c0061 ..> c0128 : build_watcher() constructs ForgetfulPlanStore
    c0061 ..> c0130 : build_initialiser() constructs ForgetfulSetup
    c0061 ..> c0131 : type in build_tools
    c0061 ..> c0138 : build_host() constructs HerdrHost
    c0061 ..> c0144 : 10 relationships (see list)
    c0061 ..> c0145 : loaded_runtime() calls runtime_from_mapping()
    c0061 ..> c0146 : type in build_host
    c0061 ..> c0150 : 5 relationships (see list)
    c0061 ..> c0160 : 3 relationships (see list)
    c0061 ..> c0166 : type in select_ticketing
    c0061 ..> c0167 : 2 relationships (see list)
    c0061 ..> c0169 : build_watcher() constructs GitWorktrees
    c0062 --> c0044 : field agentshell
    c0062 ..> c0157 : __post_init__() calls positive_duration()
    c0063 ..> c0002 : export_herdr_mod() calls close()
    c0063 ..> c0003 : 2 relationships (see list)
    c0063 ..> c0063 : 7 relationships (see list)
    c0063 ..> c0073 : _read_existing_file() calls read()
    c0063 ..> c0150 : 4 relationships (see list)
    c0063 ..> c0153 : main() calls printable()
    c0063 ..> c0154 : 2 relationships (see list)
    c0063 ..> c0155 : _read_bundled_mod_files() calls resource_root()
    c0064 --> c0083 : field config
    c0064 --> c0131 : field connection
    c0065 ..> c0035 : ensure_pi_profile() calls choose_shared_profile()
    c0065 ..> c0064 : 2 relationships (see list)
    c0065 ..> c0065 : 3 relationships (see list)
    c0065 ..> c0066 : 2 relationships (see list)
    c0065 ..> c0111 : type in __init__
    c0066 ..> c0002 : 2 relationships (see list)
    c0066 ..> c0009 : 2 relationships (see list)
    c0066 ..> c0011 : _watch_status() calls report()
    c0066 ..> c0012 : 7 relationships (see list)
    c0066 ..> c0013 : _discover_worker_models() calls absent()
    c0066 ..> c0016 : _discover_worker_models() constructs HarnessCliInstall
    c0066 ..> c0030 : _launch_setup_foreman() calls start_herdr_owner()
    c0066 ..> c0035 : 11 relationships (see list)
    c0066 ..> c0046 : 12 relationships (see list)
    c0066 ..> c0047 : _start_initial_setup() calls validate_initial_agents()
    c0066 ..> c0061 : 8 relationships (see list)
    c0066 ..> c0062 : 11 relationships (see list)
    c0066 ..> c0063 : main() calls run_herdr_mod_command()
    c0066 ..> c0064 : 3 relationships (see list)
    c0066 ..> c0065 : 6 relationships (see list)
    c0066 ..> c0066 : 69 relationships (see list)
    c0066 ..> c0067 : _select_numbered() calls parse_numbered_selection()
    c0066 ..> c0068 : main() calls update_resources()
    c0066 ..> c0069 : 3 relationships (see list)
    c0066 ..> c0070 : _watch_locked() calls load_configuration()
    c0066 ..> c0071 : _initialise_locked() calls load()
    c0066 ..> c0073 : 2 relationships (see list)
    c0066 ..> c0074 : _initialise_locked() constructs TomlConfigurationStore
    c0066 ..> c0075 : 5 relationships (see list)
    c0066 ..> c0076 : 4 relationships (see list)
    c0066 ..> c0081 : _prompt_workers() calls update()
    c0066 ..> c0082 : _watch_locked() calls observe_plain_watch()
    c0066 ..> c0083 : 5 relationships (see list)
    c0066 ..> c0084 : _connection() calls validate()
    c0066 ..> c0109 : 2 relationships (see list)
    c0066 ..> c0111 : 19 relationships (see list)
    c0066 ..> c0124 : _complete_setup() calls uses_browser_login()
    c0066 ..> c0125 : 2 relationships (see list)
    c0066 ..> c0131 : 8 relationships (see list)
    c0066 ..> c0138 : _launch_setup_foreman() calls spec()
    c0066 ..> c0144 : 4 relationships (see list)
    c0066 ..> c0150 : 26 relationships (see list)
    c0066 ..> c0153 : 4 relationships (see list)
    c0066 ..> c0154 : 2 relationships (see list)
    c0066 ..> c0159 : _watch_locked() calls watch_stop_scope()
    c0067 ..> c0150 : parse_numbered_selection() constructs FactoryError
    c0068 ..> c0006 : _refresh_role_runtime() calls ready()
    c0068 ..> c0012 : update_resources() calls read_state()
    c0068 ..> c0013 : 2 relationships (see list)
    c0068 ..> c0026 : _refresh_role_runtime() calls herdr_role_launcher()
    c0068 ..> c0035 : update_resources() calls validate_bundled_resources()
    c0068 ..> c0040 : 2 relationships (see list)
    c0068 ..> c0061 : 3 relationships (see list)
    c0068 ..> c0062 : type in update_resources
    c0068 ..> c0068 : 2 relationships (see list)
    c0068 ..> c0076 : 2 relationships (see list)
    c0068 ..> c0150 : 3 relationships (see list)
    c0069 ..> c0002 : close() calls close()
    c0069 ..> c0003 : _log() calls write()
    c0069 ..> c0069 : 9 relationships (see list)
    c0069 --> c0077 : field log
    c0069 ..> c0077 : 8 relationships (see list)
    c0069 ..> c0153 : 2 relationships (see list)
    c0070 ..> c0071 : load_configuration() calls load()
    c0070 ..> c0074 : load_configuration() constructs TomlConfigurationStore
    c0070 ..> c0083 : type in load_configuration
    c0070 ..> c0150 : load_configuration() constructs FactoryError
    c0071 ..> c0002 : _load() calls close()
    c0071 ..> c0071 : 5 relationships (see list)
    c0071 ..> c0072 : 2 relationships (see list)
    c0071 ..> c0073 : _load() calls read()
    c0071 ..> c0094 : type in confirm_plans
    c0071 ..> c0096 : type in confirm
    c0071 ..> c0098 : 3 relationships (see list)
    c0071 ..> c0150 : 2 relationships (see list)
    c0071 ..> c0154 : 2 relationships (see list)
    c0071 ..> c0159 : 3 relationships (see list)
    c0072 ..> c0072 : _rows() calls _identity()
    c0073 ..> c0154 : 2 relationships (see list)
    c0074 ..> c0002 : 2 relationships (see list)
    c0074 ..> c0003 : 2 relationships (see list)
    c0074 ..> c0071 : load() calls load()
    c0074 ..> c0075 : save() calls _render_toml_lines()
    c0074 ..> c0083 : 2 relationships (see list)
    c0074 ..> c0084 : load() calls from_mapping()
    c0074 ..> c0150 : 2 relationships (see list)
    c0075 ..> c0075 : 5 relationships (see list)
    c0075 ..> c0083 : 2 relationships (see list)
    c0076 ..> c0002 : _hold_directory() calls close()
    c0076 ..> c0076 : hold() calls _hold_directory()
    c0076 ..> c0150 : _hold_directory() constructs FactoryError
    c0077 ..> c0002 : close() calls close()
    c0077 ..> c0077 : 3 relationships (see list)
    c0077 ..> c0078 : __init__() constructs _Handler
    c0077 ..> c0079 : __init__() constructs _PrintableFormatter
    c0077 ..> c0082 : __init__() calls private_watch_directory()
    c0079 ..> c0153 : format() calls printable()
    c0080 ..> c0002 : 5 relationships (see list)
    c0080 ..> c0045 : type in wait
    c0080 ..> c0047 : __init__() calls unknown_status()
    c0080 ..> c0049 : type in __init__
    c0080 ..> c0081 : 3 relationships (see list)
    c0081 ..> c0052 : __enter__() calls listen()
    c0081 ..> c0080 : 2 relationships (see list)
    c0081 ..> c0081 : 9 relationships (see list)
    c0081 ..> c0082 : 7 relationships (see list)
    c0081 ..> c0154 : 2 relationships (see list)
    c0082 ..> c0047 : plain_watch_status() calls unknown_status()
    c0082 ..> c0052 : plain_watch_status() calls connect()
    c0082 ..> c0073 : _read_discovery() calls read()
    c0082 ..> c0081 : 4 relationships (see list)
    c0082 ..> c0082 : 8 relationships (see list)
    c0082 ..> c0150 : private_watch_directory() constructs FactoryError
    c0082 ..> c0154 : 2 relationships (see list)
    c0083 --> c0057 : field discord
    c0083 --> c0085 : field repository
    c0083 --> c0131 : field forgetful
    c0083 --> c0144 : field runtime
    c0084 ..> c0058 : from_mapping() calls discord_from_mapping()
    c0084 ..> c0083 : 3 relationships (see list)
    c0084 ..> c0084 : from_mapping() calls validate()
    c0084 ..> c0085 : from_mapping() constructs RepositoryReference
    c0084 ..> c0131 : validate() calls validate()
    c0084 ..> c0132 : from_mapping() calls connection_from_mapping()
    c0084 ..> c0145 : from_mapping() calls runtime_from_mapping()
    c0084 ..> c0150 : 2 relationships (see list)
    c0084 ..> c0157 : 2 relationships (see list)
    c0084 ..> c0165 : from_mapping() constructs TicketSource
    c0085 --> c0165 : field work_source
    c0086 --|> c0088 : inherits
    c0087 --|> c0088 : inherits
    c0088 --|> c0150 : inherits
    c0089 --|> c0088 : inherits
    c0090 --|> c0088 : inherits
    c0091 ..> c0002 : 2 relationships (see list)
    c0091 ..> c0091 : send() calls note()
    c0091 ..> c0092 : 2 relationships (see list)
    c0091 ..> c0150 : 2 relationships (see list)
    c0095 ..> c0094 : type in confirm_plans
    c0095 ..> c0096 : type in confirm
    c0095 ..> c0098 : type in load
    c0097 ..> c0083 : 2 relationships (see list)
    c0098 --> c0094 : field plans
    c0098 --> c0096 : field sets
    c0101 ..> c0045 : type in _post
    c0101 ..> c0049 : type in __init__
    c0101 ..> c0051 : 4 relationships (see list)
    c0101 ..> c0055 : type in _deliver
    c0101 ..> c0060 : type in __init__
    c0101 ..> c0101 : 6 relationships (see list)
    c0101 ..> c0102 : 4 relationships (see list)
    c0101 ..> c0103 : stop() calls stop_reason()
    c0102 ..> c0002 : 4 relationships (see list)
    c0102 ..> c0045 : type in wait
    c0102 ..> c0101 : 4 relationships (see list)
    c0102 ..> c0102 : __init__() constructs _SharedTerminal
    c0104 ..> c0002 : 6 relationships (see list)
    c0104 ..> c0011 : _dispose() calls report()
    c0104 ..> c0071 : 3 relationships (see list)
    c0104 ..> c0081 : 4 relationships (see list)
    c0104 ..> c0088 : 8 relationships (see list)
    c0104 ..> c0091 : 12 relationships (see list)
    c0104 --> c0094 : field finished_plans
    c0104 ..> c0094 : 2 relationships (see list)
    c0104 ..> c0095 : type in __init__
    c0104 --> c0096 : field confirmed
    c0104 ..> c0096 : 3 relationships (see list)
    c0104 ..> c0104 : 35 relationships (see list)
    c0104 ..> c0105 : 7 relationships (see list)
    c0104 ..> c0106 : 6 relationships (see list)
    c0104 ..> c0110 : 9 relationships (see list)
    c0104 ..> c0128 : 8 relationships (see list)
    c0104 ..> c0134 : _check_summaries() constructs PlanningReadError
    c0104 ..> c0150 : type in _read_problem
    c0104 ..> c0160 : _in_scope() calls could_be_key()
    c0104 ..> c0166 : type in __init__
    c0104 ..> c0169 : 4 relationships (see list)
    c0104 ..> c0174 : type in __init__
    c0108 ..> c0107 : validate_cleanup_marker() constructs CleanupMarkerError
    c0108 ..> c0121 : validate_cleanup_marker() calls is_change_request()
    c0108 ..> c0122 : type in validate_cleanup_marker
    c0108 ..> c0123 : type in validate_cleanup_marker
    c0109 ..> c0003 : agree_definition_of_done() calls write()
    c0109 ..> c0069 : 2 relationships (see list)
    c0109 ..> c0073 : 2 relationships (see list)
    c0109 ..> c0083 : type in agree_definition_of_done
    c0109 ..> c0093 : type in agree_definition_of_done
    c0109 ..> c0109 : agree_definition_of_done() calls _deployment_agreement()
    c0109 ..> c0150 : 2 relationships (see list)
    c0110 ..> c0083 : type in __init__
    c0110 ..> c0085 : 3 relationships (see list)
    c0110 ..> c0087 : 2 relationships (see list)
    c0110 ..> c0088 : 5 relationships (see list)
    c0110 ..> c0110 : 2 relationships (see list)
    c0110 ..> c0121 : check_source() calls repository()
    c0110 ..> c0122 : type in check_source
    c0110 ..> c0123 : type in __init__
    c0110 ..> c0128 : ownership() calls tasks()
    c0110 ..> c0133 : type in __init__
    c0110 ..> c0160 : 2 relationships (see list)
    c0110 ..> c0164 : 2 relationships (see list)
    c0110 ..> c0165 : snapshot() constructs TicketSource
    c0110 ..> c0166 : type in __init__
    c0110 ..> c0167 : check_repository() calls origin()
    c0110 ..> c0171 : type in __init__
    c0111 ..> c0009 : initialise() calls save()
    c0111 ..> c0013 : prepare_foreman() calls install()
    c0111 ..> c0035 : prepare_foreman() calls prepare()
    c0111 ..> c0048 : type in __init__
    c0111 ..> c0071 : 2 relationships (see list)
    c0111 ..> c0083 : 6 relationships (see list)
    c0111 ..> c0084 : 3 relationships (see list)
    c0111 ..> c0085 : 2 relationships (see list)
    c0111 ..> c0097 : type in __init__
    c0111 ..> c0099 : type in __init__
    c0111 ..> c0101 : check_foreman() calls check()
    c0111 ..> c0111 : 3 relationships (see list)
    c0111 ..> c0112 : 2 relationships (see list)
    c0111 ..> c0121 : 2 relationships (see list)
    c0111 ..> c0123 : type in __init__
    c0111 ..> c0125 : check_foreman() calls login()
    c0111 ..> c0131 : 2 relationships (see list)
    c0111 ..> c0135 : type in __init__
    c0111 ..> c0150 : 5 relationships (see list)
    c0111 ..> c0160 : 4 relationships (see list)
    c0111 ..> c0162 : 2 relationships (see list)
    c0111 ..> c0165 : 3 relationships (see list)
    c0111 ..> c0166 : type in __init__
    c0111 ..> c0167 : 3 relationships (see list)
    c0111 ..> c0171 : type in __init__
    c0112 ..> c0013 : 3 relationships (see list)
    c0112 ..> c0099 : 2 relationships (see list)
    c0113 ..> c0081 : recover() calls snapshot()
    c0113 ..> c0083 : type in __init__
    c0113 ..> c0085 : 3 relationships (see list)
    c0113 ..> c0086 : preflight() constructs IntakeProblem
    c0113 ..> c0088 : 8 relationships (see list)
    c0113 ..> c0089 : 5 relationships (see list)
    c0113 ..> c0090 : 5 relationships (see list)
    c0113 ..> c0101 : check() calls check()
    c0113 ..> c0108 : _ensure_mapping() calls validate_cleanup_marker()
    c0113 ..> c0110 : 11 relationships (see list)
    c0113 ..> c0111 : preflight() calls inspect()
    c0113 ..> c0113 : 22 relationships (see list)
    c0113 ..> c0114 : _initial_mappings() calls worktree_name()
    c0113 ..> c0123 : type in __init__
    c0113 ..> c0128 : 12 relationships (see list)
    c0113 ..> c0133 : type in __init__
    c0113 ..> c0150 : _is_unfinished_factory_plan() constructs FactoryError
    c0113 ..> c0164 : 8 relationships (see list)
    c0113 ..> c0165 : type in _repository
    c0113 ..> c0166 : type in __init__
    c0113 ..> c0169 : 3 relationships (see list)
    c0113 ..> c0171 : type in __init__
    c0113 ..> c0174 : type in __init__
    c0114 ..> c0164 : type in worktree_name
    c0115 ..> c0002 : run() calls start()
    c0115 ..> c0011 : 2 relationships (see list)
    c0115 ..> c0035 : run() calls prepare()
    c0115 ..> c0050 : type in __init__
    c0115 ..> c0059 : type in __init__
    c0115 ..> c0076 : run() calls hold()
    c0115 ..> c0100 : type in __init__
    c0115 ..> c0150 : run() constructs FactoryError
    c0116 --> c0164 : field issue
    c0117 ..> c0002 : 15 relationships (see list)
    c0117 ..> c0011 : 6 relationships (see list)
    c0117 ..> c0031 : _watch() calls poll()
    c0117 ..> c0035 : _process_issue() calls prepare()
    c0117 ..> c0049 : type in __init__
    c0117 ..> c0051 : _watch() calls online()
    c0117 ..> c0052 : _watch() calls stop()
    c0117 ..> c0060 : type in __init__
    c0117 ..> c0083 : 6 relationships (see list)
    c0117 ..> c0085 : 5 relationships (see list)
    c0117 ..> c0087 : 2 relationships (see list)
    c0117 ..> c0088 : 3 relationships (see list)
    c0117 ..> c0089 : 2 relationships (see list)
    c0117 ..> c0091 : 30 relationships (see list)
    c0117 ..> c0101 : 3 relationships (see list)
    c0117 ..> c0104 : type in __init__
    c0117 ..> c0110 : _check_pending_repositories() calls check_repository()
    c0117 ..> c0113 : 5 relationships (see list)
    c0117 ..> c0116 : 13 relationships (see list)
    c0117 ..> c0117 : 36 relationships (see list)
    c0117 ..> c0118 : 21 relationships (see list)
    c0117 ..> c0119 : 2 relationships (see list)
    c0117 ..> c0150 : _read_issues() constructs FactoryError
    c0117 ..> c0159 : 3 relationships (see list)
    c0117 ..> c0160 : _read_issues() calls list_open()
    c0117 ..> c0164 : 15 relationships (see list)
    c0117 ..> c0165 : 8 relationships (see list)
    c0117 ..> c0166 : type in __init__
    c0118 --> c0085 : field pending_repositories
    c0118 --> c0116 : 2 relationships (see list)
    c0118 --> c0164 : field pending_lookup
    c0118 --> c0165 : 2 relationships (see list)
    c0120 ..> c0035 : _setup() calls validate_completion()
    c0120 ..> c0047 : _without_live_plain() calls unknown_status()
    c0120 ..> c0048 : type in __init__
    c0120 ..> c0050 : type in __init__
    c0120 ..> c0071 : _setup() calls load()
    c0120 ..> c0097 : type in __init__
    c0120 ..> c0120 : 3 relationships (see list)
    c0121 ..> c0122 : 3 relationships (see list)
    c0121 ..> c0150 : repository() constructs FactoryError
    c0123 ..> c0122 : 2 relationships (see list)
    c0124 ..> c0012 : uses_browser_login() calls request()
    c0124 ..> c0073 : uses_browser_login() calls read()
    c0124 ..> c0131 : type in uses_browser_login
    c0125 ..> c0125 : 7 relationships (see list)
    c0125 ..> c0126 : 2 relationships (see list)
    c0125 ..> c0131 : 7 relationships (see list)
    c0125 ..> c0150 : 5 relationships (see list)
    c0125 ..> c0156 : 2 relationships (see list)
    c0125 ..> c0159 : command() calls check_watch_stop()
    c0126 ..> c0081 : role_environment() calls update()
    c0126 ..> c0131 : type in role_environment
    c0126 ..> c0151 : role_environment() calls executable_path()
    c0127 ..> c0127 : 6 relationships (see list)
    c0127 ..> c0131 : type in __init__
    c0127 ..> c0150 : _python() constructs FactoryError
    c0127 ..> c0151 : _selected() calls executable_path()
    c0127 ..> c0152 : 7 relationships (see list)
    c0127 ..> c0156 : _python() calls run_owned()
    c0128 ..> c0101 : check() calls check()
    c0128 ..> c0125 : 2 relationships (see list)
    c0128 ..> c0128 : 12 relationships (see list)
    c0128 ..> c0129 : 3 relationships (see list)
    c0128 ..> c0131 : type in __init__
    c0128 ..> c0134 : 4 relationships (see list)
    c0130 ..> c0101 : check() calls check()
    c0130 ..> c0124 : uses_browser_login() calls uses_browser_login()
    c0130 ..> c0125 : 5 relationships (see list)
    c0130 ..> c0130 : 4 relationships (see list)
    c0130 ..> c0131 : 6 relationships (see list)
    c0131 ..> c0131 : validate() calls _validate_server()
    c0131 ..> c0132 : _validate_server() calls loopback_host()
    c0131 ..> c0150 : 2 relationships (see list)
    c0131 ..> c0157 : 2 relationships (see list)
    c0132 ..> c0131 : 3 relationships (see list)
    c0132 ..> c0150 : connection_from_mapping() constructs FactoryError
    c0134 --|> c0150 : inherits
    c0135 ..> c0131 : 6 relationships (see list)
    c0136 ..> c0136 : 20 relationships (see list)
    c0136 ..> c0137 : 13 relationships (see list)
    c0137 ..> c0001 : appendFleetNode() calls appendFleetNode()
    c0137 ..> c0137 : 33 relationships (see list)
    c0138 ..> c0009 : enter() calls run()
    c0138 ..> c0140 : 2 relationships (see list)
    c0138 ..> c0144 : type in __init__
    c0138 ..> c0150 : enter() constructs FactoryError
    c0139 ..> c0151 : absent() calls executable_path()
    c0139 ..> c0152 : install() calls no_installer()
    c0140 ..> c0075 : _attach_command() calls quote()
    c0141 ..> c0009 : enter() calls run()
    c0141 ..> c0150 : enter() constructs FactoryError
    c0142 ..> c0143 : 2 relationships (see list)
    c0142 ..> c0150 : install() constructs FactoryError
    c0142 ..> c0151 : absent() calls executable_path()
    c0142 ..> c0152 : 2 relationships (see list)
    c0144 ..> c0150 : validate() constructs FactoryError
    c0144 ..> c0157 : validate() calls nonblank()
    c0145 ..> c0144 : 3 relationships (see list)
    c0145 ..> c0150 : runtime_from_mapping() constructs FactoryError
    c0147 ..> c0002 : __init__() calls __init__()
    c0147 --|> c0150 : inherits
    c0148 ..> c0009 : run_command() calls run()
    c0148 ..> c0147 : run_command() constructs CommandFailed
    c0148 ..> c0150 : run_command() constructs FactoryError
    c0148 ..> c0159 : run_command() calls check_watch_stop()
    c0149 ..> c0149 : find_secret() calls read_env_file()
    c0152 ..> c0073 : install_locks() calls read()
    c0152 ..> c0150 : 6 relationships (see list)
    c0152 ..> c0152 : 4 relationships (see list)
    c0152 ..> c0154 : install_locks() calls write_new()
    c0152 ..> c0156 : 3 relationships (see list)
    c0154 ..> c0002 : 2 relationships (see list)
    c0154 ..> c0003 : 3 relationships (see list)
    c0154 ..> c0071 : read_generated_json() calls load()
    c0154 ..> c0150 : 6 relationships (see list)
    c0154 ..> c0154 : 9 relationships (see list)
    c0156 ..> c0002 : 2 relationships (see list)
    c0156 ..> c0150 : run_owned() constructs FactoryError
    c0156 ..> c0156 : 2 relationships (see list)
    c0156 ..> c0159 : run_owned() calls check_watch_stop()
    c0157 ..> c0150 : nonblank() constructs FactoryError
    c0159 ..> c0031 : watch_stop_scope() calls reset()
    c0159 ..> c0158 : watch_stop_scope() constructs WatchStop
    c0160 ..> c0148 : 2 relationships (see list)
    c0160 ..> c0150 : 3 relationships (see list)
    c0160 ..> c0160 : 9 relationships (see list)
    c0160 ..> c0161 : 7 relationships (see list)
    c0160 ..> c0162 : 3 relationships (see list)
    c0160 ..> c0163 : _api() constructs SourceReadError
    c0160 ..> c0164 : 3 relationships (see list)
    c0160 ..> c0165 : 9 relationships (see list)
    c0161 ..> c0163 : 2 relationships (see list)
    c0161 ..> c0165 : type in _malformed
    c0163 ..> c0002 : __init__() calls __init__()
    c0163 --|> c0150 : inherits
    c0164 --> c0165 : field source
    c0166 ..> c0162 : 2 relationships (see list)
    c0166 ..> c0164 : type in list_open
    c0166 ..> c0165 : 5 relationships (see list)
    c0167 ..> c0148 : origin() calls run_command()
    c0167 ..> c0150 : origin() constructs FactoryError
    c0167 ..> c0168 : origin() calls _resolve_repository()
    c0168 ..> c0150 : _resolve_repository() constructs FactoryError
    c0169 ..> c0003 : ensure() calls write()
    c0169 ..> c0075 : _network_git() calls quote()
    c0169 ..> c0091 : begin_cleanup_cycle() calls clear()
    c0169 ..> c0148 : 4 relationships (see list)
    c0169 --> c0150 : field cleanup_defaults
    c0169 ..> c0150 : ensure() constructs FactoryError
    c0169 ..> c0159 : ensure() calls check_watch_stop()
    c0169 ..> c0169 : 35 relationships (see list)
    c0169 ..> c0170 : _repository_entries() calls _worktree_entries()
    c0169 ..> c0172 : 14 relationships (see list)
    c0169 ..> c0173 : 6 relationships (see list)
    c0172 ..> c0002 : __init__() calls __init__()
    c0172 --|> c0150 : inherits
    c0173 --|> c0150 : inherits
```

## Source index

- c0000: `ForgetfulFactoryMod` — `docs/herdr-mod/forgetful-factory/main.js`:568
- c0001: `docs/herdr-mod/forgetful-factory/main.js` — `docs/herdr-mod/forgetful-factory/main.js`:1
- c0002: `BorrowedForemanTerminal` —
  `src/forgetful_factory/agents/adapters/agentshell/borrowed_terminal.py`:11
- c0003: `CopiedStderr` — `src/forgetful_factory/agents/adapters/agentshell/controller.py`:387
- c0004: `SessionState` — `src/forgetful_factory/agents/adapters/agentshell/controller.py`:160
- c0005: `_UncachedLoader` — `src/forgetful_factory/agents/adapters/agentshell/controller.py`:136
- c0006: `src/forgetful_factory/agents/adapters/agentshell/controller.py` —
  `src/forgetful_factory/agents/adapters/agentshell/controller.py`:1
- c0007: `src/forgetful_factory/agents/adapters/agentshell/foreman_runtime.py` —
  `src/forgetful_factory/agents/adapters/agentshell/foreman_runtime.py`:1
- c0008: `src/forgetful_factory/agents/adapters/agentshell/model_catalog.py` —
  `src/forgetful_factory/agents/adapters/agentshell/model_catalog.py`:1
- c0009: `ForemanOwner` — `src/forgetful_factory/agents/adapters/agentshell/owner.py`:104
- c0010: `src/forgetful_factory/agents/adapters/agentshell/owner.py` —
  `src/forgetful_factory/agents/adapters/agentshell/owner.py`:1
- c0011: `AgentShellOwner` — `src/forgetful_factory/agents/adapters/agentshell/owner_client.py`:240
- c0012: `src/forgetful_factory/agents/adapters/agentshell/owner_client.py` —
  `src/forgetful_factory/agents/adapters/agentshell/owner_client.py`:1
- c0013: `AgentShellRuntimeInstall` —
  `src/forgetful_factory/agents/adapters/agentshell/runtime_install.py`:24
- c0014: `AgentShellTerminal` — `src/forgetful_factory/agents/adapters/agentshell/terminal.py`:19
- c0015: `src/forgetful_factory/agents/adapters/agentshell/tmux_host.py` —
  `src/forgetful_factory/agents/adapters/agentshell/tmux_host.py`:1
- c0016: `HarnessCliInstall` — `src/forgetful_factory/agents/adapters/herdr/cli_install.py`:29
- c0017: `src/forgetful_factory/agents/adapters/herdr/cli_install.py` —
  `src/forgetful_factory/agents/adapters/herdr/cli_install.py`:1
- c0018: `HerdrClient` — `src/forgetful_factory/agents/adapters/herdr/client.py`:221
- c0019: `HerdrError` — `src/forgetful_factory/agents/adapters/herdr/client.py`:31
- c0020: `HerdrTarget` — `src/forgetful_factory/agents/adapters/herdr/client.py`:63
- c0021: `_ConnectProcess` — `src/forgetful_factory/agents/adapters/herdr/client.py`:205
- c0022: `_RpcReplyError` — `src/forgetful_factory/agents/adapters/herdr/client.py`:951
- c0023: `_UnexpectedEof` — `src/forgetful_factory/agents/adapters/herdr/client.py`:945
- c0024: `src/forgetful_factory/agents/adapters/herdr/client.py` —
  `src/forgetful_factory/agents/adapters/herdr/client.py`:1
- c0025: `RoleDefinition` — `src/forgetful_factory/agents/adapters/herdr/launcher.py`:291
- c0026: `src/forgetful_factory/agents/adapters/herdr/launcher.py` —
  `src/forgetful_factory/agents/adapters/herdr/launcher.py`:1
- c0027: `src/forgetful_factory/agents/adapters/herdr/model_catalog.py` —
  `src/forgetful_factory/agents/adapters/herdr/model_catalog.py`:1
- c0028: `HerdrForemanOwner` — `src/forgetful_factory/agents/adapters/herdr/owner.py`:143
- c0029: `HerdrOwnerDaemon` — `src/forgetful_factory/agents/adapters/herdr/owner.py`:179
- c0030: `src/forgetful_factory/agents/adapters/herdr/owner.py` —
  `src/forgetful_factory/agents/adapters/herdr/owner.py`:1
- c0031: `EventLogTailer` — `src/forgetful_factory/agents/adapters/herdr/supervision.py`:96
- c0032: `src/forgetful_factory/agents/adapters/herdr/supervision.py` —
  `src/forgetful_factory/agents/adapters/herdr/supervision.py`:1
- c0033: `HerdrForemanTerminal` — `src/forgetful_factory/agents/adapters/herdr/terminal.py`:40
- c0034: `src/forgetful_factory/agents/adapters/pi/agent_definitions.py` —
  `src/forgetful_factory/agents/adapters/pi/agent_definitions.py`:1
- c0035: `PiAgentTeam` — `src/forgetful_factory/agents/adapters/pi/agent_team.py`:53
- c0036: `CoordinatorProfiles` —
  `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py`:48
- c0037: `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py` —
  `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py`:1
- c0038: `src/forgetful_factory/agents/adapters/pi/native_home.py` —
  `src/forgetful_factory/agents/adapters/pi/native_home.py`:1
- c0039: `ResourceUpdate` — `src/forgetful_factory/agents/adapters/pi/role_resources.py`:44
- c0040: `src/forgetful_factory/agents/adapters/pi/role_resources.py` —
  `src/forgetful_factory/agents/adapters/pi/role_resources.py`:1
- c0041: `PiInstall` — `src/forgetful_factory/agents/adapters/pi/runtime_install.py`:22
- c0042: `src/forgetful_factory/agents/adapters/pi/selected_skills.py` —
  `src/forgetful_factory/agents/adapters/pi/selected_skills.py`:1
- c0043: `WorkerProfiles` — `src/forgetful_factory/agents/adapters/pi/worker_profiles.py`:16
- c0044: `AgentShellLifecycleDeadlines` — `src/forgetful_factory/agents/model.py`:229
- c0045: `ForemanReply` — `src/forgetful_factory/agents/model.py`:9
- c0046: `InitialAgentChoices` — `src/forgetful_factory/agents/model.py`:17
- c0047: `src/forgetful_factory/agents/model.py` — `src/forgetful_factory/agents/model.py`:1
- c0048: `AgentTeam` — `src/forgetful_factory/agents/ports.py`:38
- c0049: `ForemanTerminal` — `src/forgetful_factory/agents/ports.py`:9
- c0050: `PersistentForeman` — `src/forgetful_factory/agents/ports.py`:22
- c0051: `DiscordLink` — `src/forgetful_factory/channels/adapters/discord/link.py`:25
- c0052: `Relay` — `src/forgetful_factory/channels/adapters/discord/relay.py`:78
- c0053: `src/forgetful_factory/channels/adapters/discord/relay.py` —
  `src/forgetful_factory/channels/adapters/discord/relay.py`:1
- c0054: `TerminalChannel` — `src/forgetful_factory/channels/adapters/terminal.py`:8
- c0055: `ChatMessage` — `src/forgetful_factory/channels/model.py`:22
- c0056: `Delivery` — `src/forgetful_factory/channels/model.py`:13
- c0057: `DiscordSettings` — `src/forgetful_factory/channels/model.py`:29
- c0058: `src/forgetful_factory/channels/model.py` — `src/forgetful_factory/channels/model.py`:1
- c0059: `Channel` — `src/forgetful_factory/channels/ports.py`:6
- c0060: `ChatChannel` — `src/forgetful_factory/channels/ports.py`:16
- c0061: `src/forgetful_factory/cli/bootstrap.py` — `src/forgetful_factory/cli/bootstrap.py`:1
- c0062: `DeadlinePolicy` — `src/forgetful_factory/cli/deadlines.py`:9
- c0063: `src/forgetful_factory/cli/herdr_mod.py` — `src/forgetful_factory/cli/herdr_mod.py`:1
- c0064: `_InitialSetupState` — `src/forgetful_factory/cli/main.py`:895
- c0065: `_PiSetupTracker` — `src/forgetful_factory/cli/main.py`:1051
- c0066: `src/forgetful_factory/cli/main.py` — `src/forgetful_factory/cli/main.py`:1
- c0067: `src/forgetful_factory/cli/numbered_selection.py` —
  `src/forgetful_factory/cli/numbered_selection.py`:1
- c0068: `src/forgetful_factory/cli/resource_update.py` —
  `src/forgetful_factory/cli/resource_update.py`:1
- c0069: `WatchOutput` — `src/forgetful_factory/cli/watch_output.py`:12
- c0070: `src/forgetful_factory/configuration.py` — `src/forgetful_factory/configuration.py`:1
- c0071: `FileCleanupReceipts` — `src/forgetful_factory/factory/adapters/cleanup_receipts.py`:60
- c0072: `src/forgetful_factory/factory/adapters/cleanup_receipts.py` —
  `src/forgetful_factory/factory/adapters/cleanup_receipts.py`:1
- c0073: `MarkdownAgreement` — `src/forgetful_factory/factory/adapters/markdown_agreement.py`:7
- c0074: `TomlConfigurationStore` —
  `src/forgetful_factory/factory/adapters/toml_configuration.py`:71
- c0075: `src/forgetful_factory/factory/adapters/toml_configuration.py` —
  `src/forgetful_factory/factory/adapters/toml_configuration.py`:1
- c0076: `WorkspaceWatchLease` — `src/forgetful_factory/factory/adapters/watch_lease.py`:10
- c0077: `WatchLog` — `src/forgetful_factory/factory/adapters/watch_log.py`:26
- c0078: `_Handler` — `src/forgetful_factory/factory/adapters/watch_log.py`:14
- c0079: `_PrintableFormatter` — `src/forgetful_factory/factory/adapters/watch_log.py`:21
- c0080: `ObservedTerminal` — `src/forgetful_factory/factory/adapters/watch_status.py`:253
- c0081: `PlainWatchObservation` — `src/forgetful_factory/factory/adapters/watch_status.py`:135
- c0082: `src/forgetful_factory/factory/adapters/watch_status.py` —
  `src/forgetful_factory/factory/adapters/watch_status.py`:1
- c0083: `FactoryConfiguration` — `src/forgetful_factory/factory/model/configuration.py`:16
- c0084: `src/forgetful_factory/factory/model/configuration.py` —
  `src/forgetful_factory/factory/model/configuration.py`:1
- c0085: `RepositoryReference` — `src/forgetful_factory/factory/model/repositories.py`:7
- c0086: `IntakeProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:164
- c0087: `RepositoryProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:160
- c0088: `ScaffoldProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:140
- c0089: `ScaffoldReadProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:156
- c0090: `UncertainScaffold` — `src/forgetful_factory/factory/model/watcher_problems.py`:168
- c0091: `WatcherAlerts` — `src/forgetful_factory/factory/model/watcher_problems.py`:172
- c0092: `src/forgetful_factory/factory/model/watcher_problems.py` —
  `src/forgetful_factory/factory/model/watcher_problems.py`:1
- c0093: `AgreementStore` — `src/forgetful_factory/factory/ports.py`:65
- c0094: `CleanupPlan` — `src/forgetful_factory/factory/ports.py`:39
- c0095: `CleanupReceipts` — `src/forgetful_factory/factory/ports.py`:53
- c0096: `CleanupSet` — `src/forgetful_factory/factory/ports.py`:21
- c0097: `ConfigurationStore` — `src/forgetful_factory/factory/ports.py`:10
- c0098: `FinishedCleanup` — `src/forgetful_factory/factory/ports.py`:48
- c0099: `ToolInstaller` — `src/forgetful_factory/factory/ports.py`:81
- c0100: `WatchLease` — `src/forgetful_factory/factory/ports.py`:16
- c0101: `ChatRelay` — `src/forgetful_factory/factory/services/chat_relay.py`:29
- c0102: `_SharedTerminal` — `src/forgetful_factory/factory/services/chat_relay.py`:161
- c0103: `src/forgetful_factory/factory/services/chat_relay.py` —
  `src/forgetful_factory/factory/services/chat_relay.py`:1
- c0104: `CleanupCompleted` — `src/forgetful_factory/factory/services/cleanup_completed.py`:39
- c0105: `CompletedWork` — `src/forgetful_factory/factory/services/cleanup_completed.py`:24
- c0106: `src/forgetful_factory/factory/services/cleanup_completed.py` —
  `src/forgetful_factory/factory/services/cleanup_completed.py`:1
- c0107: `CleanupMarkerError` — `src/forgetful_factory/factory/services/cleanup_marker.py`:11
- c0108: `src/forgetful_factory/factory/services/cleanup_marker.py` —
  `src/forgetful_factory/factory/services/cleanup_marker.py`:1
- c0109: `src/forgetful_factory/factory/services/definition_of_done.py` —
  `src/forgetful_factory/factory/services/definition_of_done.py`:1
- c0110: `FactoryRecords` — `src/forgetful_factory/factory/services/factory_records.py`:17
- c0111: `InitialiseFactory` — `src/forgetful_factory/factory/services/initialise_factory.py`:37
- c0112: `src/forgetful_factory/factory/services/initialise_factory.py` —
  `src/forgetful_factory/factory/services/initialise_factory.py`:1
- c0113: `ScaffoldIssue` — `src/forgetful_factory/factory/services/scaffold_issue.py`:38
- c0114: `src/forgetful_factory/factory/services/scaffold_issue.py` —
  `src/forgetful_factory/factory/services/scaffold_issue.py`:1
- c0115: `StartForeman` — `src/forgetful_factory/factory/services/start_foreman.py`:14
- c0116: `BlockedWork` — `src/forgetful_factory/factory/services/watch_factory.py`:29
- c0117: `WatchFactory` — `src/forgetful_factory/factory/services/watch_factory.py`:63
- c0118: `_WatchState` — `src/forgetful_factory/factory/services/watch_factory.py`:40
- c0119: `_WorkAction` — `src/forgetful_factory/factory/services/watch_factory.py`:56
- c0120: `WatchStatus` — `src/forgetful_factory/factory/services/watch_status.py`:10
- c0121: `GitHubForge` — `src/forgetful_factory/forge/adapters/github.py`:8
- c0122: `RepositoryRef` — `src/forgetful_factory/forge/model.py`:6
- c0123: `Forge` — `src/forgetful_factory/forge/ports.py`:6
- c0124: `src/forgetful_factory/planning/adapters/forgetful/authentication.py` —
  `src/forgetful_factory/planning/adapters/forgetful/authentication.py`:1
- c0125: `AgentForgetfulConnection` —
  `src/forgetful_factory/planning/adapters/forgetful/connection.py`:59
- c0126: `src/forgetful_factory/planning/adapters/forgetful/connection.py` —
  `src/forgetful_factory/planning/adapters/forgetful/connection.py`:1
- c0127: `ForgetfulInstall` — `src/forgetful_factory/planning/adapters/forgetful/install.py`:26
- c0128: `ForgetfulPlanStore` — `src/forgetful_factory/planning/adapters/forgetful/plan_store.py`:13
- c0129: `src/forgetful_factory/planning/adapters/forgetful/plan_store.py` —
  `src/forgetful_factory/planning/adapters/forgetful/plan_store.py`:1
- c0130: `ForgetfulSetup` — `src/forgetful_factory/planning/adapters/forgetful/setup.py`:9
- c0131: `ForgetfulConnection` — `src/forgetful_factory/planning/model.py`:13
- c0132: `src/forgetful_factory/planning/model.py` — `src/forgetful_factory/planning/model.py`:1
- c0133: `PlanStore` — `src/forgetful_factory/planning/ports.py`:11
- c0134: `PlanningReadError` — `src/forgetful_factory/planning/ports.py`:7
- c0135: `PlanningSetup` — `src/forgetful_factory/planning/ports.py`:38
- c0136: `ForgetfulFactoryMod` —
  `src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js`:568
- c0137: `src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js` —
  `src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js`:1
- c0138: `HerdrHost` — `src/forgetful_factory/runtime/adapters/herdr.py`:22
- c0139: `HerdrInstall` — `src/forgetful_factory/runtime/adapters/herdr.py`:69
- c0140: `src/forgetful_factory/runtime/adapters/herdr.py` —
  `src/forgetful_factory/runtime/adapters/herdr.py`:1
- c0141: `TmuxHost` — `src/forgetful_factory/runtime/adapters/tmux.py`:28
- c0142: `TmuxInstall` — `src/forgetful_factory/runtime/adapters/tmux.py`:54
- c0143: `src/forgetful_factory/runtime/adapters/tmux.py` —
  `src/forgetful_factory/runtime/adapters/tmux.py`:1
- c0144: `RuntimeSettings` — `src/forgetful_factory/runtime/model.py`:11
- c0145: `src/forgetful_factory/runtime/model.py` — `src/forgetful_factory/runtime/model.py`:1
- c0146: `SessionHost` — `src/forgetful_factory/runtime/ports.py`:4
- c0147: `CommandFailed` — `src/forgetful_factory/shared/command.py`:7
- c0148: `src/forgetful_factory/shared/command.py` — `src/forgetful_factory/shared/command.py`:1
- c0149: `src/forgetful_factory/shared/env_file.py` — `src/forgetful_factory/shared/env_file.py`:1
- c0150: `FactoryError` — `src/forgetful_factory/shared/errors.py`:1
- c0151: `src/forgetful_factory/shared/executables.py` —
  `src/forgetful_factory/shared/executables.py`:1
- c0152: `src/forgetful_factory/shared/installation.py` —
  `src/forgetful_factory/shared/installation.py`:1
- c0153: `src/forgetful_factory/shared/printable.py` — `src/forgetful_factory/shared/printable.py`:1
- c0154: `src/forgetful_factory/shared/resource_files.py` —
  `src/forgetful_factory/shared/resource_files.py`:1
- c0155: `src/forgetful_factory/shared/resources.py` — `src/forgetful_factory/shared/resources.py`:1
- c0156: `src/forgetful_factory/shared/sensitive_command.py` —
  `src/forgetful_factory/shared/sensitive_command.py`:1
- c0157: `src/forgetful_factory/shared/validation.py` —
  `src/forgetful_factory/shared/validation.py`:1
- c0158: `WatchStop` — `src/forgetful_factory/shared/watch_stop.py`:8
- c0159: `src/forgetful_factory/shared/watch_stop.py` —
  `src/forgetful_factory/shared/watch_stop.py`:1
- c0160: `GitHubTicketing` — `src/forgetful_factory/ticketing/adapters/github.py`:49
- c0161: `src/forgetful_factory/ticketing/adapters/github.py` —
  `src/forgetful_factory/ticketing/adapters/github.py`:1
- c0162: `Label` — `src/forgetful_factory/ticketing/model.py`:33
- c0163: `SourceReadError` — `src/forgetful_factory/ticketing/model.py`:11
- c0164: `Ticket` — `src/forgetful_factory/ticketing/model.py`:38
- c0165: `TicketSource` — `src/forgetful_factory/ticketing/model.py`:22
- c0166: `Ticketing` — `src/forgetful_factory/ticketing/ports.py`:6
- c0167: `GitRepositories` — `src/forgetful_factory/workspace/adapters/git/repositories.py`:15
- c0168: `src/forgetful_factory/workspace/adapters/git/repositories.py` —
  `src/forgetful_factory/workspace/adapters/git/repositories.py`:1
- c0169: `GitWorktrees` — `src/forgetful_factory/workspace/adapters/git/worktrees.py`:33
- c0170: `src/forgetful_factory/workspace/adapters/git/worktrees.py` —
  `src/forgetful_factory/workspace/adapters/git/worktrees.py`:1
- c0171: `LocalRepositories` — `src/forgetful_factory/workspace/ports.py`:8
- c0172: `WorktreeProblem` — `src/forgetful_factory/workspace/ports.py`:18
- c0173: `WorktreeReadError` — `src/forgetful_factory/workspace/ports.py`:14
- c0174: `Worktrees` — `src/forgetful_factory/workspace/ports.py`:27

## Relationships

- c0000 ..> c0000: `fetchWorkspacePlans() calls runForgetful()`
- c0000 ..> c0000: `init() calls refresh()`
- c0000 ..> c0000: `loadWorkspaceState() calls fetchWorkspacePlans()`
- c0000 ..> c0000: `loadWorkspaceState() calls resolveExecutable()`
- c0000 ..> c0000: `loadWorkspaceState() calls runForgetful()`
- c0000 ..> c0000: `refresh() calls activeWorkspace()`
- c0000 ..> c0000: `refresh() calls loadWorkspaceState()`
- c0000 ..> c0000: `render() calls activeWorkspace()`
- c0000 ..> c0000: `render() calls refresh()`
- c0000 ..> c0000: `render() calls renderHeader()`
- c0000 ..> c0000: `render() calls renderWorkspaceBody()`
- c0000 ..> c0000: `render() calls renderWorkspaceTabs()`
- c0000 ..> c0000: `renderFleetMember() calls renderBadge()`
- c0000 ..> c0000: `renderHeader() calls refresh()`
- c0000 ..> c0000: `renderPlanCard() calls renderBadge()`
- c0000 ..> c0000: `renderPlanCard() calls renderTaskRow()`
- c0000 ..> c0000: `renderTaskRow() calls renderBadge()`
- c0000 ..> c0000: `renderWorkspaceBody() calls renderFleetMember()`
- c0000 ..> c0000: `renderWorkspaceBody() calls renderPlanCard()`
- c0000 ..> c0000: `renderWorkspaceTabs() calls refresh()`
- c0000 ..> c0001: `loadWorkspaceState() calls parseForgetfulToml()`
- c0000 ..> c0001: `loadWorkspaceState() calls trimTrailingSlashes()`
- c0000 ..> c0001: `refresh() calls discoverWorkspaces()`
- c0000 ..> c0001: `render() calls discoverWorkspaces()`
- c0000 ..> c0001: `renderFleetMember() calls openTerminal()`
- c0000 ..> c0001: `renderFleetMember() calls statusColor()`
- c0000 ..> c0001: `renderPlanCard() calls planStatusColor()`
- c0000 ..> c0001: `renderPlanCard() calls summarizeTasks()`
- c0000 ..> c0001: `renderTaskRow() calls taskRowColor()`
- c0000 ..> c0001: `resolveExecutable() calls resolveExecutablePath()`
- c0000 ..> c0001: `resolveExecutable() calls trimTrailingSlashes()`
- c0000 ..> c0001: `runForgetful() calls buildForgetfulCommand()`
- c0000 ..> c0001: `runForgetful() calls parseForgetfulJson()`
- c0001 ..> c0001: `appendFleetNode() calls inferRole()`
- c0001 ..> c0001: `appendFleetNode() calls readTermReport()`
- c0001 ..> c0001: `appendFleetNode() calls readTermStatus()`
- c0001 ..> c0001: `buildForgetfulCommand() calls trimTrailingSlashes()`
- c0001 ..> c0001: `buildForgetfulCommand() calls validateForgetfulExecutable()`
- c0001 ..> c0001: `buildForgetfulCommand() calls validateSafeString()`
- c0001 ..> c0001: `buildForgetfulCommand() calls validateServerUrl()`
- c0001 ..> c0001: `buildForgetfulConfig() calls validateForgetfulExecutable()`
- c0001 ..> c0001: `buildForgetfulConfig() calls validateSafeString()`
- c0001 ..> c0001: `buildForgetfulConfig() calls validateServerUrl()`
- c0001 ..> c0001: `buildSortedFleet() calls appendFleetNode()`
- c0001 ..> c0001: `discoverWorkspaces() calls buildSortedFleet()`
- c0001 ..> c0001: `discoverWorkspaces() calls groupTerminalsByWorkspace()`
- c0001 ..> c0001: `discoverWorkspaces() calls normalizeTrustedWorkspaces()`
- c0001 ..> c0001: `extractForgetfulSection() calls parseTomlHeader()`
- c0001 ..> c0001: `extractForgetfulSection() calls parseTomlValue()`
- c0001 ..> c0001: `extractForgetfulSection() calls stripTomlComment()`
- c0001 ..> c0001: `groupTerminalsByWorkspace() calls inferMachine()`
- c0001 ..> c0001: `groupTerminalsByWorkspace() calls resolveWorkspaceForTerm()`
- c0001 ..> c0001: `groupTerminalsByWorkspace() calls trimTrailingSlashes()`
- c0001 ..> c0001: `normalizeTrustedWorkspaces() calls trimTrailingSlashes()`
- c0001 ..> c0001: `parseForgetfulJson() calls tryParseForgetfulObject()`
- c0001 ..> c0001: `parseForgetfulToml() calls buildForgetfulConfig()`
- c0001 ..> c0001: `parseForgetfulToml() calls extractForgetfulSection()`
- c0001 ..> c0001: `resolveExecutablePath() calls trimTrailingSlashes()`
- c0001 ..> c0001: `resolveExecutablePath() calls validateForgetfulExecutable()`
- c0001 ..> c0001: `resolveExecutablePath() calls validateSafeString()`
- c0001 ..> c0001: `sortWorkspaceTerms() calls inferRole()`
- c0001 ..> c0001: `stripTomlComment() calls stepTomlQuote()`
- c0001 ..> c0001: `summarizeTasks() calls accumulateTask()`
- c0001 ..> c0001: `validateForgetfulExecutable() calls validateSafeString()`
- c0001 ..> c0001: `validateServerUrl() calls isLoopbackHost()`
- c0001 ..> c0001: `validateServerUrl() calls validateSafeString()`
- c0001 ..> c0137: `appendFleetNode() calls appendFleetNode()`
- c0002 ..> c0002: `send() calls _request()`
- c0002 ..> c0002: `start() calls _request()`
- c0002 ..> c0014: `close() calls close()`
- c0002 ..> c0045: `type in wait`
- c0002 ..> c0150: `_request() constructs FactoryError`
- c0002 ..> c0150: `wait() constructs FactoryError`
- c0002 ..> c0159: `_request() calls check_watch_stop()`
- c0002 ..> c0159: `wait() calls check_watch_stop()`
- c0003 ..> c0002: `write() calls close()`
- c0003 ..> c0073: `write() calls write()`
- c0006 ..> c0002: `close_session() calls close()`
- c0006 ..> c0002: `control() calls close()`
- c0006 ..> c0002: `control() calls wait()`
- c0006 ..> c0002: `resume_exit_observation() calls wait()`
- c0006 ..> c0002: `supervise_session() calls wait()`
- c0006 ..> c0004: `serve() constructs SessionState`
- c0006 ..> c0005: `load_host() constructs _UncachedLoader`
- c0006 ..> c0006: `become_ready() calls ready()`
- c0006 ..> c0006: `build_shell() calls runtime()`
- c0006 ..> c0006: `control() calls serve()`
- c0006 ..> c0006: `interact() calls become_ready()`
- c0006 ..> c0006: `interact() calls cancel_tasks()`
- c0006 ..> c0006: `interact() calls forward_replies()`
- c0006 ..> c0006: `interact() calls send_line()`
- c0006 ..> c0006: `main() calls control()`
- c0006 ..> c0006: `open_session() calls capture_worker()`
- c0006 ..> c0006: `replace_failed_exit_task() calls resume_exit_observation()`
- c0006 ..> c0006: `serve() calls build_shell()`
- c0006 ..> c0006: `serve() calls close_session()`
- c0006 ..> c0006: `serve() calls load_host()`
- c0006 ..> c0006: `serve() calls open_session()`
- c0006 ..> c0006: `serve() calls supervise_session()`
- c0006 ..> c0006: `serve() calls validate_launch_config()`
- c0006 ..> c0006: `supervise_session() calls cancel_tasks()`
- c0006 ..> c0006: `supervise_session() calls interact()`
- c0006 ..> c0006: `supervise_session() calls replace_failed_exit_task()`
- c0006 ..> c0006: `supervise_session() calls worker_exited()`
- c0006 ..> c0015: `capture_worker() calls pin_worker()`
- c0006 ..> c0015: `supervise_session() calls retain_identity()`
- c0006 ..> c0018: `send_line() calls send_text()`
- c0006 ..> c0128: `control() calls create_task()`
- c0006 ..> c0128: `interact() calls create_task()`
- c0006 ..> c0128: `main() calls create_task()`
- c0006 ..> c0128: `replace_failed_exit_task() calls create_task()`
- c0006 ..> c0128: `supervise_session() calls create_task()`
- c0007 ..> c0003: `factory_launcher() calls write()`
- c0007 ..> c0007: `factory_launcher() calls runtime_directory()`
- c0007 ..> c0075: `factory_launcher() calls quote()`
- c0007 ..> c0150: `factory_launcher() constructs FactoryError`
- c0007 ..> c0150: `runtime_directory() constructs FactoryError`
- c0007 ..> c0154: `runtime_directory() calls check_real_path()`
- c0008 ..> c0035: `main() calls list_models()`
- c0009 ..> c0002: `_await_readiness() calls wait()`
- c0009 ..> c0002: `_cleanup() calls close()`
- c0009 ..> c0002: `_close_controller() calls close()`
- c0009 ..> c0002: `_close_controller() calls wait()`
- c0009 ..> c0002: `_complete_handover() calls close()`
- c0009 ..> c0002: `control() calls close()`
- c0009 ..> c0002: `reap_watcher() calls wait()`
- c0009 ..> c0002: `relay() calls close()`
- c0009 ..> c0002: `run() calls close()`
- c0009 ..> c0002: `run() calls wait()`
- c0009 ..> c0002: `start_watcher() calls close()`
- c0009 ..> c0003: `_complete_handover() calls write()`
- c0009 ..> c0003: `_relay_request() calls write()`
- c0009 ..> c0003: `_start_controller() calls write()`
- c0009 ..> c0003: `control() calls write()`
- c0009 ..> c0003: `relay() calls write()`
- c0009 ..> c0003: `run() calls write()`
- c0009 ..> c0009: `_apply_controller_event() calls _apply_controller_problem()`
- c0009 ..> c0009: `_apply_controller_event() calls save()`
- c0009 ..> c0009: `_apply_controller_problem() calls save()`
- c0009 ..> c0009: `_apply_controller_problem() calls stop_watcher()`
- c0009 ..> c0009: `_cleanup() calls _close_controller()`
- c0009 ..> c0009: `_cleanup() calls _remove_control_socket()`
- c0009 ..> c0009: `_cleanup() calls stop_watcher()`
- c0009 ..> c0009: `_close_controller() calls save()`
- c0009 ..> c0009: `_finish_observation() calls save()`
- c0009 ..> c0009: `_reject_controller_event() calls save()`
- c0009 ..> c0009: `_reject_controller_event() calls stop_watcher()`
- c0009 ..> c0009: `_start_controller() calls observe()`
- c0009 ..> c0009: `control() calls start_watcher()`
- c0009 ..> c0009: `control() calls stop_watcher()`
- c0009 ..> c0009: `observe() calls _apply_controller_event()`
- c0009 ..> c0009: `observe() calls _finish_observation()`
- c0009 ..> c0009: `observe() calls _reject_controller_event()`
- c0009 ..> c0009: `observe() calls _validate_readiness()`
- c0009 ..> c0009: `relay() calls _relay_request()`
- c0009 ..> c0009: `run() calls _await_readiness()`
- c0009 ..> c0009: `run() calls _cleanup()`
- c0009 ..> c0009: `run() calls _complete_handover()`
- c0009 ..> c0009: `run() calls _start_controller()`
- c0009 ..> c0009: `run() calls save()`
- c0009 ..> c0009: `start_watcher() calls reap_watcher()`
- c0009 ..> c0009: `start_watcher() calls relay()`
- c0009 ..> c0009: `start_watcher() calls stop_watcher()`
- c0009 ..> c0010: `observe() calls _controller_event()`
- c0009 ..> c0010: `relay() calls _watcher_request()`
- c0009 ..> c0044: `__init__() constructs AgentShellLifecycleDeadlines`
- c0009 ..> c0044: `_start_controller() constructs AgentShellLifecycleDeadlines`
- c0009 ..> c0075: `_apply_controller_problem() calls quote()`
- c0009 ..> c0128: `_start_controller() calls create_task()`
- c0009 ..> c0128: `start_watcher() calls create_task()`
- c0009 ..> c0150: `_apply_controller_problem() constructs FactoryError`
- c0009 ..> c0150: `_await_readiness() constructs FactoryError`
- c0009 ..> c0150: `_complete_handover() constructs FactoryError`
- c0009 ..> c0150: `_finish_observation() constructs FactoryError`
- c0009 ..> c0150: `_reject_controller_event() constructs FactoryError`
- c0009 ..> c0150: `_relay_request() constructs FactoryError`
- c0009 ..> c0150: `control() constructs FactoryError`
- c0009 ..> c0150: `observe() constructs FactoryError`
- c0009 ..> c0150: `reap_watcher() constructs FactoryError`
- c0009 ..> c0150: `start_watcher() constructs FactoryError`
- c0009 ..> c0154: `save() calls replace_generated_json()`
- c0010 ..> c0002: `_acquire_owner_lock() calls close()`
- c0010 ..> c0002: `_prepare_owner_startup() calls close()`
- c0010 ..> c0002: `entrypoint() calls close()`
- c0010 ..> c0007: `_prepare_owner_startup() calls runtime_directory()`
- c0010 ..> c0009: `entrypoint() calls run()`
- c0010 ..> c0009: `main() calls run()`
- c0010 ..> c0009: `main() constructs ForemanOwner`
- c0010 ..> c0010: `_controller_event() calls _validate_target()`
- c0010 ..> c0010: `_prepare_owner_startup() calls _acquire_owner_lock()`
- c0010 ..> c0010: `entrypoint() calls _prepare_owner_startup()`
- c0010 ..> c0010: `entrypoint() calls _report_startup_error()`
- c0010 ..> c0010: `entrypoint() calls main()`
- c0010 ..> c0012: `_prepare_owner_startup() calls read_state()`
- c0010 ..> c0075: `_acquire_owner_lock() calls quote()`
- c0010 ..> c0128: `main() calls create_task()`
- c0010 ..> c0150: `_acquire_owner_lock() constructs FactoryError`
- c0010 ..> c0150: `_prepare_owner_startup() constructs FactoryError`
- c0010 ..> c0150: `_watcher_request() constructs FactoryError`
- c0011 ..> c0012: `report() calls report_owner_status()`
- c0011 ..> c0012: `saved() calls read_state()`
- c0011 ..> c0012: `start() calls start_owner()`
- c0011 ..> c0012: `status() calls request()`
- c0011 ..> c0044: `__init__() constructs AgentShellLifecycleDeadlines`
- c0011 ..> c0044: `type in __init__`
- c0011 ..> c0146: `type in __init__`
- c0012 ..> c0002: `start_owner() calls close()`
- c0012 ..> c0002: `start_owner() calls wait()`
- c0012 ..> c0007: `read_state() calls runtime_directory()`
- c0012 ..> c0007: `request() calls runtime_directory()`
- c0012 ..> c0007: `start_owner() calls runtime_directory()`
- c0012 ..> c0009: `start_owner() calls run()`
- c0012 ..> c0012: `_is_valid_target() calls _is_herdr_target()`
- c0012 ..> c0012: `_is_valid_target() calls _is_tmux_target()`
- c0012 ..> c0012: `_reply() calls _is_valid_target()`
- c0012 ..> c0012: `report_owner_status() calls read_state()`
- c0012 ..> c0012: `report_owner_status() calls request()`
- c0012 ..> c0012: `request() calls _reply()`
- c0012 ..> c0012: `request() calls read_state()`
- c0012 ..> c0012: `start_owner() calls _reply()`
- c0012 ..> c0044: `start_owner() constructs AgentShellLifecycleDeadlines`
- c0012 ..> c0044: `type in start_owner`
- c0012 ..> c0047: `report_owner_status() calls unknown_status()`
- c0012 ..> c0052: `request() calls connect()`
- c0012 ..> c0075: `report_owner_status() calls quote()`
- c0012 ..> c0075: `request() calls quote()`
- c0012 ..> c0138: `start_owner() calls spec()`
- c0012 ..> c0146: `type in start_owner`
- c0012 ..> c0150: `_reply() constructs FactoryError`
- c0012 ..> c0150: `read_state() constructs FactoryError`
- c0012 ..> c0150: `request() constructs FactoryError`
- c0012 ..> c0150: `start_owner() constructs FactoryError`
- c0012 ..> c0154: `read_state() calls read_generated_json()`
- c0013 ..> c0013: `install() calls _inputs()`
- c0013 ..> c0013: `ready() calls _inputs()`
- c0013 ..> c0013: `unready() calls ready()`
- c0013 ..> c0150: `install() constructs FactoryError`
- c0013 ..> c0152: `install() calls check_uv()`
- c0013 ..> c0152: `install() calls no_installer()`
- c0013 ..> c0152: `install() calls run_install()`
- c0013 ..> c0152: `install() calls sync_fingerprint()`
- c0013 ..> c0152: `ready() calls runtime_ready()`
- c0014 ..> c0002: `close() calls close()`
- c0014 ..> c0002: `start() calls start()`
- c0014 ..> c0003: `_write() calls write()`
- c0014 ..> c0014: `_read() calls _expect()`
- c0014 ..> c0014: `_read() calls _receive()`
- c0014 ..> c0014: `_read() calls _take()`
- c0014 ..> c0014: `send() calls _read()`
- c0014 ..> c0014: `send() calls _write()`
- c0014 ..> c0014: `start() calls _read()`
- c0014 ..> c0014: `start() calls _write()`
- c0014 ..> c0014: `start() calls close()`
- c0014 ..> c0014: `wait() calls _expect()`
- c0014 ..> c0014: `wait() calls _receive()`
- c0014 ..> c0014: `wait() calls _take()`
- c0014 ..> c0044: `__init__() constructs AgentShellLifecycleDeadlines`
- c0014 ..> c0044: `type in __init__`
- c0014 --> c0045: `field received`
- c0014 ..> c0045: `_take() constructs ForemanReply`
- c0014 ..> c0045: `type in wait`
- c0014 ..> c0054: `startup_hint() calls how_to_reach()`
- c0014 ..> c0059: `type in __init__`
- c0014 ..> c0073: `_receive() calls read()`
- c0014 ..> c0138: `start() calls spec()`
- c0014 ..> c0146: `type in __init__`
- c0014 ..> c0150: `_expect() constructs FactoryError`
- c0014 ..> c0150: `_read() constructs FactoryError`
- c0014 ..> c0150: `_receive() constructs FactoryError`
- c0014 ..> c0150: `_take() constructs FactoryError`
- c0014 ..> c0150: `_write() constructs FactoryError`
- c0014 ..> c0150: `close() constructs FactoryError`
- c0014 ..> c0150: `start() constructs FactoryError`
- c0014 ..> c0159: `_read() calls check_watch_stop()`
- c0014 ..> c0159: `_write() calls check_watch_stop()`
- c0014 ..> c0159: `wait() calls check_watch_stop()`
- c0015 ..> c0002: `pin_worker() calls close()`
- c0016 ..> c0017: `__init__() calls required_harness_executables()`
- c0016 ..> c0151: `absent() calls executable_path()`
- c0016 ..> c0152: `install() calls no_installer()`
- c0018 ..> c0002: `_close_connection() calls wait()`
- c0018 ..> c0003: `_send_and_await() calls write()`
- c0018 ..> c0009: `_run_sync() calls run()`
- c0018 ..> c0018: `__aexit__() calls close()`
- c0018 ..> c0018: `_cleanup_failed_run() calls kill_terminal()`
- c0018 ..> c0018: `_cleanup_failed_run() calls remove_terminal()`
- c0018 ..> c0018: `_close_connection() calls close()`
- c0018 ..> c0018: `_connect_command() calls _resolve_executable()`
- c0018 ..> c0018: `_drop_connection() calls _close_connection()`
- c0018 ..> c0018: `_ensure_connection() calls _drop_connection()`
- c0018 ..> c0018: `_ensure_connection() calls _open_connection()`
- c0018 ..> c0018: `_open_connection() calls _connect_command()`
- c0018 ..> c0018: `_open_connection() calls _drain_stderr()`
- c0018 ..> c0018: `_open_subscription() calls _send_and_await()`
- c0018 ..> c0018: `_rpc() calls _drop_connection()`
- c0018 ..> c0018: `_rpc() calls _lock()`
- c0018 ..> c0018: `_rpc() calls _rpc_once()`
- c0018 ..> c0018: `_rpc_once() calls _drop_connection()`
- c0018 ..> c0018: `_rpc_once() calls _ensure_connection()`
- c0018 ..> c0018: `_rpc_once() calls _send_and_await()`
- c0018 ..> c0018: `_send_and_await() calls _decode_json_line()`
- c0018 ..> c0018: `_send_and_await() calls _eof_error()`
- c0018 ..> c0018: `_send_and_await() calls _match_rpc_reply()`
- c0018 ..> c0018: `_validate_captured_target() calls _extract_core_id()`
- c0018 ..> c0018: `_validate_captured_target() calls _resolved_session()`
- c0018 ..> c0018: `capture_target() calls _validate_captured_target()`
- c0018 ..> c0018: `capture_target() calls get_terminal()`
- c0018 ..> c0018: `capture_target() calls server_status()`
- c0018 ..> c0018: `capture_target_sync() calls _run_sync()`
- c0018 ..> c0018: `capture_target_sync() calls capture_target()`
- c0018 ..> c0018: `close() calls _close_connection()`
- c0018 ..> c0018: `get_terminal() calls _rpc()`
- c0018 ..> c0018: `get_terminal_sync() calls _run_sync()`
- c0018 ..> c0018: `get_terminal_sync() calls get_terminal()`
- c0018 ..> c0018: `inspect_terminal() calls _extract_core_id()`
- c0018 ..> c0018: `inspect_terminal() calls _resolved_session()`
- c0018 ..> c0018: `inspect_terminal() calls get_terminal()`
- c0018 ..> c0018: `inspect_terminal() calls server_status()`
- c0018 ..> c0018: `inspect_terminal_sync() calls _run_sync()`
- c0018 ..> c0018: `inspect_terminal_sync() calls inspect_terminal()`
- c0018 ..> c0018: `kill_terminal() calls _rpc()`
- c0018 ..> c0018: `kill_terminal_sync() calls _run_sync()`
- c0018 ..> c0018: `kill_terminal_sync() calls kill_terminal()`
- c0018 ..> c0018: `read_terminal() calls _rpc()`
- c0018 ..> c0018: `read_terminal() calls verify_target()`
- c0018 ..> c0018: `read_terminal_sync() calls _run_sync()`
- c0018 ..> c0018: `read_terminal_sync() calls read_terminal()`
- c0018 ..> c0018: `remove_terminal() calls _rpc()`
- c0018 ..> c0018: `remove_terminal_sync() calls _run_sync()`
- c0018 ..> c0018: `remove_terminal_sync() calls remove_terminal()`
- c0018 ..> c0018: `run_terminal() calls _build_run_params()`
- c0018 ..> c0018: `run_terminal() calls _cleanup_failed_run()`
- c0018 ..> c0018: `run_terminal() calls _extract_core_id()`
- c0018 ..> c0018: `run_terminal() calls _rpc()`
- c0018 ..> c0018: `run_terminal() calls _validate_captured_target()`
- c0018 ..> c0018: `run_terminal() calls get_terminal()`
- c0018 ..> c0018: `run_terminal() calls server_status()`
- c0018 ..> c0018: `run_terminal_sync() calls _run_sync()`
- c0018 ..> c0018: `run_terminal_sync() calls run_terminal()`
- c0018 ..> c0018: `send_keys() calls _rpc()`
- c0018 ..> c0018: `send_keys() calls verify_target()`
- c0018 ..> c0018: `send_keys_sync() calls _run_sync()`
- c0018 ..> c0018: `send_keys_sync() calls send_keys()`
- c0018 ..> c0018: `send_text() calls _rpc()`
- c0018 ..> c0018: `send_text() calls verify_target()`
- c0018 ..> c0018: `send_text_sync() calls _run_sync()`
- c0018 ..> c0018: `send_text_sync() calls send_text()`
- c0018 ..> c0018: `server_status() calls _rpc()`
- c0018 ..> c0018: `server_status_sync() calls _run_sync()`
- c0018 ..> c0018: `subscribe_events() calls _close_connection()`
- c0018 ..> c0018: `subscribe_events() calls _decode_json_line()`
- c0018 ..> c0018: `subscribe_events() calls _eof_error()`
- c0018 ..> c0018: `subscribe_events() calls _open_connection()`
- c0018 ..> c0018: `subscribe_events() calls _open_subscription()`
- c0018 ..> c0018: `subscribe_events() calls _process_notification()`
- c0018 ..> c0018: `subscribe_events() calls _subscribe_params()`
- c0018 ..> c0018: `verify_target() calls _extract_core_id()`
- c0018 ..> c0018: `verify_target() calls _resolved_session()`
- c0018 ..> c0018: `verify_target() calls get_terminal()`
- c0018 ..> c0018: `verify_target() calls server_status()`
- c0018 ..> c0018: `verify_target_sync() calls _run_sync()`
- c0018 ..> c0018: `verify_target_sync() calls verify_target()`
- c0018 ..> c0019: `_build_run_params() constructs HerdrError`
- c0018 ..> c0019: `_decode_json_line() constructs HerdrError`
- c0018 ..> c0019: `_eof_error() constructs HerdrError`
- c0018 ..> c0019: `_match_rpc_reply() constructs HerdrError`
- c0018 ..> c0019: `_open_connection() constructs HerdrError`
- c0018 ..> c0019: `_open_subscription() constructs HerdrError`
- c0018 ..> c0019: `_resolve_executable() constructs HerdrError`
- c0018 ..> c0019: `_send_and_await() constructs HerdrError`
- c0018 ..> c0019: `_validate_captured_target() constructs HerdrError`
- c0018 ..> c0019: `get_terminal() constructs HerdrError`
- c0018 ..> c0019: `read_terminal() constructs HerdrError`
- c0018 ..> c0019: `run_terminal() constructs HerdrError`
- c0018 ..> c0019: `send_keys() constructs HerdrError`
- c0018 ..> c0019: `send_text() constructs HerdrError`
- c0018 ..> c0019: `server_status() constructs HerdrError`
- c0018 ..> c0019: `subscribe_events() constructs HerdrError`
- c0018 ..> c0019: `type in _eof_error`
- c0018 ..> c0019: `verify_target() constructs HerdrError`
- c0018 ..> c0020: `type in _validate_captured_target`
- c0018 ..> c0020: `type in capture_target`
- c0018 ..> c0020: `type in capture_target_sync`
- c0018 ..> c0020: `type in read_terminal`
- c0018 ..> c0020: `type in read_terminal_sync`
- c0018 ..> c0020: `type in run_terminal`
- c0018 ..> c0020: `type in run_terminal_sync`
- c0018 ..> c0020: `type in send_keys`
- c0018 ..> c0020: `type in send_keys_sync`
- c0018 ..> c0020: `type in send_text`
- c0018 ..> c0020: `type in send_text_sync`
- c0018 ..> c0020: `type in verify_target`
- c0018 ..> c0020: `type in verify_target_sync`
- c0018 --> c0021: `field _conn`
- c0018 ..> c0021: `_ensure_connection() calls is_usable()`
- c0018 ..> c0021: `_open_connection() constructs _ConnectProcess`
- c0018 ..> c0021: `type in _close_connection`
- c0018 ..> c0021: `type in _ensure_connection`
- c0018 ..> c0021: `type in _eof_error`
- c0018 ..> c0021: `type in _open_connection`
- c0018 ..> c0021: `type in _open_subscription`
- c0018 ..> c0021: `type in _send_and_await`
- c0018 ..> c0022: `_match_rpc_reply() constructs _RpcReplyError`
- c0018 ..> c0023: `_send_and_await() constructs _UnexpectedEof`
- c0018 ..> c0024: `_build_run_params() calls _require_nonempty_str()`
- c0018 ..> c0024: `_match_rpc_reply() calls _rpc_error_from_payload()`
- c0018 ..> c0024: `_open_subscription() calls _synthetic_finished_events()`
- c0018 ..> c0024: `_process_notification() calls _synthetic_finished_events()`
- c0018 ..> c0024: `_subscribe_params() calls _require_nonempty_str()`
- c0018 ..> c0024: `_validate_captured_target() calls validate_herdr_target()`
- c0018 ..> c0024: `capture_target() calls _require_nonempty_str()`
- c0018 ..> c0024: `get_terminal() calls _require_nonempty_str()`
- c0018 ..> c0024: `inspect_terminal() calls _require_nonempty_str()`
- c0018 ..> c0024: `kill_terminal() calls _require_nonempty_str()`
- c0018 ..> c0024: `remove_terminal() calls _require_nonempty_str()`
- c0018 ..> c0024: `send_text() calls _validate_send_text()`
- c0018 ..> c0128: `_open_connection() calls create_task()`
- c0018 ..> c0151: `_resolve_executable() calls executable_path()`
- c0019 --|> c0150: `inherits`
- c0020 ..> c0024: `__post_init__() calls _require_nonempty_str()`
- c0020 ..> c0024: `__post_init__() calls _require_positive_int()`
- c0022 ..> c0002: `__init__() calls __init__()`
- c0022 ..> c0019: `type in __init__`
- c0022 ..> c0024: `__init__() calls _require_nonempty_str()`
- c0023 ..> c0019: `type in __init__`
- c0024 ..> c0019: `_require_nonempty_str() constructs HerdrError`
- c0024 ..> c0019: `_require_positive_int() constructs HerdrError`
- c0024 ..> c0019: `_rpc_error_from_payload() constructs HerdrError`
- c0024 ..> c0019: `_validate_send_text() constructs HerdrError`
- c0024 ..> c0019: `foreman_labels() constructs HerdrError`
- c0024 ..> c0019: `type in _rpc_error_from_payload`
- c0024 ..> c0019: `validate_herdr_target() constructs HerdrError`
- c0024 ..> c0020: `type in validate_herdr_target`
- c0024 ..> c0020: `validate_herdr_target() constructs HerdrTarget`
- c0024 ..> c0024: `foreman_labels() calls _sanitize_workspace_name()`
- c0026 ..> c0002: `_append_event() calls close()`
- c0026 ..> c0002: `_emit_osc7501() calls close()`
- c0026 ..> c0002: `_lock_session_file() calls close()`
- c0026 ..> c0002: `_open_agy_pty() calls close()`
- c0026 ..> c0002: `_pump_agy_pty() calls wait()`
- c0026 ..> c0002: `_read_private_json() calls close()`
- c0026 ..> c0002: `_run_agy_pty() calls close()`
- c0026 ..> c0002: `_run_subprocess() calls wait()`
- c0026 ..> c0003: `_append_event() calls write()`
- c0026 ..> c0003: `_emit_osc7501() calls flush()`
- c0026 ..> c0003: `_emit_osc7501() calls write()`
- c0026 ..> c0003: `_write_all() calls write()`
- c0026 ..> c0003: `_write_pty_master() calls write()`
- c0026 ..> c0003: `_write_session_record() calls write()`
- c0026 ..> c0003: `herdr_role_launcher() calls write()`
- c0026 ..> c0018: `_inspect_previous_terminal() calls inspect_terminal_sync()`
- c0026 ..> c0018: `_inspect_previous_terminal() calls server_status_sync()`
- c0026 ..> c0018: `_inspect_previous_terminal() constructs HerdrClient`
- c0026 ..> c0018: `_probe_hc_terminal() calls inspect_terminal_sync()`
- c0026 ..> c0018: `_probe_hc_terminal() constructs HerdrClient`
- c0026 ..> c0025: `_load_role_dir() constructs RoleDefinition`
- c0026 ..> c0025: `type in _append_pi_isolation_flags`
- c0026 ..> c0025: `type in _apply_root_defaults`
- c0026 ..> c0025: `type in _build_antigravity_command`
- c0026 ..> c0025: `type in _build_claude_command`
- c0026 ..> c0025: `type in _build_codex_command`
- c0026 ..> c0025: `type in _build_opencode_command`
- c0026 ..> c0025: `type in _build_pi_command`
- c0026 ..> c0025: `type in _build_post_spawn_ready_callback`
- c0026 ..> c0025: `type in _enforce_pi_consent`
- c0026 ..> c0025: `type in _execute_role_command`
- c0026 ..> c0025: `type in _load_role_dir`
- c0026 ..> c0025: `type in _prepare_locked_session`
- c0026 ..> c0025: `type in _prepare_opencode_config`
- c0026 ..> c0025: `type in _prompt_with_skills`
- c0026 ..> c0025: `type in _resolve_launch_cwd`
- c0026 ..> c0025: `type in _role_guidance_text`
- c0026 ..> c0025: `type in _scoped_environment`
- c0026 ..> c0025: `type in _validate_resumed_session`
- c0026 ..> c0025: `type in _write_antigravity_skills`
- c0026 ..> c0025: `type in _write_initial_session_record`
- c0026 ..> c0026: `_agy_reply_from_transcript() calls _inspect_agy_entry()`
- c0026 ..> c0026: `_build_antigravity_command() calls _prompt_with_skills()`
- c0026 ..> c0026: `_build_antigravity_command() calls _role_guidance_text()`
- c0026 ..> c0026: `_build_antigravity_command() calls _write_antigravity_skills()`
- c0026 ..> c0026: `_build_claude_command() calls _local_path()`
- c0026 ..> c0026: `_build_claude_command() calls _role_guidance_text()`
- c0026 ..> c0026: `_build_codex_command() calls _role_guidance_text()`
- c0026 ..> c0026: `_build_opencode_command() calls _prepare_opencode_config()`
- c0026 ..> c0026: `_build_pi_command() calls _append_pi_isolation_flags()`
- c0026 ..> c0026: `_build_pi_command() calls _local_path()`
- c0026 ..> c0026: `_check_previous_terminal_liveness() calls _inspect_previous_terminal()`
- c0026 ..> c0026: `_check_previous_terminal_liveness() calls _is_live_matching_terminal()`
- c0026 ..> c0026: `_execute_role_command() calls _build_post_spawn_ready_callback()`
- c0026 ..> c0026: `_execute_role_command() calls _emit_osc7501()`
- c0026 ..> c0026: `_execute_role_command() calls _run_agy_pty()`
- c0026 ..> c0026: `_execute_role_command() calls _run_subprocess()`
- c0026 ..> c0026: `_execute_role_command() calls format_osc7501()`
- c0026 ..> c0026: `_find_named_role_dir() calls discover_roles()`
- c0026 ..> c0026: `_handle_antigravity_hook() calls _agy_reply_from_transcript()`
- c0026 ..> c0026: `_handle_antigravity_hook() calls _append_event()`
- c0026 ..> c0026: `_handle_antigravity_hook() calls _emit_osc7501()`
- c0026 ..> c0026: `_handle_antigravity_hook() calls _extract_agy_tool_name()`
- c0026 ..> c0026: `_handle_antigravity_hook() calls _update_native_session_id()`
- c0026 ..> c0026: `_handle_antigravity_hook() calls format_osc7501()`
- c0026 ..> c0026: `_handle_claude_hook() calls _append_event()`
- c0026 ..> c0026: `_handle_claude_hook() calls _emit_osc7501()`
- c0026 ..> c0026: `_handle_claude_hook() calls _handle_claude_notification()`
- c0026 ..> c0026: `_handle_claude_hook() calls _update_native_session_id()`
- c0026 ..> c0026: `_handle_claude_hook() calls format_osc7501()`
- c0026 ..> c0026: `_handle_claude_notification() calls _emit_osc7501()`
- c0026 ..> c0026: `_handle_claude_notification() calls format_osc7501()`
- c0026 ..> c0026: `_handle_codex_hook() calls _append_event()`
- c0026 ..> c0026: `_handle_codex_hook() calls _emit_osc7501()`
- c0026 ..> c0026: `_handle_codex_hook() calls _update_native_session_id()`
- c0026 ..> c0026: `_handle_codex_hook() calls format_osc7501()`
- c0026 ..> c0026: `_inspect_agy_entry() calls _read_agy_full_line()`
- c0026 ..> c0026: `_load_role_dir() calls _local_path()`
- c0026 ..> c0026: `_load_role_dir() calls _read_agent_json()`
- c0026 ..> c0026: `_load_role_dir() calls _resolve_agent_type()`
- c0026 ..> c0026: `_load_role_dir() calls _resolve_model_and_effort()`
- c0026 ..> c0026: `_load_role_dir() calls _resolve_role_skills()`
- c0026 ..> c0026: `_load_role_dir() calls _role_name_and_description()`
- c0026 ..> c0026: `_load_role_dir() calls _validate_loaded_role()`
- c0026 ..> c0026: `_load_role_dir() calls _validate_resources()`
- c0026 ..> c0026: `_lock_session_file() calls _sessions_directory()`
- c0026 ..> c0026: `_lookup_parent_terminal_policy() calls _probe_hc_terminal()`
- c0026 ..> c0026: `_lookup_parent_terminal_policy() calls _verify_parent_record()`
- c0026 ..> c0026: `_merge_saved_root_env() calls _read_private_json()`
- c0026 ..> c0026: `_merge_saved_root_env() calls _runtime_directory()`
- c0026 ..> c0026: `_open_agy_pty() calls _copy_winsize()`
- c0026 ..> c0026: `_prepare_locked_session() calls _lock_session_file()`
- c0026 ..> c0026: `_prepare_locked_session() calls _read_session_record()`
- c0026 ..> c0026: `_prepare_locked_session() calls _resolve_launch_cwd()`
- c0026 ..> c0026: `_prepare_locked_session() calls _validate_resumed_session()`
- c0026 ..> c0026: `_prepare_locked_session() calls _write_initial_session_record()`
- c0026 ..> c0026: `_prepare_opencode_config() calls _local_path()`
- c0026 ..> c0026: `_prompt_with_skills() calls _role_guidance_text()`
- c0026 ..> c0026: `_pump_agy_pty() calls _maybe_fire_pty_ready()`
- c0026 ..> c0026: `_pump_agy_pty() calls _pump_agy_pty_step()`
- c0026 ..> c0026: `_pump_agy_pty() calls _should_stop_pty()`
- c0026 ..> c0026: `_pump_agy_pty_step() calls _read_pty_master()`
- c0026 ..> c0026: `_pump_agy_pty_step() calls _read_pty_stdin()`
- c0026 ..> c0026: `_pump_agy_pty_step() calls _write_pty_master()`
- c0026 ..> c0026: `_read_pty_master() calls _write_all()`
- c0026 ..> c0026: `_read_pty_stdin() calls _emit_osc7501()`
- c0026 ..> c0026: `_read_pty_stdin() calls format_osc7501()`
- c0026 ..> c0026: `_read_session_record() calls _read_private_json()`
- c0026 ..> c0026: `_read_session_record() calls _session_record_path()`
- c0026 ..> c0026: `_record_terminal_policy() calls _safe_child_record_path()`
- c0026 ..> c0026: `_record_terminal_policy() calls _terminals_directory()`
- c0026 ..> c0026: `_record_terminal_policy() calls _write_session_record()`
- c0026 ..> c0026: `_resolve_current_depth() calls _lookup_parent_terminal_policy()`
- c0026 ..> c0026: `_resolve_current_depth() calls _parse_depth()`
- c0026 ..> c0026: `_resolve_delegation_depth() calls _parse_depth()`
- c0026 ..> c0026: `_resolve_delegation_depth() calls _resolve_current_depth()`
- c0026 ..> c0026: `_resolve_role_skills() calls _local_path()`
- c0026 ..> c0026: `_resolve_role_target() calls _find_named_role_dir()`
- c0026 ..> c0026: `_resolve_role_target() calls _find_path_role()`
- c0026 ..> c0026: `_resolve_role_target() calls _infer_workspace_from_role()`
- c0026 ..> c0026: `_resolve_root_context() calls _extract_hc_parent_id()`
- c0026 ..> c0026: `_resolve_root_context() calls _probe_hc_terminal()`
- c0026 ..> c0026: `_resolve_root_context() calls _read_private_json()`
- c0026 ..> c0026: `_resolve_root_context() calls _runtime_directory()`
- c0026 ..> c0026: `_role_name_and_description() calls _agents_md_description()`
- c0026 ..> c0026: `_run_agy_pty() calls _open_agy_pty()`
- c0026 ..> c0026: `_run_agy_pty() calls _pump_agy_pty()`
- c0026 ..> c0026: `_run_internal_hook() calls _handle_antigravity_hook()`
- c0026 ..> c0026: `_run_internal_hook() calls _handle_claude_hook()`
- c0026 ..> c0026: `_run_internal_hook() calls _handle_codex_hook()`
- c0026 ..> c0026: `_run_internal_hook() calls _parse_hook_payload()`
- c0026 ..> c0026: `_run_internal_hook() calls _resolve_osc_target()`
- c0026 ..> c0026: `_run_subprocess() calls _poll_startup_ready()`
- c0026 ..> c0026: `_save_root_env() calls _runtime_directory()`
- c0026 ..> c0026: `_save_root_env() calls _workspace_secret_names()`
- c0026 ..> c0026: `_save_root_env() calls _write_session_record()`
- c0026 ..> c0026: `_scoped_environment() calls _apply_root_defaults()`
- c0026 ..> c0026: `_scoped_environment() calls _prepend_runtime_bins()`
- c0026 ..> c0026: `_scoped_environment() calls _strip_hidden_secrets()`
- c0026 ..> c0026: `_scoped_environment() calls herdr_role_launcher()`
- c0026 ..> c0026: `_session_record_path() calls _sessions_directory()`
- c0026 ..> c0026: `_sessions_directory() calls _runtime_directory()`
- c0026 ..> c0026: `_strip_hidden_secrets() calls _workspace_secret_names()`
- c0026 ..> c0026: `_terminals_directory() calls _runtime_directory()`
- c0026 ..> c0026: `_update_native_session_id() calls _read_private_json()`
- c0026 ..> c0026: `_update_native_session_id() calls _write_session_record()`
- c0026 ..> c0026: `_validate_loaded_role() calls _validate_selector()`
- c0026 ..> c0026: `_validate_resumed_session() calls _check_previous_terminal_liveness()`
- c0026 ..> c0026: `_verify_parent_record() calls _probe_hc_terminal()`
- c0026 ..> c0026: `_verify_parent_record() calls _read_private_json()`
- c0026 ..> c0026: `_verify_parent_record() calls _safe_child_record_path()`
- c0026 ..> c0026: `_verify_parent_record() calls _terminals_directory()`
- c0026 ..> c0026: `_write_initial_session_record() calls _attach_hc_metadata()`
- c0026 ..> c0026: `_write_initial_session_record() calls _session_record_path()`
- c0026 ..> c0026: `_write_initial_session_record() calls _write_session_record()`
- c0026 ..> c0026: `discover_roles() calls _load_role_dir()`
- c0026 ..> c0026: `format_osc7501() calls _encode_b64()`
- c0026 ..> c0026: `format_osc7501() calls _normalize_app()`
- c0026 ..> c0026: `herdr_role_launcher() calls _runtime_directory()`
- c0026 ..> c0026: `launch_role() calls _enforce_pi_consent()`
- c0026 ..> c0026: `launch_role() calls _execute_role_command()`
- c0026 ..> c0026: `launch_role() calls _load_role_dir()`
- c0026 ..> c0026: `launch_role() calls _merge_saved_root_env()`
- c0026 ..> c0026: `launch_role() calls _prepare_locked_session()`
- c0026 ..> c0026: `launch_role() calls _record_terminal_policy()`
- c0026 ..> c0026: `launch_role() calls _resolve_delegation_depth()`
- c0026 ..> c0026: `launch_role() calls _resolve_osc_target()`
- c0026 ..> c0026: `launch_role() calls _resolve_role_target()`
- c0026 ..> c0026: `launch_role() calls _resolve_root_context()`
- c0026 ..> c0026: `launch_role() calls _save_root_env()`
- c0026 ..> c0026: `launch_role() calls _scoped_environment()`
- c0026 ..> c0026: `launch_role() calls _validate_selector()`
- c0026 ..> c0026: `main() calls _print_role_list()`
- c0026 ..> c0026: `main() calls _run_internal_hook()`
- c0026 ..> c0026: `main() calls discover_roles()`
- c0026 ..> c0026: `main() calls launch_role()`
- c0026 ..> c0031: `_maybe_fire_pty_ready() calls poll()`
- c0026 ..> c0031: `_poll_startup_ready() calls poll()`
- c0026 ..> c0031: `_should_stop_pty() calls poll()`
- c0026 ..> c0038: `_enforce_pi_consent() calls saved_pi_home()`
- c0026 ..> c0042: `_resolve_role_skills() calls selected_skill_files()`
- c0026 ..> c0071: `_read_private_json() calls load()`
- c0026 ..> c0073: `_read_pty_master() calls read()`
- c0026 ..> c0073: `_read_pty_stdin() calls read()`
- c0026 ..> c0073: `_run_internal_hook() calls read()`
- c0026 ..> c0075: `herdr_role_launcher() calls quote()`
- c0026 ..> c0077: `main() calls error()`
- c0026 ..> c0081: `_save_root_env() calls update()`
- c0026 ..> c0081: `_strip_hidden_secrets() calls update()`
- c0026 ..> c0091: `_write_pty_master() calls clear()`
- c0026 ..> c0150: `_agents_md_description() constructs FactoryError`
- c0026 ..> c0150: `_append_pi_isolation_flags() constructs FactoryError`
- c0026 ..> c0150: `_check_previous_terminal_liveness() constructs FactoryError`
- c0026 ..> c0150: `_enforce_pi_consent() constructs FactoryError`
- c0026 ..> c0150: `_find_named_role_dir() constructs FactoryError`
- c0026 ..> c0150: `_load_role_dir() constructs FactoryError`
- c0026 ..> c0150: `_local_path() constructs FactoryError`
- c0026 ..> c0150: `_lock_session_file() constructs FactoryError`
- c0026 ..> c0150: `_normalize_app() constructs FactoryError`
- c0026 ..> c0150: `_open_agy_pty() constructs FactoryError`
- c0026 ..> c0150: `_parse_depth() constructs FactoryError`
- c0026 ..> c0150: `_prepare_opencode_config() constructs FactoryError`
- c0026 ..> c0150: `_read_agent_json() constructs FactoryError`
- c0026 ..> c0150: `_resolve_current_depth() constructs FactoryError`
- c0026 ..> c0150: `_resolve_delegation_depth() constructs FactoryError`
- c0026 ..> c0150: `_resolve_launch_cwd() constructs FactoryError`
- c0026 ..> c0150: `_resolve_role_target() constructs FactoryError`
- c0026 ..> c0150: `_resolve_root_context() constructs FactoryError`
- c0026 ..> c0150: `_run_subprocess() constructs FactoryError`
- c0026 ..> c0150: `_runtime_directory() constructs FactoryError`
- c0026 ..> c0150: `_safe_child_record_path() constructs FactoryError`
- c0026 ..> c0150: `_session_record_path() constructs FactoryError`
- c0026 ..> c0150: `_validate_loaded_role() constructs FactoryError`
- c0026 ..> c0150: `_validate_resources() constructs FactoryError`
- c0026 ..> c0150: `_validate_resumed_session() constructs FactoryError`
- c0026 ..> c0150: `_validate_selector() constructs FactoryError`
- c0026 ..> c0150: `format_osc7501() constructs FactoryError`
- c0026 ..> c0150: `herdr_role_launcher() constructs FactoryError`
- c0026 ..> c0154: `_lock_session_file() calls check_real_path()`
- c0026 ..> c0154: `_read_private_json() calls check_real_path()`
- c0026 ..> c0154: `_runtime_directory() calls check_real_path()`
- c0026 ..> c0154: `_sessions_directory() calls check_real_path()`
- c0026 ..> c0154: `_terminals_directory() calls check_real_path()`
- c0026 ..> c0154: `_write_session_record() calls check_real_path()`
- c0026 ..> c0154: `launch_role() calls check_real_path()`
- c0026 ..> c0157: `_local_path() calls nonblank()`
- c0026 ..> c0157: `_resolve_agent_type() calls nonblank()`
- c0026 ..> c0157: `_resolve_model_and_effort() calls nonblank()`
- c0026 ..> c0157: `_role_name_and_description() calls nonblank()`
- c0026 ..> c0157: `_validate_selector() calls nonblank()`
- c0027 ..> c0002: `_terminate_group() calls close()`
- c0027 ..> c0002: `_terminate_group() calls wait()`
- c0027 ..> c0027: `_extract_claude_models() calls _extract_claude_model_values()`
- c0027 ..> c0027: `_parse_antigravity() calls _split_agy_effort()`
- c0027 ..> c0027: `_parse_claude_code() calls _extract_claude_models()`
- c0027 ..> c0027: `_run_discovery() calls _terminate_group()`
- c0027 ..> c0027: `list_native_models() calls _run_discovery()`
- c0027 ..> c0027: `main() calls list_native_models()`
- c0027 ..> c0150: `_extract_claude_model_values() constructs FactoryError`
- c0027 ..> c0150: `_extract_claude_models() constructs FactoryError`
- c0027 ..> c0150: `_parse_antigravity() constructs FactoryError`
- c0027 ..> c0150: `_parse_claude_code() constructs FactoryError`
- c0027 ..> c0150: `_parse_codex() constructs FactoryError`
- c0027 ..> c0150: `_parse_opencode() constructs FactoryError`
- c0027 ..> c0150: `_parse_pi() constructs FactoryError`
- c0027 ..> c0150: `_run_discovery() constructs FactoryError`
- c0027 ..> c0150: `list_native_models() constructs FactoryError`
- c0027 ..> c0159: `_run_discovery() calls check_watch_stop()`
- c0028 ..> c0012: `report() calls report_owner_status()`
- c0028 ..> c0012: `saved() calls read_state()`
- c0028 ..> c0012: `status() calls request()`
- c0028 ..> c0030: `start() calls start_herdr_owner()`
- c0028 ..> c0044: `type in __init__`
- c0028 ..> c0146: `type in __init__`
- c0029 ..> c0002: `_await_exit_confirmation() calls wait()`
- c0029 ..> c0002: `_cleanup() calls close()`
- c0029 ..> c0002: `_close_clients() calls close()`
- c0029 ..> c0002: `_complete_handover() calls close()`
- c0029 ..> c0002: `_spawn_foreman_target() calls wait()`
- c0029 ..> c0002: `control() calls close()`
- c0029 ..> c0002: `reap_watcher() calls wait()`
- c0029 ..> c0002: `relay() calls close()`
- c0029 ..> c0002: `run() calls close()`
- c0029 ..> c0002: `run() calls wait()`
- c0029 ..> c0002: `start_watcher() calls close()`
- c0029 ..> c0003: `_complete_handover() calls write()`
- c0029 ..> c0003: `control() calls write()`
- c0029 ..> c0003: `relay() calls write()`
- c0029 ..> c0003: `run() calls write()`
- c0029 ..> c0010: `relay() calls _watcher_request()`
- c0029 --> c0018: `field client`
- c0029 --> c0018: `field send_client`
- c0029 ..> c0018: `_check_confirmed_finished() calls get_terminal()`
- c0029 ..> c0018: `_check_confirmed_finished() calls server_status()`
- c0029 ..> c0018: `_confirm_foreman_stopped() calls remove_terminal()`
- c0029 ..> c0018: `_consume_subscribe_stream() calls subscribe_events()`
- c0029 ..> c0018: `_prepare_launch_resources() constructs HerdrClient`
- c0029 ..> c0018: `_recheck_after_stream_drop() calls verify_target()`
- c0029 ..> c0018: `_relay_request() calls send_text()`
- c0029 ..> c0018: `_spawn_foreman_target() calls run_terminal()`
- c0029 ..> c0018: `_verify_loop() calls verify_target()`
- c0029 ..> c0019: `type in _handle_verify_failure`
- c0029 ..> c0019: `type in _recheck_after_stream_drop`
- c0029 --> c0020: `field target`
- c0029 ..> c0020: `_launch_foreman() calls to_dict()`
- c0029 ..> c0020: `_spawn_foreman_target() calls to_dict()`
- c0029 ..> c0020: `type in _await_exit_confirmation`
- c0029 ..> c0020: `type in _check_confirmed_finished`
- c0029 ..> c0020: `type in _consume_subscribe_stream`
- c0029 ..> c0020: `type in _handle_verify_failure`
- c0029 ..> c0020: `type in _recheck_after_stream_drop`
- c0029 ..> c0020: `type in _spawn_foreman_target`
- c0029 ..> c0020: `type in _start_supervision`
- c0029 ..> c0020: `type in _subscribe_loop`
- c0029 ..> c0020: `type in _verify_loop`
- c0029 ..> c0020: `type in _watch_pidfd`
- c0029 ..> c0024: `_prepare_launch_resources() calls foreman_labels()`
- c0029 ..> c0029: `_await_exit_confirmation() calls _check_confirmed_finished()`
- c0029 ..> c0029: `_await_exit_confirmation() calls _confirm_foreman_stopped()`
- c0029 ..> c0029: `_cleanup() calls _close_clients()`
- c0029 ..> c0029: `_cleanup() calls _remove_control_socket()`
- c0029 ..> c0029: `_cleanup() calls _terminate_owned_foreman()`
- c0029 ..> c0029: `_cleanup() calls save()`
- c0029 ..> c0029: `_cleanup() calls stop_watcher()`
- c0029 ..> c0029: `_confirm_foreman_stopped() calls save()`
- c0029 ..> c0029: `_confirm_foreman_stopped() calls stop_watcher()`
- c0029 ..> c0029: `_consume_subscribe_stream() calls _check_confirmed_finished()`
- c0029 ..> c0029: `_consume_subscribe_stream() calls _confirm_foreman_stopped()`
- c0029 ..> c0029: `_consume_subscribe_stream() calls _recheck_after_stream_drop()`
- c0029 ..> c0029: `_handle_verify_failure() calls _check_confirmed_finished()`
- c0029 ..> c0029: `_handle_verify_failure() calls _confirm_foreman_stopped()`
- c0029 ..> c0029: `_handle_verify_failure() calls _latch_unknown()`
- c0029 ..> c0029: `_latch_unknown() calls save()`
- c0029 ..> c0029: `_latch_unknown() calls stop_watcher()`
- c0029 ..> c0029: `_launch_foreman() calls _prepare_launch_resources()`
- c0029 ..> c0029: `_launch_foreman() calls _spawn_foreman_target()`
- c0029 ..> c0029: `_launch_foreman() calls _start_supervision()`
- c0029 ..> c0029: `_launch_foreman() calls _wait_for_owner_ready()`
- c0029 ..> c0029: `_launch_foreman() calls save()`
- c0029 ..> c0029: `_poll_owner_ready_event() calls save()`
- c0029 ..> c0029: `_recheck_after_stream_drop() calls _check_confirmed_finished()`
- c0029 ..> c0029: `_recheck_after_stream_drop() calls _confirm_foreman_stopped()`
- c0029 ..> c0029: `_recheck_after_stream_drop() calls _latch_unknown()`
- c0029 ..> c0029: `_relay_request() calls save()`
- c0029 ..> c0029: `_spawn_foreman_target() calls save()`
- c0029 ..> c0029: `_start_supervision() calls _subscribe_loop()`
- c0029 ..> c0029: `_start_supervision() calls _verify_loop()`
- c0029 ..> c0029: `_start_supervision() calls _watch_pidfd()`
- c0029 ..> c0029: `_subscribe_loop() calls _consume_subscribe_stream()`
- c0029 ..> c0029: `_subscribe_loop() calls _recheck_after_stream_drop()`
- c0029 ..> c0029: `_verify_loop() calls _handle_verify_failure()`
- c0029 ..> c0029: `_wait_for_owner_ready() calls _poll_owner_ready_event()`
- c0029 ..> c0029: `_watch_pidfd() calls _await_exit_confirmation()`
- c0029 ..> c0029: `_watch_pidfd() calls _latch_unknown()`
- c0029 ..> c0029: `control() calls start_watcher()`
- c0029 ..> c0029: `control() calls stop_watcher()`
- c0029 ..> c0029: `reap_watcher() calls save()`
- c0029 ..> c0029: `relay() calls _relay_request()`
- c0029 ..> c0029: `run() calls _cleanup()`
- c0029 ..> c0029: `run() calls _complete_handover()`
- c0029 ..> c0029: `run() calls _launch_foreman()`
- c0029 ..> c0029: `run() calls save()`
- c0029 ..> c0029: `start_watcher() calls reap_watcher()`
- c0029 ..> c0029: `start_watcher() calls relay()`
- c0029 ..> c0029: `start_watcher() calls stop_watcher()`
- c0029 --> c0031: `field _tailer`
- c0029 ..> c0031: `_poll_owner_ready_event() calls poll()`
- c0029 ..> c0032: `_cleanup() calls remove_events_dir()`
- c0029 ..> c0032: `_close_clients() calls close_pidfd()`
- c0029 ..> c0032: `_launch_foreman() calls drain_and_truncate_log()`
- c0029 ..> c0032: `_launch_foreman() calls pin_herdr_pidfd()`
- c0029 ..> c0032: `_prepare_launch_resources() calls create_events_log()`
- c0029 ..> c0032: `_prepare_launch_resources() calls foreman_argv()`
- c0029 ..> c0032: `_prepare_launch_resources() calls send_rpc_timeout()`
- c0029 ..> c0032: `_relay_request() calls send_rpc_timeout()`
- c0029 ..> c0032: `_terminate_owned_foreman() calls cleanup_owned_target()`
- c0029 ..> c0032: `_terminate_owned_foreman() calls cleanup_terminal()`
- c0029 ..> c0032: `_verify_loop() calls drain_and_truncate_log()`
- c0029 ..> c0044: `__init__() constructs AgentShellLifecycleDeadlines`
- c0029 ..> c0044: `run() constructs AgentShellLifecycleDeadlines`
- c0029 ..> c0075: `_relay_request() calls quote()`
- c0029 ..> c0128: `_spawn_foreman_target() calls create_task()`
- c0029 ..> c0128: `_start_supervision() calls create_task()`
- c0029 ..> c0128: `run() calls create_task()`
- c0029 ..> c0128: `start_watcher() calls create_task()`
- c0029 ..> c0150: `_complete_handover() constructs FactoryError`
- c0029 ..> c0150: `_confirm_foreman_stopped() constructs FactoryError`
- c0029 ..> c0150: `_latch_unknown() constructs FactoryError`
- c0029 ..> c0150: `_prepare_launch_resources() constructs FactoryError`
- c0029 ..> c0150: `_relay_request() constructs FactoryError`
- c0029 ..> c0150: `_spawn_foreman_target() constructs FactoryError`
- c0029 ..> c0150: `_wait_for_owner_ready() constructs FactoryError`
- c0029 ..> c0150: `control() constructs FactoryError`
- c0029 ..> c0150: `reap_watcher() constructs FactoryError`
- c0029 ..> c0150: `run() constructs FactoryError`
- c0029 ..> c0150: `start_watcher() constructs FactoryError`
- c0029 ..> c0154: `save() calls replace_generated_json()`
- c0030 ..> c0002: `_reap_unadopted() calls wait()`
- c0030 ..> c0002: `entrypoint() calls close()`
- c0030 ..> c0002: `start_herdr_owner() calls close()`
- c0030 ..> c0007: `start_herdr_owner() calls runtime_directory()`
- c0030 ..> c0010: `entrypoint() calls _prepare_owner_startup()`
- c0030 ..> c0012: `start_herdr_owner() calls _reply()`
- c0030 ..> c0018: `start_herdr_owner() calls _resolve_executable()`
- c0030 ..> c0018: `start_herdr_owner() constructs HerdrClient`
- c0030 ..> c0029: `entrypoint() calls run()`
- c0030 ..> c0029: `main() calls run()`
- c0030 ..> c0029: `main() constructs HerdrOwnerDaemon`
- c0030 ..> c0030: `entrypoint() calls _report_startup_error()`
- c0030 ..> c0030: `entrypoint() calls main()`
- c0030 ..> c0030: `start_herdr_owner() calls _reap_unadopted()`
- c0030 ..> c0030: `start_herdr_owner() calls subprocess_popen_owner()`
- c0030 ..> c0044: `start_herdr_owner() constructs AgentShellLifecycleDeadlines`
- c0030 ..> c0044: `type in start_herdr_owner`
- c0030 ..> c0128: `main() calls create_task()`
- c0030 ..> c0138: `start_herdr_owner() calls spec()`
- c0030 ..> c0146: `type in start_herdr_owner`
- c0030 ..> c0150: `_reap_unadopted() constructs FactoryError`
- c0030 ..> c0150: `start_herdr_owner() constructs FactoryError`
- c0031 ..> c0002: `close() calls close()`
- c0031 ..> c0073: `poll() calls read()`
- c0032 ..> c0018: `_kill_and_remove_terminal() calls kill_terminal()`
- c0032 ..> c0018: `_kill_and_remove_terminal() calls remove_terminal()`
- c0032 ..> c0018: `cleanup_owned_target() calls get_terminal()`
- c0032 ..> c0018: `cleanup_owned_target() calls server_status()`
- c0032 ..> c0018: `pin_herdr_pidfd() calls verify_target()`
- c0032 ..> c0018: `type in _kill_and_remove_terminal`
- c0032 ..> c0018: `type in cleanup_owned_target`
- c0032 ..> c0018: `type in cleanup_terminal`
- c0032 ..> c0018: `type in pin_herdr_pidfd`
- c0032 ..> c0020: `type in _verify_owned_info`
- c0032 ..> c0020: `type in cleanup_owned_target`
- c0032 ..> c0020: `type in pin_herdr_pidfd`
- c0032 ..> c0026: `create_events_log() calls _runtime_directory()`
- c0032 ..> c0026: `foreman_argv() calls herdr_role_launcher()`
- c0032 ..> c0031: `close_pidfd() calls close()`
- c0032 ..> c0031: `create_events_log() calls close()`
- c0032 ..> c0031: `create_events_log() constructs EventLogTailer`
- c0032 ..> c0031: `drain_and_truncate_log() calls poll()`
- c0032 ..> c0031: `drain_and_truncate_log() calls truncate()`
- c0032 ..> c0031: `remove_events_dir() calls close()`
- c0032 ..> c0031: `type in create_events_log`
- c0032 ..> c0031: `type in drain_and_truncate_log`
- c0032 ..> c0031: `type in remove_events_dir`
- c0032 ..> c0032: `cleanup_owned_target() calls _kill_and_remove_terminal()`
- c0032 ..> c0032: `cleanup_owned_target() calls _verify_owned_info()`
- c0032 ..> c0032: `cleanup_terminal() calls _kill_and_remove_terminal()`
- c0032 ..> c0032: `foreman_argv() calls foreman_role_arg()`
- c0032 ..> c0032: `pin_herdr_pidfd() calls close_pidfd()`
- c0032 ..> c0032: `pin_herdr_pidfd() calls open_pidfd()`
- c0032 ..> c0032: `pin_herdr_pidfd() calls pidfd_exited()`
- c0032 ..> c0150: `_verify_owned_info() constructs FactoryError`
- c0032 ..> c0150: `cleanup_owned_target() constructs FactoryError`
- c0032 ..> c0150: `cleanup_terminal() constructs FactoryError`
- c0032 ..> c0150: `create_events_log() constructs FactoryError`
- c0032 ..> c0150: `pin_herdr_pidfd() constructs FactoryError`
- c0032 ..> c0154: `create_events_log() calls check_real_path()`
- c0033 ..> c0009: `_cleanup_after_failed_start() calls run()`
- c0033 ..> c0009: `_launch_terminal() calls run()`
- c0033 ..> c0009: `close() calls run()`
- c0033 ..> c0018: `_client() constructs HerdrClient`
- c0033 ..> c0018: `_is_confirmed_own_exit() calls get_terminal_sync()`
- c0033 ..> c0018: `_is_confirmed_own_exit() calls server_status_sync()`
- c0033 ..> c0018: `_maybe_verify_startup() calls verify_target_sync()`
- c0033 ..> c0018: `_verify_target_or_raise() calls verify_target_sync()`
- c0033 ..> c0018: `send() calls send_text_sync()`
- c0033 ..> c0018: `type in _client`
- c0033 ..> c0018: `type in _is_confirmed_own_exit`
- c0033 --> c0020: `field target`
- c0033 ..> c0020: `type in _is_confirmed_own_exit`
- c0033 ..> c0024: `start() calls foreman_labels()`
- c0033 --> c0031: `field _tailer`
- c0033 ..> c0031: `_poll_replies() calls poll()`
- c0033 ..> c0031: `_poll_until_ready() calls poll()`
- c0033 ..> c0031: `wait() calls is_drained()`
- c0033 ..> c0031: `wait() calls truncate()`
- c0033 ..> c0032: `_await_startup_ready() calls pidfd_exited()`
- c0033 ..> c0032: `_cleanup_after_failed_start() calls close_pidfd()`
- c0033 ..> c0032: `_cleanup_after_failed_start() calls remove_events_dir()`
- c0033 ..> c0032: `_launch_terminal() calls foreman_argv()`
- c0033 ..> c0032: `_sleep_or_watch_pidfd() calls pidfd_exited()`
- c0033 ..> c0032: `close() calls close_pidfd()`
- c0033 ..> c0032: `close() calls remove_events_dir()`
- c0033 ..> c0032: `send() calls pidfd_exited()`
- c0033 ..> c0032: `send() calls send_rpc_timeout()`
- c0033 ..> c0032: `start() calls create_events_log()`
- c0033 ..> c0032: `wait() calls pidfd_exited()`
- c0033 ..> c0033: `_await_startup_ready() calls _maybe_verify_startup()`
- c0033 ..> c0033: `_await_startup_ready() calls _poll_until_ready()`
- c0033 ..> c0033: `_await_startup_ready() calls _raise_startup_exited()`
- c0033 ..> c0033: `_await_startup_ready() calls _raise_startup_timeout()`
- c0033 ..> c0033: `_await_startup_ready() calls _sleep_or_watch_pidfd()`
- c0033 ..> c0033: `_launch_terminal() calls _warn()`
- c0033 ..> c0033: `_maybe_verify_during_wait() calls _verify_target_or_raise()`
- c0033 ..> c0033: `_maybe_verify_startup() calls _client()`
- c0033 ..> c0033: `_poll_replies() calls _consume_event()`
- c0033 ..> c0033: `_poll_until_ready() calls _consume_event()`
- c0033 ..> c0033: `_raise_startup_timeout() calls _cleanup_after_failed_start()`
- c0033 ..> c0033: `_verify_target_or_raise() calls _client()`
- c0033 ..> c0033: `_verify_target_or_raise() calls _is_confirmed_own_exit()`
- c0033 ..> c0033: `send() calls _client()`
- c0033 ..> c0033: `start() calls _await_startup_ready()`
- c0033 ..> c0033: `start() calls _cleanup_after_failed_start()`
- c0033 ..> c0033: `start() calls _launch_terminal()`
- c0033 ..> c0033: `wait() calls _maybe_verify_during_wait()`
- c0033 ..> c0033: `wait() calls _poll_replies()`
- c0033 ..> c0033: `wait() calls _sleep_or_watch_pidfd()`
- c0033 ..> c0033: `wait() calls _verify_target_or_raise()`
- c0033 ..> c0044: `__init__() constructs AgentShellLifecycleDeadlines`
- c0033 ..> c0044: `type in __init__`
- c0033 --> c0045: `field _received`
- c0033 ..> c0045: `_consume_event() constructs ForemanReply`
- c0033 ..> c0045: `type in wait`
- c0033 ..> c0054: `_raise_startup_exited() calls how_to_reach()`
- c0033 ..> c0054: `_raise_startup_timeout() calls how_to_reach()`
- c0033 ..> c0054: `send() calls how_to_reach()`
- c0033 ..> c0054: `startup_hint() calls how_to_reach()`
- c0033 ..> c0059: `type in __init__`
- c0033 ..> c0138: `_client() calls spec()`
- c0033 ..> c0138: `start() calls spec()`
- c0033 ..> c0146: `type in __init__`
- c0033 --> c0150: `field _startup_cleanup_error`
- c0033 ..> c0150: `_cleanup_after_failed_start() constructs FactoryError`
- c0033 ..> c0150: `_raise_startup_exited() constructs FactoryError`
- c0033 ..> c0150: `_raise_startup_timeout() constructs FactoryError`
- c0033 ..> c0150: `_verify_target_or_raise() constructs FactoryError`
- c0033 ..> c0150: `close() constructs FactoryError`
- c0033 ..> c0150: `send() constructs FactoryError`
- c0033 ..> c0150: `wait() constructs FactoryError`
- c0033 ..> c0159: `_await_startup_ready() calls check_watch_stop()`
- c0033 ..> c0159: `send() calls check_watch_stop()`
- c0033 ..> c0159: `start() calls check_watch_stop()`
- c0033 ..> c0159: `wait() calls check_watch_stop()`
- c0034 ..> c0034: `_dedupe_harnesses() calls _agent_file_harness()`
- c0034 ..> c0034: `_read_foreman_agent() calls _validate_agent()`
- c0034 ..> c0034: `_read_foreman_agent() calls _validate_resources()`
- c0034 ..> c0034: `_read_foreman_agent() calls read_definition()`
- c0034 ..> c0034: `_resolve_foreman_resources() calls _resolve_resource_path()`
- c0034 ..> c0034: `_resolve_resource_path() calls relative_path()`
- c0034 ..> c0034: `_validate_agent() calls _local_selection()`
- c0034 ..> c0034: `_validate_roster() calls _local_selection()`
- c0034 ..> c0034: `_validate_roster() calls relative_path()`
- c0034 ..> c0034: `configured_workspace_harnesses() calls _configured_foreman_ref()`
- c0034 ..> c0034: `configured_workspace_harnesses() calls _dedupe_harnesses()`
- c0034 ..> c0034: `foreman_launch() calls _read_foreman_agent()`
- c0034 ..> c0034: `foreman_launch() calls _resolve_foreman_resources()`
- c0034 ..> c0034: `foreman_launch() calls relative_path()`
- c0034 ..> c0034: `read_definition() calls _validate_agent()`
- c0034 ..> c0034: `read_definition() calls _validate_resources()`
- c0034 ..> c0034: `read_definition() calls _validate_roster()`
- c0034 ..> c0150: `_read_foreman_agent() constructs FactoryError`
- c0034 ..> c0150: `_resolve_foreman_resources() constructs FactoryError`
- c0034 ..> c0150: `_resolve_resource_path() constructs FactoryError`
- c0034 ..> c0150: `foreman_launch() constructs FactoryError`
- c0034 ..> c0150: `read_definition() constructs FactoryError`
- c0034 ..> c0157: `_local_selection() calls nonblank()`
- c0034 ..> c0157: `_resolve_resource_path() calls nonblank()`
- c0034 ..> c0157: `_validate_agent() calls nonblank()`
- c0034 ..> c0157: `relative_path() calls nonblank()`
- c0035 ..> c0003: `_protect_runtime() calls write()`
- c0035 ..> c0013: `_ensure_herdr_clis() calls absent()`
- c0035 ..> c0016: `_ensure_herdr_clis() constructs HarnessCliInstall`
- c0035 ..> c0027: `list_models() calls list_native_models()`
- c0035 ..> c0034: `selected_launch() calls foreman_launch()`
- c0035 ..> c0034: `uses_pi_profile() calls configured_workspace_harnesses()`
- c0035 ..> c0035: `_ensure_herdr_clis() calls _selected_role_harnesses()`
- c0035 ..> c0035: `_existing_pi_home() calls shared_profile()`
- c0035 ..> c0035: `_validate_claude_foreman_md() calls _read_guidance()`
- c0035 ..> c0035: `_validate_claude_foreman_plugin() calls _validate_claude_foreman_md()`
- c0035 ..> c0035: `_validate_herdr_foreman_files() calls _validate_claude_foreman_plugin()`
- c0035 ..> c0035: `_validate_herdr_role_catalogs() calls _validate_role_catalog()`
- c0035 ..> c0035: `_validate_role_catalog() calls list_models()`
- c0035 ..> c0035: `choose_shared_profile() calls require_pi_home()`
- c0035 ..> c0035: `choose_shared_profile() calls shared_profile()`
- c0035 ..> c0035: `list_models() calls _existing_pi_home()`
- c0035 ..> c0035: `list_models() calls require_pi_home()`
- c0035 ..> c0035: `list_models() calls shared_profile()`
- c0035 ..> c0035: `optional_shared_profile() calls shared_profile()`
- c0035 ..> c0035: `optional_shared_profile() calls uses_pi_profile()`
- c0035 ..> c0035: `prepare() calls _install_resources()`
- c0035 ..> c0035: `prepare() calls _protect_runtime()`
- c0035 ..> c0035: `prepare() calls save_profile_choice()`
- c0035 ..> c0035: `prepare() calls validate_guidance()`
- c0035 ..> c0035: `prepare_roles() calls _ensure_herdr_clis()`
- c0035 ..> c0035: `prepare_roles() calls _selected_role_harnesses()`
- c0035 ..> c0035: `prepare_roles() calls _validate_herdr_role_catalogs()`
- c0035 ..> c0035: `prepare_roles() calls list_models()`
- c0035 ..> c0035: `prepare_roles() calls prepare()`
- c0035 ..> c0035: `prepare_roles() calls require_pi_home()`
- c0035 ..> c0035: `prepare_roles() calls shared_profile()`
- c0035 ..> c0035: `prepare_roles() calls uses_pi_profile()`
- c0035 ..> c0035: `prepare_roles() calls validate_worker_models()`
- c0035 ..> c0035: `record_completion() calls selected_launch()`
- c0035 ..> c0035: `selected_launch() calls _resolve_required_foreman_skills()`
- c0035 ..> c0035: `selected_launch() calls _validate_herdr_foreman_files()`
- c0035 ..> c0035: `selected_launch() calls validate_setup()`
- c0035 ..> c0035: `uses_shared_profile() calls uses_pi_profile()`
- c0035 ..> c0035: `validate_guidance() calls _read_guidance()`
- c0035 ..> c0035: `validate_setup() calls optional_shared_profile()`
- c0035 ..> c0035: `validate_setup() calls require_pi_home()`
- c0035 ..> c0035: `validate_setup() calls validate_bundled_resources()`
- c0035 ..> c0035: `validate_setup() calls validate_guidance()`
- c0035 ..> c0035: `validate_worker_models() calls list_models()`
- c0035 ..> c0036: `prepare_roles() calls validate_depth()`
- c0035 ..> c0036: `prepare_roles() constructs CoordinatorProfiles`
- c0035 ..> c0036: `validate_setup() calls validate_depth()`
- c0035 ..> c0036: `validate_setup() constructs CoordinatorProfiles`
- c0035 ..> c0038: `shared_profile() calls saved_pi_home()`
- c0035 ..> c0040: `_install_resources() calls bundled_files()`
- c0035 ..> c0042: `selected_launch() calls selected_skill_files()`
- c0035 ..> c0046: `type in _ensure_herdr_clis`
- c0035 ..> c0046: `type in _selected_role_harnesses`
- c0035 ..> c0046: `type in _validate_herdr_role_catalogs`
- c0035 ..> c0046: `type in prepare_roles`
- c0035 ..> c0046: `type in validate_worker_models`
- c0035 ..> c0071: `choose_shared_profile() calls confirm()`
- c0035 ..> c0075: `require_pi_home() calls quote()`
- c0035 ..> c0112: `validate_setup() calls missing_tools()`
- c0035 ..> c0126: `list_models() calls role_environment()`
- c0035 ..> c0131: `type in __init__`
- c0035 ..> c0131: `type in _validate_herdr_role_catalogs`
- c0035 ..> c0131: `type in _validate_role_catalog`
- c0035 ..> c0131: `type in list_models`
- c0035 ..> c0131: `type in prepare_roles`
- c0035 ..> c0131: `type in record_completion`
- c0035 ..> c0131: `type in selected_launch`
- c0035 ..> c0131: `type in validate_setup`
- c0035 ..> c0131: `type in validate_worker_models`
- c0035 ..> c0150: `_ensure_herdr_clis() constructs FactoryError`
- c0035 ..> c0150: `_install_resources() constructs FactoryError`
- c0035 ..> c0150: `_read_guidance() constructs FactoryError`
- c0035 ..> c0150: `_resolve_required_foreman_skills() constructs FactoryError`
- c0035 ..> c0150: `_validate_claude_foreman_md() constructs FactoryError`
- c0035 ..> c0150: `_validate_claude_foreman_plugin() constructs FactoryError`
- c0035 ..> c0150: `_validate_herdr_foreman_files() constructs FactoryError`
- c0035 ..> c0150: `_validate_role_catalog() constructs FactoryError`
- c0035 ..> c0150: `choose_shared_profile() constructs FactoryError`
- c0035 ..> c0150: `list_models() constructs FactoryError`
- c0035 ..> c0150: `prepare_roles() constructs FactoryError`
- c0035 ..> c0150: `prepare_setup_guidance() constructs FactoryError`
- c0035 ..> c0150: `require_pi_home() constructs FactoryError`
- c0035 ..> c0150: `selected_launch() constructs FactoryError`
- c0035 ..> c0150: `validate_bundled_resources() constructs FactoryError`
- c0035 ..> c0150: `validate_completion() constructs FactoryError`
- c0035 ..> c0150: `validate_guidance() constructs FactoryError`
- c0035 ..> c0150: `validate_setup() constructs FactoryError`
- c0035 ..> c0150: `validate_worker_models() constructs FactoryError`
- c0035 ..> c0151: `require_pi_home() calls executable_path()`
- c0035 ..> c0154: `_install_resources() calls write_new()`
- c0035 ..> c0154: `_protect_runtime() calls write_new()`
- c0035 ..> c0154: `_validate_claude_foreman_md() calls check_real_path()`
- c0035 ..> c0154: `_validate_claude_foreman_plugin() calls check_real_path()`
- c0035 ..> c0154: `_validate_herdr_foreman_files() calls check_real_path()`
- c0035 ..> c0154: `_validate_role_catalog() calls check_real_path()`
- c0035 ..> c0154: `begin_setup() calls remove_generated()`
- c0035 ..> c0154: `prepare() calls write_new()`
- c0035 ..> c0154: `prepare_setup_guidance() calls write_new()`
- c0035 ..> c0154: `record_completion() calls replace_generated_json()`
- c0035 ..> c0154: `save_profile_choice() calls write_json()`
- c0035 ..> c0154: `validate_bundled_resources() calls check_real_path()`
- c0035 ..> c0154: `validate_completion() calls read_generated_json()`
- c0035 ..> c0156: `list_models() calls run_owned()`
- c0036 ..> c0035: `prepare() calls prepare()`
- c0036 ..> c0036: `prepare() calls _prepare_foreman_resources()`
- c0036 ..> c0036: `prepare() calls _resolve_owner_and_research_choices()`
- c0036 ..> c0036: `prepare() calls _write_agent()`
- c0036 ..> c0036: `prepare() calls _write_foreman_memory()`
- c0036 ..> c0036: `prepare() calls _write_herdr_skills()`
- c0036 ..> c0036: `prepare() calls _write_role_templates()`
- c0036 ..> c0036: `prepare() calls validate_guidance()`
- c0036 ..> c0037: `_prepare_foreman_resources() calls role_resources()`
- c0036 ..> c0037: `_prepare_foreman_resources() calls selected_resources()`
- c0036 ..> c0037: `_resolve_owner_and_research_choices() calls _inherited_effort()`
- c0036 ..> c0037: `prepare() calls role_resources()`
- c0036 ..> c0043: `__init__() constructs WorkerProfiles`
- c0036 ..> c0150: `_write_foreman_memory() constructs FactoryError`
- c0036 ..> c0150: `_write_role_templates() constructs FactoryError`
- c0036 ..> c0150: `validate_depth() constructs FactoryError`
- c0036 ..> c0150: `validate_guidance() constructs FactoryError`
- c0036 ..> c0154: `_prepare_foreman_resources() calls check_real_path()`
- c0036 ..> c0154: `_prepare_foreman_resources() calls write_json()`
- c0036 ..> c0154: `_prepare_foreman_resources() calls write_new()`
- c0036 ..> c0154: `_write_agent() calls write_definition()`
- c0036 ..> c0154: `_write_foreman_memory() calls read_generated_json()`
- c0036 ..> c0154: `_write_foreman_memory() calls write_json()`
- c0036 ..> c0154: `_write_herdr_skills() calls write_new()`
- c0036 ..> c0154: `_write_role_templates() calls check_skill_file()`
- c0036 ..> c0154: `_write_role_templates() calls write_new()`
- c0036 ..> c0154: `prepare() calls write_new()`
- c0037 ..> c0037: `role_resources() calls selected_resources()`
- c0038 ..> c0150: `saved_pi_home() constructs FactoryError`
- c0038 ..> c0154: `saved_pi_home() calls read_generated_json()`
- c0040 ..> c0003: `apply_update() calls write()`
- c0040 ..> c0039: `plan_update() constructs ResourceUpdate`
- c0040 ..> c0039: `type in _back_up`
- c0040 ..> c0039: `type in apply_update`
- c0040 ..> c0039: `type in plan_update`
- c0040 ..> c0040: `apply_update() calls _back_up()`
- c0040 ..> c0040: `bundled_files() calls _digest()`
- c0040 ..> c0040: `plan_update() calls _digest()`
- c0040 ..> c0040: `plan_update() calls bundled_files()`
- c0040 ..> c0073: `bundled_files() calls read()`
- c0040 ..> c0150: `bundled_files() constructs FactoryError`
- c0040 ..> c0150: `plan_update() constructs FactoryError`
- c0040 ..> c0154: `plan_update() calls check_real_path()`
- c0041 ..> c0038: `unready() calls saved_pi_home()`
- c0041 ..> c0041: `unready() calls ready()`
- c0041 ..> c0151: `absent() calls executable_path()`
- c0041 ..> c0151: `unready() calls executable_path()`
- c0041 ..> c0152: `install() calls install_locks()`
- c0041 ..> c0152: `install() calls no_installer()`
- c0041 ..> c0152: `install() calls require_manager()`
- c0041 ..> c0152: `install() calls run_install()`
- c0041 ..> c0152: `ready() calls install_environment()`
- c0041 ..> c0152: `ready() calls sync_fingerprint()`
- c0041 ..> c0156: `ready() calls run_owned()`
- c0042 ..> c0002: `_add_skill_file() calls close()`
- c0042 ..> c0042: `_walk_skill_directory() calls _add_skill_file()`
- c0042 ..> c0042: `selected_skill_files() calls _add_skill_file()`
- c0042 ..> c0042: `selected_skill_files() calls _walk_skill_directory()`
- c0042 ..> c0150: `_add_skill_file() constructs FactoryError`
- c0042 ..> c0150: `_walk_skill_directory() constructs FactoryError`
- c0042 ..> c0150: `selected_skill_files() constructs FactoryError`
- c0043 ..> c0046: `type in prepare`
- c0043 ..> c0081: `prepare() calls update()`
- c0043 ..> c0154: `prepare() calls check_skill_file()`
- c0043 ..> c0154: `prepare() calls write_definition()`
- c0043 ..> c0154: `prepare() calls write_new()`
- c0044 ..> c0157: `__post_init__() calls positive_duration()`
- c0047 ..> c0046: `type in _validate_foreman_memory`
- c0047 ..> c0046: `type in _validate_non_pi_owners`
- c0047 ..> c0046: `type in _validate_non_pi_research`
- c0047 ..> c0046: `type in _validate_single_worker`
- c0047 ..> c0046: `type in validate_initial_agents`
- c0047 ..> c0046: `type in validate_workers`
- c0047 ..> c0047: `_validate_non_pi_owners() calls _validate_foreman_memory()`
- c0047 ..> c0047: `_validate_non_pi_owners() calls _validate_native_selector()`
- c0047 ..> c0047: `_validate_non_pi_owners() calls _validate_non_pi_research()`
- c0047 ..> c0047: `_validate_non_pi_owners() calls _validate_role_effort()`
- c0047 ..> c0047: `_validate_non_pi_owners() calls validate_workers()`
- c0047 ..> c0047: `_validate_non_pi_research() calls _validate_native_selector()`
- c0047 ..> c0047: `_validate_non_pi_research() calls _validate_role_effort()`
- c0047 ..> c0047: `_validate_single_worker() calls _validate_native_selector()`
- c0047 ..> c0047: `_validate_single_worker() calls _validate_role_effort()`
- c0047 ..> c0047: `_validate_single_worker() calls validate_role_app()`
- c0047 ..> c0047: `validate_initial_agents() calls _validate_foreman_memory()`
- c0047 ..> c0047: `validate_initial_agents() calls _validate_non_pi_owners()`
- c0047 ..> c0047: `validate_initial_agents() calls validate_role_app()`
- c0047 ..> c0047: `validate_initial_agents() calls validate_workers()`
- c0047 ..> c0047: `validate_workers() calls _validate_single_worker()`
- c0047 ..> c0150: `_validate_foreman_memory() constructs FactoryError`
- c0047 ..> c0150: `_validate_native_selector() constructs FactoryError`
- c0047 ..> c0150: `_validate_non_pi_owners() constructs FactoryError`
- c0047 ..> c0150: `_validate_non_pi_research() constructs FactoryError`
- c0047 ..> c0150: `_validate_role_effort() constructs FactoryError`
- c0047 ..> c0150: `_validate_single_worker() constructs FactoryError`
- c0047 ..> c0150: `skill_paths() constructs FactoryError`
- c0047 ..> c0150: `validate_initial_agents() constructs FactoryError`
- c0047 ..> c0150: `validate_role_app() constructs FactoryError`
- c0047 ..> c0150: `validate_workers() constructs FactoryError`
- c0047 ..> c0157: `_validate_foreman_memory() calls nonblank()`
- c0047 ..> c0157: `_validate_native_selector() calls nonblank()`
- c0047 ..> c0157: `_validate_non_pi_owners() calls nonblank()`
- c0047 ..> c0157: `_validate_non_pi_research() calls nonblank()`
- c0047 ..> c0157: `_validate_single_worker() calls nonblank()`
- c0047 ..> c0157: `skill_paths() calls nonblank()`
- c0047 ..> c0157: `validate_initial_agents() calls nonblank()`
- c0047 ..> c0157: `validate_workers() calls nonblank()`
- c0048 ..> c0046: `type in prepare_roles`
- c0048 ..> c0131: `type in list_models`
- c0048 ..> c0131: `type in prepare_roles`
- c0048 ..> c0131: `type in record_completion`
- c0048 ..> c0131: `type in selected_launch`
- c0049 ..> c0045: `type in wait`
- c0051 ..> c0002: `_end() calls wait()`
- c0051 ..> c0002: `_pump() calls send()`
- c0051 ..> c0051: `_end() calls close()`
- c0051 ..> c0051: `_lost() calls _end()`
- c0051 ..> c0051: `_pump() calls _end()`
- c0051 ..> c0051: `_pump() calls _lost()`
- c0051 ..> c0051: `_pump() calls _read()`
- c0051 ..> c0051: `_send() calls _pump()`
- c0051 ..> c0051: `close() calls _end()`
- c0051 ..> c0051: `close() calls _read()`
- c0051 ..> c0051: `close() calls _send()`
- c0051 ..> c0051: `mark() calls _send()`
- c0051 ..> c0051: `online() calls _send()`
- c0051 ..> c0051: `post() calls _send()`
- c0051 ..> c0051: `receive() calls _pump()`
- c0051 ..> c0051: `start() calls _send()`
- c0051 ..> c0051: `start() calls close()`
- c0051 --> c0055: `field inbox`
- c0051 ..> c0055: `_read() constructs ChatMessage`
- c0051 ..> c0055: `type in receive`
- c0051 ..> c0056: `type in mark`
- c0051 ..> c0057: `type in __init__`
- c0051 ..> c0069: `_end() calls warn()`
- c0051 ..> c0069: `_lost() calls warn()`
- c0051 ..> c0069: `_pump() calls warn()`
- c0051 ..> c0069: `_read() calls warn()`
- c0051 ..> c0069: `start() calls warn()`
- c0051 ..> c0149: `start() calls find_secret()`
- c0052 ..> c0002: `__init__() calls __init__()`
- c0052 ..> c0002: `connect() calls close()`
- c0052 ..> c0002: `connect() calls start()`
- c0052 ..> c0002: `post() calls wait()`
- c0052 ..> c0002: `run() calls close()`
- c0052 ..> c0002: `run() calls wait()`
- c0052 ..> c0002: `send() calls send()`
- c0052 ..> c0003: `tell() calls write()`
- c0052 ..> c0052: `connect() calls problem()`
- c0052 ..> c0052: `connected() calls tell()`
- c0052 ..> c0052: `count_missed() calls addressed()`
- c0052 ..> c0052: `count_missed() calls problem()`
- c0052 ..> c0052: `count_missed() calls send()`
- c0052 ..> c0052: `listen() calls problem()`
- c0052 ..> c0052: `listen() calls stop()`
- c0052 ..> c0052: `post() calls count_missed()`
- c0052 ..> c0052: `post() calls problem()`
- c0052 ..> c0052: `problem() calls tell()`
- c0052 ..> c0052: `received() calls addressed()`
- c0052 ..> c0052: `received() calls tell()`
- c0052 ..> c0052: `run() calls connect()`
- c0052 ..> c0052: `run() calls listen()`
- c0052 ..> c0052: `run() calls post()`
- c0052 ..> c0052: `run() calls stop()`
- c0052 ..> c0053: `connect() calls client_type()`
- c0052 ..> c0053: `connect() calls intents()`
- c0052 ..> c0053: `send() calls split_reply()`
- c0052 ..> c0091: `stop() calls clear()`
- c0052 ..> c0128: `run() calls create_task()`
- c0053 ..> c0002: `serve() calls close()`
- c0053 ..> c0003: `serve() calls write()`
- c0053 ..> c0052: `main() calls run()`
- c0053 ..> c0052: `serve() calls run()`
- c0053 ..> c0052: `serve() constructs Relay`
- c0053 ..> c0053: `main() calls serve()`
- c0054 ..> c0138: `how_to_reach() calls how_to_attach()`
- c0054 ..> c0138: `open() calls enter()`
- c0054 ..> c0146: `type in __init__`
- c0058 ..> c0057: `discord_from_mapping() constructs DiscordSettings`
- c0058 ..> c0057: `type in discord_from_mapping`
- c0058 ..> c0057: `type in secret_names`
- c0058 ..> c0150: `discord_from_mapping() constructs FactoryError`
- c0060 ..> c0055: `type in receive`
- c0060 ..> c0056: `type in mark`
- c0061 ..> c0007: `prepare_foreman_launch() calls factory_launcher()`
- c0061 ..> c0011: `build_owner() constructs AgentShellOwner`
- c0061 ..> c0011: `type in build_owner`
- c0061 ..> c0013: `build_tools() constructs AgentShellRuntimeInstall`
- c0061 ..> c0014: `build_watcher() constructs AgentShellTerminal`
- c0061 ..> c0016: `build_tools() constructs HarnessCliInstall`
- c0061 ..> c0017: `build_tools() calls required_harness_executables()`
- c0061 ..> c0026: `prepare_foreman_launch() calls herdr_role_launcher()`
- c0061 ..> c0028: `build_owner() constructs HerdrForemanOwner`
- c0061 ..> c0028: `type in build_owner`
- c0061 ..> c0033: `build_watcher() constructs HerdrForemanTerminal`
- c0061 ..> c0034: `build_tools() calls configured_workspace_harnesses()`
- c0061 ..> c0035: `build_team() constructs PiAgentTeam`
- c0061 ..> c0035: `build_watcher() calls managed_memory_notice()`
- c0061 ..> c0035: `prepare_foreman_launch() calls optional_shared_profile()`
- c0061 ..> c0035: `prepare_foreman_launch() calls selected_launch()`
- c0061 ..> c0035: `prepare_foreman_launch() calls validate_completion()`
- c0061 ..> c0035: `type in build_team`
- c0061 ..> c0041: `build_tools() constructs PiInstall`
- c0061 ..> c0051: `build_chat() constructs DiscordLink`
- c0061 ..> c0051: `type in build_chat`
- c0061 ..> c0054: `build_channel() constructs TerminalChannel`
- c0061 ..> c0054: `type in build_channel`
- c0061 ..> c0058: `build_team() calls secret_names()`
- c0061 ..> c0058: `prepare_foreman_launch() calls secret_names()`
- c0061 ..> c0061: `build_channel() calls build_host()`
- c0061 ..> c0061: `build_host() calls select_runtime()`
- c0061 ..> c0061: `build_initialiser() calls build_team()`
- c0061 ..> c0061: `build_owner() calls build_host()`
- c0061 ..> c0061: `build_owner() calls select_runtime()`
- c0061 ..> c0061: `build_start_foreman() calls build_channel()`
- c0061 ..> c0061: `build_start_foreman() calls build_owner()`
- c0061 ..> c0061: `build_start_foreman() calls loaded_runtime()`
- c0061 ..> c0061: `build_team() calls build_tools()`
- c0061 ..> c0061: `build_team() calls select_runtime()`
- c0061 ..> c0061: `build_tools() calls select_runtime()`
- c0061 ..> c0061: `build_watch_status() calls build_owner()`
- c0061 ..> c0061: `build_watch_status() calls build_team()`
- c0061 ..> c0061: `build_watch_status() calls loaded_runtime()`
- c0061 ..> c0061: `build_watcher() calls build_channel()`
- c0061 ..> c0061: `build_watcher() calls build_chat()`
- c0061 ..> c0061: `build_watcher() calls build_host()`
- c0061 ..> c0061: `build_watcher() calls prepare_foreman_launch()`
- c0061 ..> c0061: `build_watcher() calls select_runtime()`
- c0061 ..> c0061: `build_watcher() calls select_ticketing()`
- c0061 ..> c0061: `loaded_runtime() calls select_runtime()`
- c0061 ..> c0061: `prepare_foreman_launch() calls build_team()`
- c0061 ..> c0061: `prepare_foreman_launch() calls select_runtime()`
- c0061 ..> c0062: `build_initialiser() constructs DeadlinePolicy`
- c0061 ..> c0062: `build_owner() constructs DeadlinePolicy`
- c0061 ..> c0062: `build_start_foreman() constructs DeadlinePolicy`
- c0061 ..> c0062: `build_watch_status() constructs DeadlinePolicy`
- c0061 ..> c0062: `build_watcher() constructs DeadlinePolicy`
- c0061 ..> c0062: `type in build_initialiser`
- c0061 ..> c0062: `type in build_owner`
- c0061 ..> c0062: `type in build_start_foreman`
- c0061 ..> c0062: `type in build_watch_status`
- c0061 ..> c0062: `type in build_watcher`
- c0061 ..> c0069: `build_watcher() calls warn()`
- c0061 ..> c0071: `build_watcher() constructs FileCleanupReceipts`
- c0061 ..> c0074: `build_initialiser() constructs TomlConfigurationStore`
- c0061 ..> c0074: `build_watch_status() constructs TomlConfigurationStore`
- c0061 ..> c0076: `build_start_foreman() constructs WorkspaceWatchLease`
- c0061 ..> c0080: `build_watcher() constructs ObservedTerminal`
- c0061 ..> c0083: `type in build_chat`
- c0061 ..> c0083: `type in build_watcher`
- c0061 ..> c0083: `type in prepare_foreman_launch`
- c0061 ..> c0083: `type in select_ticketing`
- c0061 ..> c0104: `build_watcher() constructs CleanupCompleted`
- c0061 ..> c0111: `build_initialiser() constructs InitialiseFactory`
- c0061 ..> c0111: `type in build_initialiser`
- c0061 ..> c0112: `build_team() calls missing_tools()`
- c0061 ..> c0113: `build_watcher() constructs ScaffoldIssue`
- c0061 ..> c0115: `build_start_foreman() constructs StartForeman`
- c0061 ..> c0115: `type in build_start_foreman`
- c0061 ..> c0117: `build_watcher() constructs WatchFactory`
- c0061 ..> c0117: `type in build_watcher`
- c0061 ..> c0120: `build_watch_status() constructs WatchStatus`
- c0061 ..> c0120: `type in build_watch_status`
- c0061 ..> c0121: `build_initialiser() constructs GitHubForge`
- c0061 ..> c0121: `build_watcher() constructs GitHubForge`
- c0061 ..> c0126: `prepare_foreman_launch() calls role_environment()`
- c0061 ..> c0127: `build_tools() constructs ForgetfulInstall`
- c0061 ..> c0128: `build_watcher() constructs ForgetfulPlanStore`
- c0061 ..> c0130: `build_initialiser() constructs ForgetfulSetup`
- c0061 ..> c0131: `type in build_tools`
- c0061 ..> c0138: `build_host() constructs HerdrHost`
- c0061 ..> c0144: `type in build_channel`
- c0061 ..> c0144: `type in build_host`
- c0061 ..> c0144: `type in build_initialiser`
- c0061 ..> c0144: `type in build_owner`
- c0061 ..> c0144: `type in build_start_foreman`
- c0061 ..> c0144: `type in build_team`
- c0061 ..> c0144: `type in build_tools`
- c0061 ..> c0144: `type in build_watch_status`
- c0061 ..> c0144: `type in loaded_runtime`
- c0061 ..> c0144: `type in select_runtime`
- c0061 ..> c0145: `loaded_runtime() calls runtime_from_mapping()`
- c0061 ..> c0146: `type in build_host`
- c0061 ..> c0150: `build_watcher() constructs FactoryError`
- c0061 ..> c0150: `loaded_runtime() constructs FactoryError`
- c0061 ..> c0150: `prepare_foreman_launch() constructs FactoryError`
- c0061 ..> c0150: `select_runtime() constructs FactoryError`
- c0061 ..> c0150: `select_ticketing() constructs FactoryError`
- c0061 ..> c0160: `build_initialiser() constructs GitHubTicketing`
- c0061 ..> c0160: `build_watcher() calls check_ready()`
- c0061 ..> c0160: `select_ticketing() calls validate_source()`
- c0061 ..> c0166: `type in select_ticketing`
- c0061 ..> c0167: `build_initialiser() constructs GitRepositories`
- c0061 ..> c0167: `build_watcher() constructs GitRepositories`
- c0061 ..> c0169: `build_watcher() constructs GitWorktrees`
- c0062 --> c0044: `field agentshell`
- c0062 ..> c0157: `__post_init__() calls positive_duration()`
- c0063 ..> c0002: `export_herdr_mod() calls close()`
- c0063 ..> c0003: `_write_atomic() calls flush()`
- c0063 ..> c0003: `_write_atomic() calls write()`
- c0063 ..> c0063: `export_herdr_mod() calls _ensure_safe_target_dir()`
- c0063 ..> c0063: `export_herdr_mod() calls _read_bundled_mod_files()`
- c0063 ..> c0063: `export_herdr_mod() calls _read_existing_file()`
- c0063 ..> c0063: `export_herdr_mod() calls _write_atomic()`
- c0063 ..> c0063: `main() calls _build_parser()`
- c0063 ..> c0063: `main() calls run_herdr_mod_command()`
- c0063 ..> c0063: `run_herdr_mod_command() calls export_herdr_mod()`
- c0063 ..> c0073: `_read_existing_file() calls read()`
- c0063 ..> c0150: `_ensure_safe_target_dir() constructs FactoryError`
- c0063 ..> c0150: `_read_bundled_mod_files() constructs FactoryError`
- c0063 ..> c0150: `_read_existing_file() constructs FactoryError`
- c0063 ..> c0150: `export_herdr_mod() constructs FactoryError`
- c0063 ..> c0153: `main() calls printable()`
- c0063 ..> c0154: `_ensure_safe_target_dir() calls check_real_path()`
- c0063 ..> c0154: `export_herdr_mod() calls check_real_path()`
- c0063 ..> c0155: `_read_bundled_mod_files() calls resource_root()`
- c0064 --> c0083: `field config`
- c0064 --> c0131: `field connection`
- c0065 ..> c0035: `ensure_pi_profile() calls choose_shared_profile()`
- c0065 ..> c0064: `type in ensure_harness`
- c0065 ..> c0064: `type in ensure_pi_prepared`
- c0065 ..> c0065: `ensure_harness() calls ensure_pi_prepared()`
- c0065 ..> c0065: `ensure_harness() calls record()`
- c0065 ..> c0065: `ensure_pi_prepared() calls ensure_pi_profile()`
- c0065 ..> c0066: `ensure_pi_prepared() calls _prepare_foreman()`
- c0065 ..> c0066: `ensure_pi_profile() calls _confirm_pi_home()`
- c0065 ..> c0111: `type in __init__`
- c0066 ..> c0002: `_watch_locked() calls close()`
- c0066 ..> c0002: `_watch_locked() constructs BorrowedForemanTerminal`
- c0066 ..> c0009: `_foreman() calls run()`
- c0066 ..> c0009: `_watch_locked() calls run()`
- c0066 ..> c0011: `_watch_status() calls report()`
- c0066 ..> c0012: `_change_managed_watch() calls request()`
- c0066 ..> c0012: `_finish_existing_setup() calls read_state()`
- c0066 ..> c0012: `_initialise() calls request()`
- c0066 ..> c0012: `_initialise_locked() calls read_state()`
- c0066 ..> c0012: `_launch_setup_foreman() calls start_owner()`
- c0066 ..> c0012: `_offer_factory_launch() calls read_state()`
- c0066 ..> c0012: `_watch_locked() calls read_state()`
- c0066 ..> c0013: `_discover_worker_models() calls absent()`
- c0066 ..> c0016: `_discover_worker_models() constructs HarnessCliInstall`
- c0066 ..> c0030: `_launch_setup_foreman() calls start_herdr_owner()`
- c0066 ..> c0035: `_complete_setup() calls managed_memory_notice()`
- c0066 ..> c0035: `_complete_setup() calls record_completion()`
- c0066 ..> c0035: `_discover_worker_models() calls list_models()`
- c0066 ..> c0035: `_finish_existing_setup() calls choose_shared_profile()`
- c0066 ..> c0035: `_finish_existing_setup() calls save_profile_choice()`
- c0066 ..> c0035: `_finish_existing_setup() calls selected_launch()`
- c0066 ..> c0035: `_finish_existing_setup() calls uses_shared_profile()`
- c0066 ..> c0035: `_launch_setup_foreman() calls prepare_setup_guidance()`
- c0066 ..> c0035: `_select_model() calls list_models()`
- c0066 ..> c0035: `_start_initial_setup() calls begin_setup()`
- c0066 ..> c0035: `_validate_initial_model() calls prepare_roles()`
- c0066 ..> c0046: `_configure_new_factory() constructs InitialAgentChoices`
- c0066 ..> c0046: `type in _choices_harnesses`
- c0066 ..> c0046: `type in _configure_new_factory`
- c0066 ..> c0046: `type in _foreman_memory_choices`
- c0066 ..> c0046: `type in _owner_choices`
- c0066 ..> c0046: `type in _prompt_coordinator_choices`
- c0066 ..> c0046: `type in _prompt_herdr_coordinators`
- c0066 ..> c0046: `type in _prompt_herdr_owner`
- c0066 ..> c0046: `type in _prompt_herdr_research`
- c0066 ..> c0046: `type in _research_choices`
- c0066 ..> c0046: `type in _validate_initial_model`
- c0066 ..> c0046: `type in _worker_choices`
- c0066 ..> c0047: `_start_initial_setup() calls validate_initial_agents()`
- c0066 ..> c0061: `_foreman() calls build_start_foreman()`
- c0066 ..> c0061: `_initialise() calls build_channel()`
- c0066 ..> c0061: `_initialise() calls loaded_runtime()`
- c0066 ..> c0061: `_initialise_locked() calls build_initialiser()`
- c0066 ..> c0061: `_launch_setup_foreman() calls build_host()`
- c0066 ..> c0061: `_launch_setup_foreman() calls prepare_foreman_launch()`
- c0066 ..> c0061: `_watch_locked() calls build_watcher()`
- c0066 ..> c0061: `_watch_status() calls build_watch_status()`
- c0066 ..> c0062: `main() constructs DeadlinePolicy`
- c0066 ..> c0062: `type in _finalize_initial_setup`
- c0066 ..> c0062: `type in _finish_existing_setup`
- c0066 ..> c0062: `type in _foreman`
- c0066 ..> c0062: `type in _initialise`
- c0066 ..> c0062: `type in _initialise_locked`
- c0066 ..> c0062: `type in _start_initial_setup`
- c0066 ..> c0062: `type in _watch`
- c0066 ..> c0062: `type in _watch_locked`
- c0066 ..> c0062: `type in _watch_status`
- c0066 ..> c0062: `type in main`
- c0066 ..> c0063: `main() calls run_herdr_mod_command()`
- c0066 ..> c0064: `_start_initial_setup() constructs _InitialSetupState`
- c0066 ..> c0064: `type in _discover_worker_models`
- c0066 ..> c0064: `type in _validate_initial_model`
- c0066 ..> c0065: `_discover_worker_models() calls ensure_harness()`
- c0066 ..> c0065: `_start_initial_setup() calls ensure_harness()`
- c0066 ..> c0065: `_start_initial_setup() calls ensure_pi_prepared()`
- c0066 ..> c0065: `_start_initial_setup() calls ensure_pi_profile()`
- c0066 ..> c0065: `_start_initial_setup() calls record()`
- c0066 ..> c0065: `_start_initial_setup() constructs _PiSetupTracker`
- c0066 ..> c0066: `_choose_initial_foreman_harness() calls _select_numbered()`
- c0066 ..> c0066: `_complete_setup() calls _managed_rest_mapping_available()`
- c0066 ..> c0066: `_configure_new_factory() calls _confirm_discovered_repositories()`
- c0066 ..> c0066: `_configure_new_factory() calls _foreman_model_cwd()`
- c0066 ..> c0066: `_configure_new_factory() calls _prepare_foreman()`
- c0066 ..> c0066: `_configure_new_factory() calls _select_foreman_effort()`
- c0066 ..> c0066: `_configure_new_factory() calls _select_model()`
- c0066 ..> c0066: `_confirm_discovered_repositories() calls select_repositories()`
- c0066 ..> c0066: `_connection() calls _check_existing_connection()`
- c0066 ..> c0066: `_discover_worker_models() calls _prepare_foreman()`
- c0066 ..> c0066: `_finalize_initial_setup() calls _complete_setup()`
- c0066 ..> c0066: `_finalize_initial_setup() calls _launch_setup_foreman()`
- c0066 ..> c0066: `_finish_existing_setup() calls _complete_setup()`
- c0066 ..> c0066: `_finish_existing_setup() calls _confirm_pi_home()`
- c0066 ..> c0066: `_finish_existing_setup() calls _connection()`
- c0066 ..> c0066: `_finish_existing_setup() calls _launch_setup_foreman()`
- c0066 ..> c0066: `_foreman_memory_choices() calls _prompt_foreman_memory_enabled()`
- c0066 ..> c0066: `_foreman_memory_choices() calls _select_numbered()`
- c0066 ..> c0066: `_foreman_memory_choices() calls _validate_server_memory_target()`
- c0066 ..> c0066: `_initialise() calls _initialise_locked()`
- c0066 ..> c0066: `_initialise() calls _offer_factory_launch()`
- c0066 ..> c0066: `_initialise_locked() calls _finish_existing_setup()`
- c0066 ..> c0066: `_initialise_locked() calls _selected_runtime()`
- c0066 ..> c0066: `_initialise_locked() calls _start_initial_setup()`
- c0066 ..> c0066: `_initialise_locked() calls _validate_setup_owner()`
- c0066 ..> c0066: `_prompt_coordinator_choices() calls _prompt_herdr_coordinators()`
- c0066 ..> c0066: `_prompt_coordinator_choices() calls _select_numbered()`
- c0066 ..> c0066: `_prompt_foreman_memory_enabled() calls _select_numbered()`
- c0066 ..> c0066: `_prompt_herdr_coordinators() calls _prompt_herdr_owner()`
- c0066 ..> c0066: `_prompt_herdr_coordinators() calls _prompt_herdr_research()`
- c0066 ..> c0066: `_prompt_herdr_owner() calls _select_numbered()`
- c0066 ..> c0066: `_prompt_herdr_owner() calls _select_role_effort()`
- c0066 ..> c0066: `_prompt_herdr_research() calls _select_numbered()`
- c0066 ..> c0066: `_prompt_herdr_research() calls _select_role_effort()`
- c0066 ..> c0066: `_prompt_worker() calls _select_numbered()`
- c0066 ..> c0066: `_prompt_workers() calls _prompt_worker()`
- c0066 ..> c0066: `_select_foreman_effort() calls _select_role_effort()`
- c0066 ..> c0066: `_select_model() calls _print_models()`
- c0066 ..> c0066: `_select_model() calls _select_numbered()`
- c0066 ..> c0066: `_select_project() calls _listed_project_id()`
- c0066 ..> c0066: `_select_role_effort() calls _select_numbered()`
- c0066 ..> c0066: `_select_setup_route() calls _select_numbered()`
- c0066 ..> c0066: `_start_initial_setup() calls _choices_harnesses()`
- c0066 ..> c0066: `_start_initial_setup() calls _choose_initial_foreman_harness()`
- c0066 ..> c0066: `_start_initial_setup() calls _configure_new_factory()`
- c0066 ..> c0066: `_start_initial_setup() calls _connection()`
- c0066 ..> c0066: `_start_initial_setup() calls _finalize_initial_setup()`
- c0066 ..> c0066: `_start_initial_setup() calls _foreman_memory_choices()`
- c0066 ..> c0066: `_start_initial_setup() calls _owner_choices()`
- c0066 ..> c0066: `_start_initial_setup() calls _research_choices()`
- c0066 ..> c0066: `_start_initial_setup() calls _validate_runtime_harness_flags()`
- c0066 ..> c0066: `_start_initial_setup() calls _worker_choices()`
- c0066 ..> c0066: `_validate_initial_model() calls _foreman_model_cwd()`
- c0066 ..> c0066: `_validate_initial_model() calls _prepare_foreman()`
- c0066 ..> c0066: `_validate_initial_model() calls _select_model()`
- c0066 ..> c0066: `_validate_initial_model() calls _select_project()`
- c0066 ..> c0066: `_validate_server_memory_target() calls _managed_rest_mapping_available()`
- c0066 ..> c0066: `_watch() calls _change_managed_watch()`
- c0066 ..> c0066: `_watch() calls _watch_locked()`
- c0066 ..> c0066: `_watch() calls _watch_status()`
- c0066 ..> c0066: `_watch_locked() calls _choose_existing()`
- c0066 ..> c0066: `_worker_choices() calls _prompt_coordinator_choices()`
- c0066 ..> c0066: `_worker_choices() calls _prompt_workers()`
- c0066 ..> c0066: `_worker_choices() calls _select_setup_route()`
- c0066 ..> c0066: `_worker_choices() calls _worker_arguments()`
- c0066 ..> c0066: `main() calls _foreman()`
- c0066 ..> c0066: `main() calls _initialise()`
- c0066 ..> c0066: `main() calls _parse_arguments()`
- c0066 ..> c0066: `main() calls _watch()`
- c0066 ..> c0067: `_select_numbered() calls parse_numbered_selection()`
- c0066 ..> c0068: `main() calls update_resources()`
- c0066 ..> c0069: `_watch_locked() calls stopped()`
- c0066 ..> c0069: `_watch_locked() calls warn()`
- c0066 ..> c0069: `_watch_locked() constructs WatchOutput`
- c0066 ..> c0070: `_watch_locked() calls load_configuration()`
- c0066 ..> c0071: `_initialise_locked() calls load()`
- c0066 ..> c0073: `_finalize_initial_setup() constructs MarkdownAgreement`
- c0066 ..> c0073: `_finish_existing_setup() constructs MarkdownAgreement`
- c0066 ..> c0074: `_initialise_locked() constructs TomlConfigurationStore`
- c0066 ..> c0075: `_initialise() calls quote()`
- c0066 ..> c0075: `_launch_setup_foreman() calls quote()`
- c0066 ..> c0075: `_select_model() calls quote()`
- c0066 ..> c0075: `_validate_setup_owner() calls quote()`
- c0066 ..> c0075: `_watch_locked() calls quote()`
- c0066 ..> c0076: `_initialise() calls hold()`
- c0066 ..> c0076: `_initialise() constructs WorkspaceWatchLease`
- c0066 ..> c0076: `_watch() calls hold()`
- c0066 ..> c0076: `_watch() constructs WorkspaceWatchLease`
- c0066 ..> c0081: `_prompt_workers() calls update()`
- c0066 ..> c0082: `_watch_locked() calls observe_plain_watch()`
- c0066 ..> c0083: `type in _complete_setup`
- c0066 ..> c0083: `type in _configure_new_factory`
- c0066 ..> c0083: `type in _finalize_initial_setup`
- c0066 ..> c0083: `type in _finish_existing_setup`
- c0066 ..> c0083: `type in _validate_initial_model`
- c0066 ..> c0084: `_connection() calls validate()`
- c0066 ..> c0109: `_finalize_initial_setup() calls agree_definition_of_done()`
- c0066 ..> c0109: `_finish_existing_setup() calls agree_definition_of_done()`
- c0066 ..> c0111: `_complete_setup() calls check_foreman()`
- c0066 ..> c0111: `_configure_new_factory() calls configure()`
- c0066 ..> c0111: `_confirm_discovered_repositories() calls inspect()`
- c0066 ..> c0111: `_finish_existing_setup() calls initialise()`
- c0066 ..> c0111: `_initialise_locked() calls load_existing()`
- c0066 ..> c0111: `_launch_setup_foreman() calls check_foreman()`
- c0066 ..> c0111: `_prepare_foreman() calls prepare_foreman()`
- c0066 ..> c0111: `_start_initial_setup() calls initialise()`
- c0066 ..> c0111: `select_repositories() calls discover()`
- c0066 ..> c0111: `type in _complete_setup`
- c0066 ..> c0111: `type in _configure_new_factory`
- c0066 ..> c0111: `type in _confirm_discovered_repositories`
- c0066 ..> c0111: `type in _discover_worker_models`
- c0066 ..> c0111: `type in _finalize_initial_setup`
- c0066 ..> c0111: `type in _finish_existing_setup`
- c0066 ..> c0111: `type in _select_project`
- c0066 ..> c0111: `type in _start_initial_setup`
- c0066 ..> c0111: `type in _validate_initial_model`
- c0066 ..> c0111: `type in select_repositories`
- c0066 ..> c0124: `_complete_setup() calls uses_browser_login()`
- c0066 ..> c0125: `_select_project() calls create_project()`
- c0066 ..> c0125: `_select_project() calls projects()`
- c0066 ..> c0131: `_connection() constructs ForgetfulConnection`
- c0066 ..> c0131: `type in _check_existing_connection`
- c0066 ..> c0131: `type in _configure_new_factory`
- c0066 ..> c0131: `type in _connection`
- c0066 ..> c0131: `type in _foreman_memory_choices`
- c0066 ..> c0131: `type in _managed_rest_mapping_available`
- c0066 ..> c0131: `type in _select_project`
- c0066 ..> c0131: `type in _validate_server_memory_target`
- c0066 ..> c0138: `_launch_setup_foreman() calls spec()`
- c0066 ..> c0144: `_selected_runtime() constructs RuntimeSettings`
- c0066 ..> c0144: `type in _configure_new_factory`
- c0066 ..> c0144: `type in _selected_runtime`
- c0066 ..> c0144: `type in _start_initial_setup`
- c0066 ..> c0150: `_change_managed_watch() constructs FactoryError`
- c0066 ..> c0150: `_check_existing_connection() constructs FactoryError`
- c0066 ..> c0150: `_choose_existing() constructs FactoryError`
- c0066 ..> c0150: `_confirm_discovered_repositories() constructs FactoryError`
- c0066 ..> c0150: `_discover_worker_models() constructs FactoryError`
- c0066 ..> c0150: `_finish_existing_setup() constructs FactoryError`
- c0066 ..> c0150: `_foreman_memory_choices() constructs FactoryError`
- c0066 ..> c0150: `_initialise() constructs FactoryError`
- c0066 ..> c0150: `_initialise_locked() constructs FactoryError`
- c0066 ..> c0150: `_install_missing() constructs FactoryError`
- c0066 ..> c0150: `_listed_project_id() constructs FactoryError`
- c0066 ..> c0150: `_prompt_coordinator_choices() constructs FactoryError`
- c0066 ..> c0150: `_prompt_herdr_owner() constructs FactoryError`
- c0066 ..> c0150: `_prompt_herdr_research() constructs FactoryError`
- c0066 ..> c0150: `_prompt_worker() constructs FactoryError`
- c0066 ..> c0150: `_select_model() constructs FactoryError`
- c0066 ..> c0150: `_select_project() constructs FactoryError`
- c0066 ..> c0150: `_select_role_effort() constructs FactoryError`
- c0066 ..> c0150: `_validate_runtime_harness_flags() constructs FactoryError`
- c0066 ..> c0150: `_validate_server_memory_target() constructs FactoryError`
- c0066 ..> c0150: `_validate_setup_owner() constructs FactoryError`
- c0066 ..> c0150: `_watch() constructs FactoryError`
- c0066 ..> c0150: `_watch_locked() constructs FactoryError`
- c0066 ..> c0150: `_worker_choices() constructs FactoryError`
- c0066 ..> c0150: `main() constructs FactoryError`
- c0066 ..> c0150: `select_repositories() constructs FactoryError`
- c0066 ..> c0153: `_print_models() calls printable()`
- c0066 ..> c0153: `_select_numbered() calls printable()`
- c0066 ..> c0153: `_select_project() calls printable()`
- c0066 ..> c0153: `main() calls printable()`
- c0066 ..> c0154: `_discover_worker_models() calls check_real_path()`
- c0066 ..> c0154: `_foreman_model_cwd() calls check_real_path()`
- c0066 ..> c0159: `_watch_locked() calls watch_stop_scope()`
- c0067 ..> c0150: `parse_numbered_selection() constructs FactoryError`
- c0068 ..> c0006: `_refresh_role_runtime() calls ready()`
- c0068 ..> c0012: `update_resources() calls read_state()`
- c0068 ..> c0013: `_refresh_role_runtime() calls install()`
- c0068 ..> c0013: `_refresh_role_runtime() constructs AgentShellRuntimeInstall`
- c0068 ..> c0026: `_refresh_role_runtime() calls herdr_role_launcher()`
- c0068 ..> c0035: `update_resources() calls validate_bundled_resources()`
- c0068 ..> c0040: `update_resources() calls apply_update()`
- c0068 ..> c0040: `update_resources() calls plan_update()`
- c0068 ..> c0061: `update_resources() calls build_team()`
- c0068 ..> c0061: `update_resources() calls loaded_runtime()`
- c0068 ..> c0061: `update_resources() calls select_runtime()`
- c0068 ..> c0062: `type in update_resources`
- c0068 ..> c0068: `update_resources() calls _refresh_role_runtime()`
- c0068 ..> c0068: `update_resources() calls _report()`
- c0068 ..> c0076: `update_resources() calls hold()`
- c0068 ..> c0076: `update_resources() constructs WorkspaceWatchLease`
- c0068 ..> c0150: `_refresh_role_runtime() constructs FactoryError`
- c0068 ..> c0150: `_report() constructs FactoryError`
- c0068 ..> c0150: `update_resources() constructs FactoryError`
- c0069 ..> c0002: `close() calls close()`
- c0069 ..> c0003: `_log() calls write()`
- c0069 ..> c0069: `__init__() calls warn()`
- c0069 ..> c0069: `_log() calls close()`
- c0069 ..> c0069: `_log() calls warn()`
- c0069 ..> c0069: `close() calls warn()`
- c0069 ..> c0069: `complain() calls _log()`
- c0069 ..> c0069: `pi() calls _log()`
- c0069 ..> c0069: `say() calls _log()`
- c0069 ..> c0069: `stopped() calls _log()`
- c0069 ..> c0069: `warn() calls _log()`
- c0069 --> c0077: `field log`
- c0069 ..> c0077: `__init__() constructs WatchLog`
- c0069 ..> c0077: `complain() calls error()`
- c0069 ..> c0077: `pi() calls warning()`
- c0069 ..> c0077: `say() calls info()`
- c0069 ..> c0077: `stopped() calls error()`
- c0069 ..> c0077: `stopped() calls info()`
- c0069 ..> c0077: `type in _log`
- c0069 ..> c0077: `warn() calls warning()`
- c0069 ..> c0153: `complain() calls printable()`
- c0069 ..> c0153: `warn() calls printable()`
- c0070 ..> c0071: `load_configuration() calls load()`
- c0070 ..> c0074: `load_configuration() constructs TomlConfigurationStore`
- c0070 ..> c0083: `type in load_configuration`
- c0070 ..> c0150: `load_configuration() constructs FactoryError`
- c0071 ..> c0002: `_load() calls close()`
- c0071 ..> c0071: `confirm() calls _save()`
- c0071 ..> c0071: `confirm() calls load()`
- c0071 ..> c0071: `confirm_plans() calls _save()`
- c0071 ..> c0071: `confirm_plans() calls load()`
- c0071 ..> c0071: `load() calls _load()`
- c0071 ..> c0072: `_load() calls _rows()`
- c0071 ..> c0072: `_save() calls _sorted()`
- c0071 ..> c0073: `_load() calls read()`
- c0071 ..> c0094: `type in confirm_plans`
- c0071 ..> c0096: `type in confirm`
- c0071 ..> c0098: `_load() constructs FinishedCleanup`
- c0071 ..> c0098: `type in _load`
- c0071 ..> c0098: `type in load`
- c0071 ..> c0150: `_save() constructs FactoryError`
- c0071 ..> c0150: `load() constructs FactoryError`
- c0071 ..> c0154: `_load() calls check_real_path()`
- c0071 ..> c0154: `_save() calls replace_generated_json()`
- c0071 ..> c0159: `_save() calls check_watch_stop()`
- c0071 ..> c0159: `confirm() calls check_watch_stop()`
- c0071 ..> c0159: `confirm_plans() calls check_watch_stop()`
- c0072 ..> c0072: `_rows() calls _identity()`
- c0073 ..> c0154: `found() calls check_skill_file()`
- c0073 ..> c0154: `write() calls write_new()`
- c0074 ..> c0002: `load() calls close()`
- c0074 ..> c0002: `save() calls close()`
- c0074 ..> c0003: `save() calls flush()`
- c0074 ..> c0003: `save() calls write()`
- c0074 ..> c0071: `load() calls load()`
- c0074 ..> c0075: `save() calls _render_toml_lines()`
- c0074 ..> c0083: `type in load`
- c0074 ..> c0083: `type in save`
- c0074 ..> c0084: `load() calls from_mapping()`
- c0074 ..> c0150: `load() constructs FactoryError`
- c0074 ..> c0150: `save() constructs FactoryError`
- c0075 ..> c0075: `_append_optional_sections() calls _append_runtime_section()`
- c0075 ..> c0075: `_append_optional_sections() calls quote()`
- c0075 ..> c0075: `_append_runtime_section() calls quote()`
- c0075 ..> c0075: `_render_toml_lines() calls _append_optional_sections()`
- c0075 ..> c0075: `_render_toml_lines() calls quote()`
- c0075 ..> c0083: `type in _append_optional_sections`
- c0075 ..> c0083: `type in _render_toml_lines`
- c0076 ..> c0002: `_hold_directory() calls close()`
- c0076 ..> c0076: `hold() calls _hold_directory()`
- c0076 ..> c0150: `_hold_directory() constructs FactoryError`
- c0077 ..> c0002: `close() calls close()`
- c0077 ..> c0077: `error() calls _write()`
- c0077 ..> c0077: `info() calls _write()`
- c0077 ..> c0077: `warning() calls _write()`
- c0077 ..> c0078: `__init__() constructs _Handler`
- c0077 ..> c0079: `__init__() constructs _PrintableFormatter`
- c0077 ..> c0082: `__init__() calls private_watch_directory()`
- c0079 ..> c0153: `format() calls printable()`
- c0080 ..> c0002: `close() calls close()`
- c0080 ..> c0002: `send() calls send()`
- c0080 ..> c0002: `start() calls start()`
- c0080 ..> c0002: `startup_hint() calls startup_hint()`
- c0080 ..> c0002: `wait() calls wait()`
- c0080 ..> c0045: `type in wait`
- c0080 ..> c0047: `__init__() calls unknown_status()`
- c0080 ..> c0049: `type in __init__`
- c0080 ..> c0081: `close() calls update()`
- c0080 ..> c0081: `start() calls update()`
- c0080 ..> c0081: `type in __init__`
- c0081 ..> c0052: `__enter__() calls listen()`
- c0081 ..> c0080: `__enter__() calls start()`
- c0081 ..> c0080: `_close_resources() calls close()`
- c0081 ..> c0081: `__enter__() calls _close_resources()`
- c0081 ..> c0081: `__enter__() calls snapshot()`
- c0081 ..> c0081: `__enter__() calls update()`
- c0081 ..> c0081: `__exit__() calls _close_resources()`
- c0081 ..> c0081: `__exit__() calls _publish_history()`
- c0081 ..> c0081: `__exit__() calls snapshot()`
- c0081 ..> c0081: `__exit__() calls update()`
- c0081 ..> c0081: `_serve() calls snapshot()`
- c0081 ..> c0081: `update() calls _publish_history()`
- c0081 ..> c0082: `__enter__() calls _discovery_path()`
- c0081 ..> c0082: `__enter__() calls _endpoint()`
- c0081 ..> c0082: `__enter__() calls private_watch_directory()`
- c0081 ..> c0082: `_publish_history() calls _discovery_path()`
- c0081 ..> c0082: `_publish_history() calls _read_discovery()`
- c0081 ..> c0082: `_serve() calls _frame()`
- c0081 ..> c0082: `_serve() calls _peer()`
- c0081 ..> c0154: `__enter__() calls replace_generated_json()`
- c0081 ..> c0154: `_publish_history() calls replace_generated_json()`
- c0082 ..> c0047: `plain_watch_status() calls unknown_status()`
- c0082 ..> c0052: `plain_watch_status() calls connect()`
- c0082 ..> c0073: `_read_discovery() calls read()`
- c0082 ..> c0081: `observe_plain_watch() calls __enter__()`
- c0082 ..> c0081: `observe_plain_watch() calls __exit__()`
- c0082 ..> c0081: `observe_plain_watch() constructs PlainWatchObservation`
- c0082 ..> c0081: `type in observe_plain_watch`
- c0082 ..> c0082: `_frame() calls _observation_json()`
- c0082 ..> c0082: `_read_discovery() calls _discovery_path()`
- c0082 ..> c0082: `_read_discovery() calls _observation_json()`
- c0082 ..> c0082: `plain_watch_status() calls _endpoint()`
- c0082 ..> c0082: `plain_watch_status() calls _frame()`
- c0082 ..> c0082: `plain_watch_status() calls _peer()`
- c0082 ..> c0082: `plain_watch_status() calls _read_discovery()`
- c0082 ..> c0082: `private_watch_directory() calls _discovery_path()`
- c0082 ..> c0150: `private_watch_directory() constructs FactoryError`
- c0082 ..> c0154: `_read_discovery() calls check_real_path()`
- c0082 ..> c0154: `private_watch_directory() calls check_real_path()`
- c0083 --> c0057: `field discord`
- c0083 --> c0085: `field repository`
- c0083 --> c0131: `field forgetful`
- c0083 --> c0144: `field runtime`
- c0084 ..> c0058: `from_mapping() calls discord_from_mapping()`
- c0084 ..> c0083: `from_mapping() constructs FactoryConfiguration`
- c0084 ..> c0083: `type in from_mapping`
- c0084 ..> c0083: `type in validate`
- c0084 ..> c0084: `from_mapping() calls validate()`
- c0084 ..> c0085: `from_mapping() constructs RepositoryReference`
- c0084 ..> c0131: `validate() calls validate()`
- c0084 ..> c0132: `from_mapping() calls connection_from_mapping()`
- c0084 ..> c0145: `from_mapping() calls runtime_from_mapping()`
- c0084 ..> c0150: `from_mapping() constructs FactoryError`
- c0084 ..> c0150: `validate() constructs FactoryError`
- c0084 ..> c0157: `unique_labels() calls nonblank()`
- c0084 ..> c0157: `validate() calls nonblank()`
- c0084 ..> c0165: `from_mapping() constructs TicketSource`
- c0085 --> c0165: `field work_source`
- c0086 --|> c0088: `inherits`
- c0087 --|> c0088: `inherits`
- c0088 --|> c0150: `inherits`
- c0089 --|> c0088: `inherits`
- c0090 --|> c0088: `inherits`
- c0091 ..> c0002: `__init__() calls __init__()`
- c0091 ..> c0002: `send() calls send()`
- c0091 ..> c0091: `send() calls note()`
- c0091 ..> c0092: `send() calls _cleanup_recovery()`
- c0091 ..> c0092: `send() calls _source_recovery()`
- c0091 ..> c0150: `type in note`
- c0091 ..> c0150: `type in send`
- c0095 ..> c0094: `type in confirm_plans`
- c0095 ..> c0096: `type in confirm`
- c0095 ..> c0098: `type in load`
- c0097 ..> c0083: `type in load`
- c0097 ..> c0083: `type in save`
- c0098 --> c0094: `field plans`
- c0098 --> c0096: `field sets`
- c0101 ..> c0045: `type in _post`
- c0101 ..> c0049: `type in __init__`
- c0101 ..> c0051: `_deliver() calls mark()`
- c0101 ..> c0051: `_exchange() calls receive()`
- c0101 ..> c0051: `_post() calls post()`
- c0101 ..> c0051: `online() calls online()`
- c0101 ..> c0055: `type in _deliver`
- c0101 ..> c0060: `type in __init__`
- c0101 ..> c0101: `_exchange() calls _post()`
- c0101 ..> c0101: `_exchange() calls use_terminal()`
- c0101 ..> c0101: `_run() calls _exchange()`
- c0101 ..> c0101: `_run() calls _fail()`
- c0101 ..> c0101: `use_terminal() calls _fail()`
- c0101 ..> c0101: `use_terminal() calls check()`
- c0101 ..> c0102: `_deliver() calls send()`
- c0101 ..> c0102: `_run() calls wait()`
- c0101 ..> c0102: `online() calls start()`
- c0101 ..> c0102: `stop() calls close()`
- c0101 ..> c0103: `stop() calls stop_reason()`
- c0102 ..> c0002: `close() calls close()`
- c0102 ..> c0002: `start() calls start()`
- c0102 ..> c0002: `startup_hint() calls startup_hint()`
- c0102 ..> c0002: `wait() calls wait()`
- c0102 ..> c0045: `type in wait`
- c0102 ..> c0101: `send() calls use_terminal()`
- c0102 ..> c0101: `type in __init__`
- c0102 ..> c0101: `wait() calls check()`
- c0102 ..> c0101: `wait() calls use_terminal()`
- c0102 ..> c0102: `__init__() constructs _SharedTerminal`
- c0104 ..> c0002: `_candidates() calls send()`
- c0104 ..> c0002: `_dispose() calls send()`
- c0104 ..> c0002: `_finish_plans() calls send()`
- c0104 ..> c0002: `_read_problem() calls send()`
- c0104 ..> c0002: `_repository_identities() calls send()`
- c0104 ..> c0002: `poll() calls send()`
- c0104 ..> c0011: `_dispose() calls report()`
- c0104 ..> c0071: `_dispose() calls confirm()`
- c0104 ..> c0071: `_finish_plans() calls confirm_plans()`
- c0104 ..> c0071: `poll() calls load()`
- c0104 ..> c0081: `_candidate() calls snapshot()`
- c0104 ..> c0081: `_candidate() calls update()`
- c0104 ..> c0081: `_check_namespaces() calls update()`
- c0104 ..> c0081: `_still_completed() calls snapshot()`
- c0104 ..> c0088: `_candidate() constructs ScaffoldProblem`
- c0104 ..> c0088: `_check_namespaces() constructs ScaffoldProblem`
- c0104 ..> c0088: `_dispose() constructs ScaffoldProblem`
- c0104 ..> c0088: `_finish_plans() constructs ScaffoldProblem`
- c0104 ..> c0088: `_is_confirmed() constructs ScaffoldProblem`
- c0104 ..> c0088: `_still_completed() constructs ScaffoldProblem`
- c0104 ..> c0088: `_task_mappings() constructs ScaffoldProblem`
- c0104 ..> c0088: `_validate_claim_mapping() constructs ScaffoldProblem`
- c0104 ..> c0091: `_dispose() calls clear()`
- c0104 ..> c0091: `_finish_plans() calls clear()`
- c0104 ..> c0091: `_repository_identities() calls clear()`
- c0104 ..> c0091: `poll() calls clear()`
- c0104 ..> c0091: `type in _candidates`
- c0104 ..> c0091: `type in _claim_indexes`
- c0104 ..> c0091: `type in _dispose`
- c0104 ..> c0091: `type in _finish_plans`
- c0104 ..> c0091: `type in _read_plans`
- c0104 ..> c0091: `type in _read_problem`
- c0104 ..> c0091: `type in _repository_identities`
- c0104 ..> c0091: `type in poll`
- c0104 --> c0094: `field finished_plans`
- c0104 ..> c0094: `_plan_identity() constructs CleanupPlan`
- c0104 ..> c0094: `type in _plan_identity`
- c0104 ..> c0095: `type in __init__`
- c0104 --> c0096: `field confirmed`
- c0104 ..> c0096: `_is_confirmed() calls overlaps()`
- c0104 ..> c0096: `_mapping_identity() constructs CleanupSet`
- c0104 ..> c0096: `type in _mapping_identity`
- c0104 ..> c0104: `_candidate() calls _keys()`
- c0104 ..> c0104: `_candidates() calls _candidate()`
- c0104 ..> c0104: `_candidates() calls _open()`
- c0104 ..> c0104: `_check_namespaces() calls _keys()`
- c0104 ..> c0104: `_claim_indexes() calls _claims()`
- c0104 ..> c0104: `_claim_indexes() calls _read_problem()`
- c0104 ..> c0104: `_claim_indexes() calls _references()`
- c0104 ..> c0104: `_claims() calls _is_confirmed()`
- c0104 ..> c0104: `_claims() calls _keys()`
- c0104 ..> c0104: `_claims() calls _task_mappings()`
- c0104 ..> c0104: `_dispose() calls _check_namespaces()`
- c0104 ..> c0104: `_dispose() calls _keys()`
- c0104 ..> c0104: `_dispose() calls _mapping_identity()`
- c0104 ..> c0104: `_dispose() calls _overlaps()`
- c0104 ..> c0104: `_dispose() calls _read_problem()`
- c0104 ..> c0104: `_dispose() calls _still_completed()`
- c0104 ..> c0104: `_finish_plans() calls _plan_identity()`
- c0104 ..> c0104: `_is_confirmed() calls _mapping_identity()`
- c0104 ..> c0104: `_open() calls _in_scope()`
- c0104 ..> c0104: `_open() calls _plan_identity()`
- c0104 ..> c0104: `_read_plans() calls _read_problem()`
- c0104 ..> c0104: `_still_completed() calls _in_scope()`
- c0104 ..> c0104: `_task_mappings() calls _validate_claim_mapping()`
- c0104 ..> c0104: `poll() calls _candidates()`
- c0104 ..> c0104: `poll() calls _check_summaries()`
- c0104 ..> c0104: `poll() calls _claim_indexes()`
- c0104 ..> c0104: `poll() calls _dispose()`
- c0104 ..> c0104: `poll() calls _finish_plans()`
- c0104 ..> c0104: `poll() calls _is_confirmed()`
- c0104 ..> c0104: `poll() calls _mapping_identity()`
- c0104 ..> c0104: `poll() calls _open()`
- c0104 ..> c0104: `poll() calls _order()`
- c0104 ..> c0104: `poll() calls _read_plans()`
- c0104 ..> c0104: `poll() calls _references()`
- c0104 ..> c0104: `poll() calls _repository_identities()`
- c0104 ..> c0105: `_candidate() constructs CompletedWork`
- c0104 ..> c0105: `type in _candidate`
- c0104 ..> c0105: `type in _candidates`
- c0104 ..> c0105: `type in _dispose`
- c0104 ..> c0105: `type in _finish_plans`
- c0104 ..> c0105: `type in _order`
- c0104 ..> c0105: `type in _still_completed`
- c0104 ..> c0106: `_candidate() calls _claim_path()`
- c0104 ..> c0106: `_claims() calls _claim_path()`
- c0104 ..> c0106: `_dispose() calls _claim_path()`
- c0104 ..> c0106: `_keys() calls _claim_path()`
- c0104 ..> c0106: `_overlaps() calls _claim_path()`
- c0104 ..> c0106: `_repository_identities() calls _claim_path()`
- c0104 ..> c0110: `_candidate() calls check_source()`
- c0104 ..> c0110: `_candidate() calls context()`
- c0104 ..> c0110: `_candidate() calls mapping_repository()`
- c0104 ..> c0110: `_candidate() calls ownership_records()`
- c0104 ..> c0110: `_dispose() calls check_repository()`
- c0104 ..> c0110: `_dispose() calls mapping_repository()`
- c0104 ..> c0110: `_still_completed() calls context()`
- c0104 ..> c0110: `_still_completed() calls ownership()`
- c0104 ..> c0110: `type in __init__`
- c0104 ..> c0128: `_candidates() calls tasks()`
- c0104 ..> c0128: `_claim_indexes() calls tasks()`
- c0104 ..> c0128: `_in_scope() calls owns()`
- c0104 ..> c0128: `_mapping_identity() calls backend_identity()`
- c0104 ..> c0128: `_plan_identity() calls backend_identity()`
- c0104 ..> c0128: `_read_plans() calls get_plan()`
- c0104 ..> c0128: `_still_completed() calls get_plan()`
- c0104 ..> c0128: `poll() calls plans()`
- c0104 ..> c0134: `_check_summaries() constructs PlanningReadError`
- c0104 ..> c0150: `type in _read_problem`
- c0104 ..> c0160: `_in_scope() calls could_be_key()`
- c0104 ..> c0166: `type in __init__`
- c0104 ..> c0169: `_claims() calls repository_identity()`
- c0104 ..> c0169: `_dispose() calls dispose()`
- c0104 ..> c0169: `_repository_identities() calls repository_identity()`
- c0104 ..> c0169: `poll() calls begin_cleanup_cycle()`
- c0104 ..> c0174: `type in __init__`
- c0108 ..> c0107: `validate_cleanup_marker() constructs CleanupMarkerError`
- c0108 ..> c0121: `validate_cleanup_marker() calls is_change_request()`
- c0108 ..> c0122: `type in validate_cleanup_marker`
- c0108 ..> c0123: `type in validate_cleanup_marker`
- c0109 ..> c0003: `agree_definition_of_done() calls write()`
- c0109 ..> c0069: `_deployment_agreement() calls say()`
- c0109 ..> c0069: `agree_definition_of_done() calls say()`
- c0109 ..> c0073: `agree_definition_of_done() calls found()`
- c0109 ..> c0073: `agree_definition_of_done() calls read()`
- c0109 ..> c0083: `type in agree_definition_of_done`
- c0109 ..> c0093: `type in agree_definition_of_done`
- c0109 ..> c0109: `agree_definition_of_done() calls _deployment_agreement()`
- c0109 ..> c0150: `_deployment_agreement() constructs FactoryError`
- c0109 ..> c0150: `agree_definition_of_done() constructs FactoryError`
- c0110 ..> c0083: `type in __init__`
- c0110 ..> c0085: `type in check_repository`
- c0110 ..> c0085: `type in check_source`
- c0110 ..> c0085: `type in mapping_repository`
- c0110 ..> c0087: `check_repository() constructs RepositoryProblem`
- c0110 ..> c0087: `check_source() constructs RepositoryProblem`
- c0110 ..> c0088: `active() constructs ScaffoldProblem`
- c0110 ..> c0088: `context() constructs ScaffoldProblem`
- c0110 ..> c0088: `mapping_repository() constructs ScaffoldProblem`
- c0110 ..> c0088: `ownership_records() constructs ScaffoldProblem`
- c0110 ..> c0088: `snapshot() constructs ScaffoldProblem`
- c0110 ..> c0110: `check_repository() calls check_source()`
- c0110 ..> c0110: `ownership() calls ownership_records()`
- c0110 ..> c0121: `check_source() calls repository()`
- c0110 ..> c0122: `type in check_source`
- c0110 ..> c0123: `type in __init__`
- c0110 ..> c0128: `ownership() calls tasks()`
- c0110 ..> c0133: `type in __init__`
- c0110 ..> c0160: `context() calls could_be_key()`
- c0110 ..> c0160: `snapshot() calls is_key()`
- c0110 ..> c0164: `snapshot() constructs Ticket`
- c0110 ..> c0164: `type in snapshot`
- c0110 ..> c0165: `snapshot() constructs TicketSource`
- c0110 ..> c0166: `type in __init__`
- c0110 ..> c0167: `check_repository() calls origin()`
- c0110 ..> c0171: `type in __init__`
- c0111 ..> c0009: `initialise() calls save()`
- c0111 ..> c0013: `prepare_foreman() calls install()`
- c0111 ..> c0035: `prepare_foreman() calls prepare()`
- c0111 ..> c0048: `type in __init__`
- c0111 ..> c0071: `load_existing() calls load()`
- c0111 ..> c0071: `prepare_foreman() calls confirm()`
- c0111 ..> c0083: `configure() constructs FactoryConfiguration`
- c0111 ..> c0083: `type in _preflight`
- c0111 ..> c0083: `type in check_foreman`
- c0111 ..> c0083: `type in configure`
- c0111 ..> c0083: `type in initialise`
- c0111 ..> c0083: `type in load_existing`
- c0111 ..> c0084: `_preflight() calls validate()`
- c0111 ..> c0084: `configure() calls unique_labels()`
- c0111 ..> c0084: `load_existing() calls unique_labels()`
- c0111 ..> c0085: `inspect() constructs RepositoryReference`
- c0111 ..> c0085: `type in inspect`
- c0111 ..> c0097: `type in __init__`
- c0111 ..> c0099: `type in __init__`
- c0111 ..> c0101: `check_foreman() calls check()`
- c0111 ..> c0111: `configure() calls inspect()`
- c0111 ..> c0111: `initialise() calls _ensure_label()`
- c0111 ..> c0111: `initialise() calls _preflight()`
- c0111 ..> c0112: `prepare_foreman() calls _reviewed_install()`
- c0111 ..> c0112: `prepare_foreman() calls missing_tools()`
- c0111 ..> c0121: `_preflight() calls repository()`
- c0111 ..> c0121: `inspect() calls repository()`
- c0111 ..> c0123: `type in __init__`
- c0111 ..> c0125: `check_foreman() calls login()`
- c0111 ..> c0131: `type in __init__`
- c0111 ..> c0131: `type in prepare_foreman`
- c0111 ..> c0135: `type in __init__`
- c0111 ..> c0150: `_preflight() constructs FactoryError`
- c0111 ..> c0150: `initialise() constructs FactoryError`
- c0111 ..> c0150: `inspect() constructs FactoryError`
- c0111 ..> c0150: `load_existing() constructs FactoryError`
- c0111 ..> c0150: `prepare_foreman() constructs FactoryError`
- c0111 ..> c0160: `_ensure_label() calls create_label()`
- c0111 ..> c0160: `_preflight() calls check_access()`
- c0111 ..> c0160: `_preflight() calls list_labels()`
- c0111 ..> c0160: `_preflight() calls validate_source()`
- c0111 ..> c0162: `_ensure_label() constructs Label`
- c0111 ..> c0162: `type in _preflight`
- c0111 ..> c0165: `inspect() constructs TicketSource`
- c0111 ..> c0165: `type in _ensure_label`
- c0111 ..> c0165: `type in _preflight`
- c0111 ..> c0166: `type in __init__`
- c0111 ..> c0167: `_preflight() calls origin()`
- c0111 ..> c0167: `discover() calls discover()`
- c0111 ..> c0167: `inspect() calls origin()`
- c0111 ..> c0171: `type in __init__`
- c0112 ..> c0013: `_reviewed_install() calls describe()`
- c0112 ..> c0013: `missing_tools() calls absent()`
- c0112 ..> c0013: `missing_tools() calls unready()`
- c0112 ..> c0099: `type in _reviewed_install`
- c0112 ..> c0099: `type in missing_tools`
- c0113 ..> c0081: `recover() calls snapshot()`
- c0113 ..> c0083: `type in __init__`
- c0113 ..> c0085: `type in _ensure_validated_mapping`
- c0113 ..> c0085: `type in _repository`
- c0113 ..> c0085: `type in check_repository`
- c0113 ..> c0086: `preflight() constructs IntakeProblem`
- c0113 ..> c0088: `_create_plan() constructs ScaffoldProblem`
- c0113 ..> c0088: `_ensure_mapping() constructs ScaffoldProblem`
- c0113 ..> c0088: `_ensure_validated_mapping() constructs ScaffoldProblem`
- c0113 ..> c0088: `_recovery_plan() constructs ScaffoldProblem`
- c0113 ..> c0088: `_setup_ownership() constructs ScaffoldProblem`
- c0113 ..> c0088: `_sole_recovery_owner() constructs ScaffoldProblem`
- c0113 ..> c0088: `_validate_recovery_candidates() constructs ScaffoldProblem`
- c0113 ..> c0088: `lookup() constructs ScaffoldProblem`
- c0113 ..> c0089: `_create_plan() constructs ScaffoldReadProblem`
- c0113 ..> c0089: `_ensure_setup_worktrees() constructs ScaffoldReadProblem`
- c0113 ..> c0089: `lookup() constructs ScaffoldReadProblem`
- c0113 ..> c0089: `prepare() constructs ScaffoldReadProblem`
- c0113 ..> c0089: `recover() constructs ScaffoldReadProblem`
- c0113 ..> c0090: `_create_ownership() constructs UncertainScaffold`
- c0113 ..> c0090: `_create_plan() constructs UncertainScaffold`
- c0113 ..> c0090: `_setup_ownership() constructs UncertainScaffold`
- c0113 ..> c0090: `_sole_recovery_owner() constructs UncertainScaffold`
- c0113 ..> c0090: `prepare() constructs UncertainScaffold`
- c0113 ..> c0101: `check() calls check()`
- c0113 ..> c0108: `_ensure_mapping() calls validate_cleanup_marker()`
- c0113 ..> c0110: `__init__() constructs FactoryRecords`
- c0113 ..> c0110: `_create_ownership() calls ownership()`
- c0113 ..> c0110: `_ensure_mapping() calls check_source()`
- c0113 ..> c0110: `_ensure_worktrees() calls mapping_repository()`
- c0113 ..> c0110: `_prepare_plan() calls active()`
- c0113 ..> c0110: `_prepare_plan() calls context()`
- c0113 ..> c0110: `_setup_ownership() calls ownership()`
- c0113 ..> c0110: `check_repository() calls check_repository()`
- c0113 ..> c0110: `recover() calls active()`
- c0113 ..> c0110: `recover() calls context()`
- c0113 ..> c0110: `recover() calls ownership()`
- c0113 ..> c0111: `preflight() calls inspect()`
- c0113 ..> c0113: `_ensure_setup_worktrees() calls _ensure_worktrees()`
- c0113 ..> c0113: `_ensure_validated_mapping() calls _ensure_mapping()`
- c0113 ..> c0113: `_ensure_worktrees() calls _ensure_validated_mapping()`
- c0113 ..> c0113: `_initial_mappings() calls _repository()`
- c0113 ..> c0113: `_prepare_plan() calls _create_ownership()`
- c0113 ..> c0113: `_prepare_plan() calls _ensure_setup_worktrees()`
- c0113 ..> c0113: `_prepare_plan() calls _setup_ownership()`
- c0113 ..> c0113: `preflight() calls _initial_mappings()`
- c0113 ..> c0113: `preflight() calls _repository()`
- c0113 ..> c0113: `preflight() calls check_repository()`
- c0113 ..> c0113: `prepare() calls _create_plan()`
- c0113 ..> c0113: `prepare() calls _prepare_plan()`
- c0113 ..> c0113: `prepare() calls lookup()`
- c0113 ..> c0113: `prepare() calls preflight()`
- c0113 ..> c0113: `prepare() calls recover()`
- c0113 ..> c0113: `recover() calls _ensure_worktrees()`
- c0113 ..> c0113: `recover() calls _recovery_plan()`
- c0113 ..> c0113: `recover() calls _repository()`
- c0113 ..> c0113: `recover() calls _sole_recovery_owner()`
- c0113 ..> c0113: `recover() calls _validate_recovery_candidates()`
- c0113 ..> c0113: `recover() calls check_repository()`
- c0113 ..> c0113: `unfinished() calls _is_unfinished_factory_plan()`
- c0113 ..> c0114: `_initial_mappings() calls worktree_name()`
- c0113 ..> c0123: `type in __init__`
- c0113 ..> c0128: `_create_ownership() calls create_task()`
- c0113 ..> c0128: `_create_ownership() calls update_plan()`
- c0113 ..> c0128: `_create_plan() calls create_plan()`
- c0113 ..> c0128: `_create_plan() calls get_plan()`
- c0113 ..> c0128: `_create_plan() calls owns()`
- c0113 ..> c0128: `_create_plan() calls plans()`
- c0113 ..> c0128: `_is_unfinished_factory_plan() calls owns()`
- c0113 ..> c0128: `_recovery_plan() calls get_plan()`
- c0113 ..> c0128: `_recovery_plan() calls owns()`
- c0113 ..> c0128: `_recovery_plan() calls plans()`
- c0113 ..> c0128: `lookup() calls plans()`
- c0113 ..> c0128: `unfinished() calls plans()`
- c0113 ..> c0133: `type in __init__`
- c0113 ..> c0150: `_is_unfinished_factory_plan() constructs FactoryError`
- c0113 ..> c0164: `type in _create_plan`
- c0113 ..> c0164: `type in _initial_mappings`
- c0113 ..> c0164: `type in _prepare_plan`
- c0113 ..> c0164: `type in _setup_ownership`
- c0113 ..> c0164: `type in lookup`
- c0113 ..> c0164: `type in preflight`
- c0113 ..> c0164: `type in prepare`
- c0113 ..> c0164: `type in recover`
- c0113 ..> c0165: `type in _repository`
- c0113 ..> c0166: `type in __init__`
- c0113 ..> c0169: `_ensure_mapping() calls ensure()`
- c0113 ..> c0169: `_ensure_mapping() calls verify_removed()`
- c0113 ..> c0169: `_initial_mappings() calls target_branch()`
- c0113 ..> c0171: `type in __init__`
- c0113 ..> c0174: `type in __init__`
- c0114 ..> c0164: `type in worktree_name`
- c0115 ..> c0002: `run() calls start()`
- c0115 ..> c0011: `run() calls saved()`
- c0115 ..> c0011: `run() calls status()`
- c0115 ..> c0035: `run() calls prepare()`
- c0115 ..> c0050: `type in __init__`
- c0115 ..> c0059: `type in __init__`
- c0115 ..> c0076: `run() calls hold()`
- c0115 ..> c0100: `type in __init__`
- c0115 ..> c0150: `run() constructs FactoryError`
- c0116 --> c0164: `field issue`
- c0117 ..> c0002: `_alert_plan() calls send()`
- c0117 ..> c0002: `_check_pending_repositories() calls send()`
- c0117 ..> c0002: `_check_planning_access() calls send()`
- c0117 ..> c0002: `_handle_intake_read_problem() calls send()`
- c0117 ..> c0002: `_handle_intake_repository_problem() calls send()`
- c0117 ..> c0002: `_handle_recovery_read_problem() calls send()`
- c0117 ..> c0002: `_load_inventory() calls send()`
- c0117 ..> c0002: `_process_issue() calls send()`
- c0117 ..> c0002: `_read_issues() calls send()`
- c0117 ..> c0002: `_recover_work() calls send()`
- c0117 ..> c0002: `_submit() calls send()`
- c0117 ..> c0002: `_watch() calls close()`
- c0117 ..> c0002: `_watch() calls start()`
- c0117 ..> c0002: `_watch() calls wait()`
- c0117 ..> c0002: `run() calls startup_hint()`
- c0117 ..> c0011: `_baseline_source() calls report()`
- c0117 ..> c0011: `_check_planning_access() calls report()`
- c0117 ..> c0011: `_read_issues() calls report()`
- c0117 ..> c0011: `_submit() calls report()`
- c0117 ..> c0011: `_watch() calls report()`
- c0117 ..> c0011: `run() calls report()`
- c0117 ..> c0031: `_watch() calls poll()`
- c0117 ..> c0035: `_process_issue() calls prepare()`
- c0117 ..> c0049: `type in __init__`
- c0117 ..> c0051: `_watch() calls online()`
- c0117 ..> c0052: `_watch() calls stop()`
- c0117 ..> c0060: `type in __init__`
- c0117 ..> c0083: `type in _process_sources`
- c0117 ..> c0083: `type in _read_issues`
- c0117 ..> c0083: `type in _read_sources`
- c0117 ..> c0083: `type in _repository_for_source`
- c0117 ..> c0083: `type in _watch`
- c0117 ..> c0083: `type in run`
- c0117 ..> c0085: `type in _handle_intake_repository_problem`
- c0117 ..> c0085: `type in _process_issue`
- c0117 ..> c0085: `type in _process_issues`
- c0117 ..> c0085: `type in _process_source`
- c0117 ..> c0085: `type in _repository_for_source`
- c0117 ..> c0087: `type in _handle_intake_repository_problem`
- c0117 ..> c0087: `type in _handle_recovery_repository_problem`
- c0117 ..> c0088: `_remember_inventory_candidate() constructs ScaffoldProblem`
- c0117 ..> c0088: `type in _alert_plan`
- c0117 ..> c0088: `type in _handle_intake_scaffold_problem`
- c0117 ..> c0089: `type in _handle_intake_read_problem`
- c0117 ..> c0089: `type in _handle_recovery_read_problem`
- c0117 ..> c0091: `_check_pending_repositories() calls clear()`
- c0117 ..> c0091: `_check_planning_access() calls clear()`
- c0117 ..> c0091: `_complete_intake() calls clear()`
- c0117 ..> c0091: `_complete_recovery() calls clear()`
- c0117 ..> c0091: `_load_inventory() calls clear()`
- c0117 ..> c0091: `_process_issue() calls clear()`
- c0117 ..> c0091: `_read_issues() calls clear()`
- c0117 ..> c0091: `_read_issues() calls note()`
- c0117 ..> c0091: `_watch() calls clear()`
- c0117 ..> c0091: `_watch() constructs WatcherAlerts`
- c0117 ..> c0091: `type in _alert_plan`
- c0117 ..> c0091: `type in _check_pending_repositories`
- c0117 ..> c0091: `type in _check_planning_access`
- c0117 ..> c0091: `type in _complete_intake`
- c0117 ..> c0091: `type in _complete_recovery`
- c0117 ..> c0091: `type in _handle_intake_read_problem`
- c0117 ..> c0091: `type in _handle_intake_repository_problem`
- c0117 ..> c0091: `type in _handle_intake_scaffold_problem`
- c0117 ..> c0091: `type in _handle_recovery_read_problem`
- c0117 ..> c0091: `type in _handle_recovery_repository_problem`
- c0117 ..> c0091: `type in _load_inventory`
- c0117 ..> c0091: `type in _process_issue`
- c0117 ..> c0091: `type in _process_issues`
- c0117 ..> c0091: `type in _process_source`
- c0117 ..> c0091: `type in _process_sources`
- c0117 ..> c0091: `type in _read_issues`
- c0117 ..> c0091: `type in _read_sources`
- c0117 ..> c0091: `type in _recover_blocked`
- c0117 ..> c0091: `type in _recover_work`
- c0117 ..> c0091: `type in _remember_inventory_candidate`
- c0117 ..> c0101: `__init__() constructs ChatRelay`
- c0117 ..> c0101: `_check_planning_access() calls check()`
- c0117 ..> c0101: `_watch() calls halt()`
- c0117 ..> c0104: `type in __init__`
- c0117 ..> c0110: `_check_pending_repositories() calls check_repository()`
- c0117 ..> c0113: `_load_inventory() calls unfinished()`
- c0117 ..> c0113: `_process_issue() calls lookup()`
- c0117 ..> c0113: `_process_issue() calls recover()`
- c0117 ..> c0113: `_recover_work() calls recover()`
- c0117 ..> c0113: `type in __init__`
- c0117 ..> c0116: `_complete_intake() constructs BlockedWork`
- c0117 ..> c0116: `_handle_intake_read_problem() constructs BlockedWork`
- c0117 ..> c0116: `_handle_intake_repository_problem() constructs BlockedWork`
- c0117 ..> c0116: `_handle_intake_scaffold_problem() constructs BlockedWork`
- c0117 ..> c0116: `_process_issue() constructs BlockedWork`
- c0117 ..> c0116: `_remember_inventory_candidate() constructs BlockedWork`
- c0117 ..> c0116: `type in _alert_plan`
- c0117 ..> c0116: `type in _complete_intake`
- c0117 ..> c0116: `type in _complete_recovery`
- c0117 ..> c0116: `type in _handle_recovery_read_problem`
- c0117 ..> c0116: `type in _handle_recovery_repository_problem`
- c0117 ..> c0116: `type in _recover_work`
- c0117 ..> c0116: `type in _remember_task_ids`
- c0117 ..> c0117: `_complete_intake() calls _submit()`
- c0117 ..> c0117: `_complete_recovery() calls _submit()`
- c0117 ..> c0117: `_handle_intake_read_problem() calls _sole_task_id()`
- c0117 ..> c0117: `_handle_intake_repository_problem() calls _alert_plan()`
- c0117 ..> c0117: `_handle_intake_scaffold_problem() calls _alert_plan()`
- c0117 ..> c0117: `_handle_recovery_read_problem() calls _remember_task_ids()`
- c0117 ..> c0117: `_handle_recovery_read_problem() calls _sole_task_id()`
- c0117 ..> c0117: `_handle_recovery_repository_problem() calls _alert_plan()`
- c0117 ..> c0117: `_handle_recovery_repository_problem() calls _remember_task_ids()`
- c0117 ..> c0117: `_load_inventory() calls _remember_inventory_candidate()`
- c0117 ..> c0117: `_process_issue() calls _complete_intake()`
- c0117 ..> c0117: `_process_issue() calls _handle_intake_read_problem()`
- c0117 ..> c0117: `_process_issue() calls _handle_intake_repository_problem()`
- c0117 ..> c0117: `_process_issue() calls _handle_intake_scaffold_problem()`
- c0117 ..> c0117: `_process_issues() calls _process_issue()`
- c0117 ..> c0117: `_process_issues() calls _skip_issue()`
- c0117 ..> c0117: `_process_source() calls _include_pending_lookups()`
- c0117 ..> c0117: `_process_source() calls _process_issues()`
- c0117 ..> c0117: `_process_sources() calls _process_source()`
- c0117 ..> c0117: `_process_sources() calls _repository_for_source()`
- c0117 ..> c0117: `_read_sources() calls _baseline_source()`
- c0117 ..> c0117: `_read_sources() calls _read_issues()`
- c0117 ..> c0117: `_recover_blocked() calls _recover_work()`
- c0117 ..> c0117: `_recover_work() calls _alert_plan()`
- c0117 ..> c0117: `_recover_work() calls _complete_recovery()`
- c0117 ..> c0117: `_recover_work() calls _handle_recovery_read_problem()`
- c0117 ..> c0117: `_recover_work() calls _handle_recovery_repository_problem()`
- c0117 ..> c0117: `_recover_work() calls _remember_task_ids()`
- c0117 ..> c0117: `_remember_inventory_candidate() calls _alert_plan()`
- c0117 ..> c0117: `_watch() calls _check_pending_repositories()`
- c0117 ..> c0117: `_watch() calls _check_planning_access()`
- c0117 ..> c0117: `_watch() calls _load_inventory()`
- c0117 ..> c0117: `_watch() calls _process_sources()`
- c0117 ..> c0117: `_watch() calls _read_sources()`
- c0117 ..> c0117: `_watch() calls _recover_blocked()`
- c0117 ..> c0117: `run() calls _watch()`
- c0117 ..> c0118: `_watch() constructs _WatchState`
- c0117 ..> c0118: `type in _baseline_source`
- c0117 ..> c0118: `type in _check_pending_repositories`
- c0117 ..> c0118: `type in _check_planning_access`
- c0117 ..> c0118: `type in _complete_intake`
- c0117 ..> c0118: `type in _complete_recovery`
- c0117 ..> c0118: `type in _handle_intake_read_problem`
- c0117 ..> c0118: `type in _handle_intake_repository_problem`
- c0117 ..> c0118: `type in _handle_intake_scaffold_problem`
- c0117 ..> c0118: `type in _handle_recovery_repository_problem`
- c0117 ..> c0118: `type in _load_inventory`
- c0117 ..> c0118: `type in _process_issue`
- c0117 ..> c0118: `type in _process_issues`
- c0117 ..> c0118: `type in _process_source`
- c0117 ..> c0118: `type in _process_sources`
- c0117 ..> c0118: `type in _read_issues`
- c0117 ..> c0118: `type in _read_sources`
- c0117 ..> c0118: `type in _recover_blocked`
- c0117 ..> c0118: `type in _recover_work`
- c0117 ..> c0118: `type in _remember_inventory_candidate`
- c0117 ..> c0118: `type in _skip_issue`
- c0117 ..> c0119: `type in _process_issue`
- c0117 ..> c0119: `type in _recover_work`
- c0117 ..> c0150: `_read_issues() constructs FactoryError`
- c0117 ..> c0159: `_submit() calls check_watch_stop()`
- c0117 ..> c0159: `_watch() calls check_watch_stop()`
- c0117 ..> c0159: `run() calls check_watch_stop()`
- c0117 ..> c0160: `_read_issues() calls list_open()`
- c0117 ..> c0164: `type in _baseline_source`
- c0117 ..> c0164: `type in _complete_intake`
- c0117 ..> c0164: `type in _complete_recovery`
- c0117 ..> c0164: `type in _handle_intake_read_problem`
- c0117 ..> c0164: `type in _handle_intake_repository_problem`
- c0117 ..> c0164: `type in _handle_intake_scaffold_problem`
- c0117 ..> c0164: `type in _include_pending_lookups`
- c0117 ..> c0164: `type in _process_issue`
- c0117 ..> c0164: `type in _process_issues`
- c0117 ..> c0164: `type in _process_source`
- c0117 ..> c0164: `type in _process_sources`
- c0117 ..> c0164: `type in _read_issues`
- c0117 ..> c0164: `type in _read_sources`
- c0117 ..> c0164: `type in _skip_issue`
- c0117 ..> c0164: `type in _submit`
- c0117 ..> c0165: `_watch() constructs TicketSource`
- c0117 ..> c0165: `type in _baseline_source`
- c0117 ..> c0165: `type in _include_pending_lookups`
- c0117 ..> c0165: `type in _process_source`
- c0117 ..> c0165: `type in _process_sources`
- c0117 ..> c0165: `type in _read_issues`
- c0117 ..> c0165: `type in _read_sources`
- c0117 ..> c0165: `type in _repository_for_source`
- c0117 ..> c0166: `type in __init__`
- c0118 --> c0085: `field pending_repositories`
- c0118 --> c0116: `field blocked`
- c0118 --> c0116: `field known`
- c0118 --> c0164: `field pending_lookup`
- c0118 --> c0165: `field baselined`
- c0118 --> c0165: `field source_failures`
- c0120 ..> c0035: `_setup() calls validate_completion()`
- c0120 ..> c0047: `_without_live_plain() calls unknown_status()`
- c0120 ..> c0048: `type in __init__`
- c0120 ..> c0050: `type in __init__`
- c0120 ..> c0071: `_setup() calls load()`
- c0120 ..> c0097: `type in __init__`
- c0120 ..> c0120: `_without_live_plain() calls report()`
- c0120 ..> c0120: `report() calls _setup()`
- c0120 ..> c0120: `report() calls _without_live_plain()`
- c0121 ..> c0122: `repository() constructs RepositoryRef`
- c0121 ..> c0122: `type in is_change_request`
- c0121 ..> c0122: `type in repository`
- c0121 ..> c0150: `repository() constructs FactoryError`
- c0123 ..> c0122: `type in is_change_request`
- c0123 ..> c0122: `type in repository`
- c0124 ..> c0012: `uses_browser_login() calls request()`
- c0124 ..> c0073: `uses_browser_login() calls read()`
- c0124 ..> c0131: `type in uses_browser_login`
- c0125 ..> c0125: `call() calls command()`
- c0125 ..> c0125: `check() calls call()`
- c0125 ..> c0125: `check() calls command()`
- c0125 ..> c0125: `command() calls _environment()`
- c0125 ..> c0125: `create_project() calls call()`
- c0125 ..> c0125: `login() calls _environment()`
- c0125 ..> c0125: `projects() calls command()`
- c0125 ..> c0126: `_environment() calls role_environment()`
- c0125 ..> c0126: `check() calls _catalog_tools()`
- c0125 ..> c0131: `type in _environment`
- c0125 ..> c0131: `type in call`
- c0125 ..> c0131: `type in check`
- c0125 ..> c0131: `type in command`
- c0125 ..> c0131: `type in create_project`
- c0125 ..> c0131: `type in login`
- c0125 ..> c0131: `type in projects`
- c0125 ..> c0150: `check() constructs FactoryError`
- c0125 ..> c0150: `command() constructs FactoryError`
- c0125 ..> c0150: `create_project() constructs FactoryError`
- c0125 ..> c0150: `login() constructs FactoryError`
- c0125 ..> c0150: `projects() constructs FactoryError`
- c0125 ..> c0156: `command() calls run_owned()`
- c0125 ..> c0156: `login() calls run_owned()`
- c0125 ..> c0159: `command() calls check_watch_stop()`
- c0126 ..> c0081: `role_environment() calls update()`
- c0126 ..> c0131: `type in role_environment`
- c0126 ..> c0151: `role_environment() calls executable_path()`
- c0127 ..> c0127: `absent() calls _required()`
- c0127 ..> c0127: `absent() calls _selected()`
- c0127 ..> c0127: `describe() calls _python()`
- c0127 ..> c0127: `install() calls _python()`
- c0127 ..> c0127: `unready() calls _required()`
- c0127 ..> c0127: `unready() calls _selected()`
- c0127 ..> c0131: `type in __init__`
- c0127 ..> c0150: `_python() constructs FactoryError`
- c0127 ..> c0151: `_selected() calls executable_path()`
- c0127 ..> c0152: `_python() calls check_uv()`
- c0127 ..> c0152: `_python() calls install_environment()`
- c0127 ..> c0152: `install() calls install_locks()`
- c0127 ..> c0152: `install() calls no_installer()`
- c0127 ..> c0152: `install() calls require_manager()`
- c0127 ..> c0152: `install() calls run_install()`
- c0127 ..> c0152: `unready() calls runtime_ready()`
- c0127 ..> c0156: `_python() calls run_owned()`
- c0128 ..> c0101: `check() calls check()`
- c0128 ..> c0125: `__init__() constructs AgentForgetfulConnection`
- c0128 ..> c0125: `_call() calls call()`
- c0128 ..> c0128: `_read() calls _call()`
- c0128 ..> c0128: `_task() calls _read()`
- c0128 ..> c0128: `create_plan() calls _call()`
- c0128 ..> c0128: `create_task() calls _call()`
- c0128 ..> c0128: `get_plan() calls _read()`
- c0128 ..> c0128: `plans() calls _read()`
- c0128 ..> c0128: `plans() calls _rows()`
- c0128 ..> c0128: `tasks() calls _read()`
- c0128 ..> c0128: `tasks() calls _rows()`
- c0128 ..> c0128: `tasks() calls _task()`
- c0128 ..> c0128: `update_plan() calls _call()`
- c0128 ..> c0128: `update_task() calls _call()`
- c0128 ..> c0129: `_rows() calls _positive_id()`
- c0128 ..> c0129: `_task() calls _positive_id()`
- c0128 ..> c0129: `get_plan() calls _positive_id()`
- c0128 ..> c0131: `type in __init__`
- c0128 ..> c0134: `_read() constructs PlanningReadError`
- c0128 ..> c0134: `_rows() constructs PlanningReadError`
- c0128 ..> c0134: `_task() constructs PlanningReadError`
- c0128 ..> c0134: `get_plan() constructs PlanningReadError`
- c0130 ..> c0101: `check() calls check()`
- c0130 ..> c0124: `uses_browser_login() calls uses_browser_login()`
- c0130 ..> c0125: `_native() constructs AgentForgetfulConnection`
- c0130 ..> c0125: `create_project() calls create_project()`
- c0130 ..> c0125: `login() calls login()`
- c0130 ..> c0125: `projects() calls projects()`
- c0130 ..> c0125: `type in _native`
- c0130 ..> c0130: `check() calls _native()`
- c0130 ..> c0130: `create_project() calls _native()`
- c0130 ..> c0130: `login() calls _native()`
- c0130 ..> c0130: `projects() calls _native()`
- c0130 ..> c0131: `type in check`
- c0130 ..> c0131: `type in create_project`
- c0130 ..> c0131: `type in login`
- c0130 ..> c0131: `type in prepare`
- c0130 ..> c0131: `type in projects`
- c0130 ..> c0131: `type in uses_browser_login`
- c0131 ..> c0131: `validate() calls _validate_server()`
- c0131 ..> c0132: `_validate_server() calls loopback_host()`
- c0131 ..> c0150: `_validate_server() constructs FactoryError`
- c0131 ..> c0150: `validate() constructs FactoryError`
- c0131 ..> c0157: `_validate_server() calls nonblank()`
- c0131 ..> c0157: `validate() calls nonblank()`
- c0132 ..> c0131: `connection_from_mapping() calls validate()`
- c0132 ..> c0131: `connection_from_mapping() constructs ForgetfulConnection`
- c0132 ..> c0131: `type in connection_from_mapping`
- c0132 ..> c0150: `connection_from_mapping() constructs FactoryError`
- c0134 --|> c0150: `inherits`
- c0135 ..> c0131: `type in check`
- c0135 ..> c0131: `type in create_project`
- c0135 ..> c0131: `type in login`
- c0135 ..> c0131: `type in prepare`
- c0135 ..> c0131: `type in projects`
- c0135 ..> c0131: `type in uses_browser_login`
- c0136 ..> c0136: `fetchWorkspacePlans() calls runForgetful()`
- c0136 ..> c0136: `init() calls refresh()`
- c0136 ..> c0136: `loadWorkspaceState() calls fetchWorkspacePlans()`
- c0136 ..> c0136: `loadWorkspaceState() calls resolveExecutable()`
- c0136 ..> c0136: `loadWorkspaceState() calls runForgetful()`
- c0136 ..> c0136: `refresh() calls activeWorkspace()`
- c0136 ..> c0136: `refresh() calls loadWorkspaceState()`
- c0136 ..> c0136: `render() calls activeWorkspace()`
- c0136 ..> c0136: `render() calls refresh()`
- c0136 ..> c0136: `render() calls renderHeader()`
- c0136 ..> c0136: `render() calls renderWorkspaceBody()`
- c0136 ..> c0136: `render() calls renderWorkspaceTabs()`
- c0136 ..> c0136: `renderFleetMember() calls renderBadge()`
- c0136 ..> c0136: `renderHeader() calls refresh()`
- c0136 ..> c0136: `renderPlanCard() calls renderBadge()`
- c0136 ..> c0136: `renderPlanCard() calls renderTaskRow()`
- c0136 ..> c0136: `renderTaskRow() calls renderBadge()`
- c0136 ..> c0136: `renderWorkspaceBody() calls renderFleetMember()`
- c0136 ..> c0136: `renderWorkspaceBody() calls renderPlanCard()`
- c0136 ..> c0136: `renderWorkspaceTabs() calls refresh()`
- c0136 ..> c0137: `loadWorkspaceState() calls parseForgetfulToml()`
- c0136 ..> c0137: `loadWorkspaceState() calls trimTrailingSlashes()`
- c0136 ..> c0137: `refresh() calls discoverWorkspaces()`
- c0136 ..> c0137: `render() calls discoverWorkspaces()`
- c0136 ..> c0137: `renderFleetMember() calls openTerminal()`
- c0136 ..> c0137: `renderFleetMember() calls statusColor()`
- c0136 ..> c0137: `renderPlanCard() calls planStatusColor()`
- c0136 ..> c0137: `renderPlanCard() calls summarizeTasks()`
- c0136 ..> c0137: `renderTaskRow() calls taskRowColor()`
- c0136 ..> c0137: `resolveExecutable() calls resolveExecutablePath()`
- c0136 ..> c0137: `resolveExecutable() calls trimTrailingSlashes()`
- c0136 ..> c0137: `runForgetful() calls buildForgetfulCommand()`
- c0136 ..> c0137: `runForgetful() calls parseForgetfulJson()`
- c0137 ..> c0001: `appendFleetNode() calls appendFleetNode()`
- c0137 ..> c0137: `appendFleetNode() calls inferRole()`
- c0137 ..> c0137: `appendFleetNode() calls readTermReport()`
- c0137 ..> c0137: `appendFleetNode() calls readTermStatus()`
- c0137 ..> c0137: `buildForgetfulCommand() calls trimTrailingSlashes()`
- c0137 ..> c0137: `buildForgetfulCommand() calls validateForgetfulExecutable()`
- c0137 ..> c0137: `buildForgetfulCommand() calls validateSafeString()`
- c0137 ..> c0137: `buildForgetfulCommand() calls validateServerUrl()`
- c0137 ..> c0137: `buildForgetfulConfig() calls validateForgetfulExecutable()`
- c0137 ..> c0137: `buildForgetfulConfig() calls validateSafeString()`
- c0137 ..> c0137: `buildForgetfulConfig() calls validateServerUrl()`
- c0137 ..> c0137: `buildSortedFleet() calls appendFleetNode()`
- c0137 ..> c0137: `discoverWorkspaces() calls buildSortedFleet()`
- c0137 ..> c0137: `discoverWorkspaces() calls groupTerminalsByWorkspace()`
- c0137 ..> c0137: `discoverWorkspaces() calls normalizeTrustedWorkspaces()`
- c0137 ..> c0137: `extractForgetfulSection() calls parseTomlHeader()`
- c0137 ..> c0137: `extractForgetfulSection() calls parseTomlValue()`
- c0137 ..> c0137: `extractForgetfulSection() calls stripTomlComment()`
- c0137 ..> c0137: `groupTerminalsByWorkspace() calls inferMachine()`
- c0137 ..> c0137: `groupTerminalsByWorkspace() calls resolveWorkspaceForTerm()`
- c0137 ..> c0137: `groupTerminalsByWorkspace() calls trimTrailingSlashes()`
- c0137 ..> c0137: `normalizeTrustedWorkspaces() calls trimTrailingSlashes()`
- c0137 ..> c0137: `parseForgetfulJson() calls tryParseForgetfulObject()`
- c0137 ..> c0137: `parseForgetfulToml() calls buildForgetfulConfig()`
- c0137 ..> c0137: `parseForgetfulToml() calls extractForgetfulSection()`
- c0137 ..> c0137: `resolveExecutablePath() calls trimTrailingSlashes()`
- c0137 ..> c0137: `resolveExecutablePath() calls validateForgetfulExecutable()`
- c0137 ..> c0137: `resolveExecutablePath() calls validateSafeString()`
- c0137 ..> c0137: `sortWorkspaceTerms() calls inferRole()`
- c0137 ..> c0137: `stripTomlComment() calls stepTomlQuote()`
- c0137 ..> c0137: `summarizeTasks() calls accumulateTask()`
- c0137 ..> c0137: `validateForgetfulExecutable() calls validateSafeString()`
- c0137 ..> c0137: `validateServerUrl() calls isLoopbackHost()`
- c0137 ..> c0137: `validateServerUrl() calls validateSafeString()`
- c0138 ..> c0009: `enter() calls run()`
- c0138 ..> c0140: `enter() calls _attach_command()`
- c0138 ..> c0140: `how_to_attach() calls _attach_command()`
- c0138 ..> c0144: `type in __init__`
- c0138 ..> c0150: `enter() constructs FactoryError`
- c0139 ..> c0151: `absent() calls executable_path()`
- c0139 ..> c0152: `install() calls no_installer()`
- c0140 ..> c0075: `_attach_command() calls quote()`
- c0141 ..> c0009: `enter() calls run()`
- c0141 ..> c0150: `enter() constructs FactoryError`
- c0142 ..> c0143: `describe() calls ubuntu_tmux()`
- c0142 ..> c0143: `install() calls ubuntu_tmux()`
- c0142 ..> c0150: `install() constructs FactoryError`
- c0142 ..> c0151: `absent() calls executable_path()`
- c0142 ..> c0152: `install() calls no_installer()`
- c0142 ..> c0152: `install() calls run_install()`
- c0144 ..> c0150: `validate() constructs FactoryError`
- c0144 ..> c0157: `validate() calls nonblank()`
- c0145 ..> c0144: `runtime_from_mapping() calls validate()`
- c0145 ..> c0144: `runtime_from_mapping() constructs RuntimeSettings`
- c0145 ..> c0144: `type in runtime_from_mapping`
- c0145 ..> c0150: `runtime_from_mapping() constructs FactoryError`
- c0147 ..> c0002: `__init__() calls __init__()`
- c0147 --|> c0150: `inherits`
- c0148 ..> c0009: `run_command() calls run()`
- c0148 ..> c0147: `run_command() constructs CommandFailed`
- c0148 ..> c0150: `run_command() constructs FactoryError`
- c0148 ..> c0159: `run_command() calls check_watch_stop()`
- c0149 ..> c0149: `find_secret() calls read_env_file()`
- c0152 ..> c0073: `install_locks() calls read()`
- c0152 ..> c0150: `check_uv() constructs FactoryError`
- c0152 ..> c0150: `install_locks() constructs FactoryError`
- c0152 ..> c0150: `no_installer() constructs FactoryError`
- c0152 ..> c0150: `require_manager() constructs FactoryError`
- c0152 ..> c0150: `run_install() constructs FactoryError`
- c0152 ..> c0150: `type in no_installer`
- c0152 ..> c0152: `check_uv() calls install_environment()`
- c0152 ..> c0152: `install_locks() calls sync_fingerprint()`
- c0152 ..> c0152: `run_install() calls install_environment()`
- c0152 ..> c0152: `runtime_ready() calls sync_fingerprint()`
- c0152 ..> c0154: `install_locks() calls write_new()`
- c0152 ..> c0156: `check_uv() calls run_owned()`
- c0152 ..> c0156: `run_install() calls run_owned()`
- c0152 ..> c0156: `runtime_ready() calls run_owned()`
- c0154 ..> c0002: `_generated_parent() calls close()`
- c0154 ..> c0002: `check_skill_file() calls close()`
- c0154 ..> c0003: `replace_generated_json() calls flush()`
- c0154 ..> c0003: `replace_generated_json() calls write()`
- c0154 ..> c0003: `write_new() calls write()`
- c0154 ..> c0071: `read_generated_json() calls load()`
- c0154 ..> c0150: `_generated_parent() constructs FactoryError`
- c0154 ..> c0150: `check_real_path() constructs FactoryError`
- c0154 ..> c0150: `check_skill_file() constructs FactoryError`
- c0154 ..> c0150: `read_generated_json() constructs FactoryError`
- c0154 ..> c0150: `write_definition() constructs FactoryError`
- c0154 ..> c0150: `write_new() constructs FactoryError`
- c0154 ..> c0154: `_generated_parent() calls check_real_path()`
- c0154 ..> c0154: `check_skill_file() calls check_real_path()`
- c0154 ..> c0154: `read_generated_json() calls _generated_parent()`
- c0154 ..> c0154: `remove_generated() calls _generated_parent()`
- c0154 ..> c0154: `replace_generated_json() calls _generated_parent()`
- c0154 ..> c0154: `write_definition() calls read_generated_json()`
- c0154 ..> c0154: `write_definition() calls write_json()`
- c0154 ..> c0154: `write_json() calls write_new()`
- c0154 ..> c0154: `write_new() calls check_real_path()`
- c0156 ..> c0002: `_close_capture_streams() calls close()`
- c0156 ..> c0002: `_terminate_owned_process() calls wait()`
- c0156 ..> c0150: `run_owned() constructs FactoryError`
- c0156 ..> c0156: `_terminate_owned_process() calls _close_capture_streams()`
- c0156 ..> c0156: `run_owned() calls _terminate_owned_process()`
- c0156 ..> c0159: `run_owned() calls check_watch_stop()`
- c0157 ..> c0150: `nonblank() constructs FactoryError`
- c0159 ..> c0031: `watch_stop_scope() calls reset()`
- c0159 ..> c0158: `watch_stop_scope() constructs WatchStop`
- c0160 ..> c0148: `_api() calls run_command()`
- c0160 ..> c0148: `check_ready() calls run_command()`
- c0160 ..> c0150: `check_ready() constructs FactoryError`
- c0160 ..> c0150: `create_label() constructs FactoryError`
- c0160 ..> c0150: `validate_source() constructs FactoryError`
- c0160 ..> c0160: `_comments() calls _api()`
- c0160 ..> c0160: `_ticket() calls _comments()`
- c0160 ..> c0160: `_ticket() calls _milestone()`
- c0160 ..> c0160: `check_access() calls _api()`
- c0160 ..> c0160: `create_label() calls _api()`
- c0160 ..> c0160: `list_labels() calls _api()`
- c0160 ..> c0160: `list_open() calls _api()`
- c0160 ..> c0160: `list_open() calls _ticket()`
- c0160 ..> c0160: `list_open() calls _validate_issue()`
- c0160 ..> c0161: `_api() calls _reason()`
- c0160 ..> c0161: `_comments() calls _malformed()`
- c0160 ..> c0161: `_validate_issue() calls _malformed()`
- c0160 ..> c0161: `check_access() calls _malformed()`
- c0160 ..> c0161: `create_label() calls _malformed()`
- c0160 ..> c0161: `list_labels() calls _malformed()`
- c0160 ..> c0161: `list_open() calls _malformed()`
- c0160 ..> c0162: `list_labels() constructs Label`
- c0160 ..> c0162: `type in create_label`
- c0160 ..> c0162: `type in list_labels`
- c0160 ..> c0163: `_api() constructs SourceReadError`
- c0160 ..> c0164: `_ticket() constructs Ticket`
- c0160 ..> c0164: `type in _ticket`
- c0160 ..> c0164: `type in list_open`
- c0160 ..> c0165: `type in _api`
- c0160 ..> c0165: `type in _comments`
- c0160 ..> c0165: `type in _ticket`
- c0160 ..> c0165: `type in _validate_issue`
- c0160 ..> c0165: `type in check_access`
- c0160 ..> c0165: `type in create_label`
- c0160 ..> c0165: `type in list_labels`
- c0160 ..> c0165: `type in list_open`
- c0160 ..> c0165: `type in validate_source`
- c0161 ..> c0163: `_malformed() constructs SourceReadError`
- c0161 ..> c0163: `type in _malformed`
- c0161 ..> c0165: `type in _malformed`
- c0163 ..> c0002: `__init__() calls __init__()`
- c0163 --|> c0150: `inherits`
- c0164 --> c0165: `field source`
- c0166 ..> c0162: `type in create_label`
- c0166 ..> c0162: `type in list_labels`
- c0166 ..> c0164: `type in list_open`
- c0166 ..> c0165: `type in check_access`
- c0166 ..> c0165: `type in create_label`
- c0166 ..> c0165: `type in list_labels`
- c0166 ..> c0165: `type in list_open`
- c0166 ..> c0165: `type in validate_source`
- c0167 ..> c0148: `origin() calls run_command()`
- c0167 ..> c0150: `origin() constructs FactoryError`
- c0167 ..> c0168: `origin() calls _resolve_repository()`
- c0168 ..> c0150: `_resolve_repository() constructs FactoryError`
- c0169 ..> c0003: `ensure() calls write()`
- c0169 ..> c0075: `_network_git() calls quote()`
- c0169 ..> c0091: `begin_cleanup_cycle() calls clear()`
- c0169 ..> c0148: `_dispose() calls run_command()`
- c0169 ..> c0148: `_network_git() calls run_command()`
- c0169 ..> c0148: `_read_git() calls run_command()`
- c0169 ..> c0148: `ensure() calls run_command()`
- c0169 --> c0150: `field cleanup_defaults`
- c0169 ..> c0150: `ensure() constructs FactoryError`
- c0169 ..> c0159: `ensure() calls check_watch_stop()`
- c0169 ..> c0169: `_disposal_state() calls _repository_entries()`
- c0169 ..> c0169: `_disposal_state() calls _validate_disposal_origin()`
- c0169 ..> c0169: `_disposal_state() calls _validate_disposal_path()`
- c0169 ..> c0169: `_disposal_state() calls _validate_disposal_refs()`
- c0169 ..> c0169: `_disposal_state() calls _validate_registered_worktree()`
- c0169 ..> c0169: `_dispose() calls _disposal_state()`
- c0169 ..> c0169: `_dispose() calls _network_git()`
- c0169 ..> c0169: `_dispose() calls _network_read()`
- c0169 ..> c0169: `_dispose() calls _read_git()`
- c0169 ..> c0169: `_dispose() calls _repository_entries()`
- c0169 ..> c0169: `_dispose() calls _verify_local_ref_absent()`
- c0169 ..> c0169: `_inspect() calls _read_git()`
- c0169 ..> c0169: `_inspect() calls _repository_entries()`
- c0169 ..> c0169: `_inspect() calls _validate_registered_worktree()`
- c0169 ..> c0169: `_network_git() calls _read_git()`
- c0169 ..> c0169: `_network_read() calls _network_git()`
- c0169 ..> c0169: `_remote_default() calls _network_read()`
- c0169 ..> c0169: `_repository_entries() calls _read_git()`
- c0169 ..> c0169: `_validate_common_directory() calls _read_git()`
- c0169 ..> c0169: `_validate_disposal_origin() calls _read_git()`
- c0169 ..> c0169: `_validate_disposal_path() calls _read_git()`
- c0169 ..> c0169: `_validate_disposal_refs() calls _read_git()`
- c0169 ..> c0169: `_validate_disposal_refs() calls _remote_default()`
- c0169 ..> c0169: `_validate_registered_worktree() calls _validate_common_directory()`
- c0169 ..> c0169: `_validate_registered_worktree() calls _validate_registration()`
- c0169 ..> c0169: `_validate_registered_worktree() calls _validate_target_identity()`
- c0169 ..> c0169: `_validate_target_identity() calls _read_git()`
- c0169 ..> c0169: `_verify_local_ref_absent() calls _read_git()`
- c0169 ..> c0169: `_verify_removed() calls _repository_entries()`
- c0169 ..> c0169: `dispose() calls _dispose()`
- c0169 ..> c0169: `ensure() calls _inspect()`
- c0169 ..> c0169: `inspect() calls _inspect()`
- c0169 ..> c0169: `repository_identity() calls _read_git()`
- c0169 ..> c0169: `target_branch() calls _read_git()`
- c0169 ..> c0169: `verify_removed() calls _verify_removed()`
- c0169 ..> c0170: `_repository_entries() calls _worktree_entries()`
- c0169 ..> c0172: `_disposal_state() constructs WorktreeProblem`
- c0169 ..> c0172: `_dispose() constructs WorktreeProblem`
- c0169 ..> c0172: `_inspect() constructs WorktreeProblem`
- c0169 ..> c0172: `_network_read() constructs WorktreeProblem`
- c0169 ..> c0172: `_repository_entries() constructs WorktreeProblem`
- c0169 ..> c0172: `_validate_common_directory() constructs WorktreeProblem`
- c0169 ..> c0172: `_validate_disposal_origin() constructs WorktreeProblem`
- c0169 ..> c0172: `_validate_disposal_path() constructs WorktreeProblem`
- c0169 ..> c0172: `_validate_disposal_refs() constructs WorktreeProblem`
- c0169 ..> c0172: `_validate_registration() constructs WorktreeProblem`
- c0169 ..> c0172: `_validate_target_identity() constructs WorktreeProblem`
- c0169 ..> c0172: `_verify_local_ref_absent() constructs WorktreeProblem`
- c0169 ..> c0172: `_verify_removed() constructs WorktreeProblem`
- c0169 ..> c0172: `dispose() constructs WorktreeProblem`
- c0169 ..> c0173: `_read_git() constructs WorktreeReadError`
- c0169 ..> c0173: `ensure() constructs WorktreeReadError`
- c0169 ..> c0173: `inspect() constructs WorktreeReadError`
- c0169 ..> c0173: `repository_identity() constructs WorktreeReadError`
- c0169 ..> c0173: `target_branch() constructs WorktreeReadError`
- c0169 ..> c0173: `verify_removed() constructs WorktreeReadError`
- c0172 ..> c0002: `__init__() calls __init__()`
- c0172 --|> c0150: `inherits`
- c0173 --|> c0150: `inherits`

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
- Type12: `Iterable[str | None]`
- Type13: `Path | str | None`
- Type14: `str | Path | None`
- Type15: `Mapping[str, str] | None`
- Type16: `_ConnectProcess | None`
- Type17: `asyncio.Lock | None`
- Type18: `asyncio.AbstractEventLoop | None`
- Type19: `asyncio.StreamReader | None`
- Type20: `dict[str, Any]`
- Type21: `tuple[bool, Any]`
- Type22: `dict[str, Any] | None`
- Type23: `float | None`
- Type24: `str | Path`
- Type25: `tuple[int, list[dict[str, Any]]]`
- Type26: `tuple[int, set[str], list[dict[str, Any]]]`
- Type27: `AsyncIterator[dict[str, Any]]`
- Type28: `Callable[[], Coroutine[Any, Any, T]]`
- Type29: `dict[str, str | int]`
- Type30: `list[dict[str, Any]]`
- Type31: `Path | None`
- Type32: `tuple[str, ...]`
- Type33: `tuple[Path, ...]`
- Type34: `Mapping[str, str]`
- Type35: `tuple[tuple[str, ...], tuple[Path, ...]]`
- Type36: `tuple[str | None, str | None]`
- Type37: `tuple[str, str]`
- Type38: `tuple[Path | None, Path | None]`
- Type39: `tuple[Path, Path, Path | None]`
- Type40: `tuple[str, dict | None]`
- Type41: `tuple[int, bool] | None`
- Type42: `Callable[[], None] | None`
- Type43: `tuple[subprocess.Popen, int, int, int]`
- Type44: `tuple[bool, bool]`
- Type45: `tuple[int, bool]`
- Type46: `dict[str, object]`
- Type47: `tuple[Path, str]`
- Type48: `tuple[str, dict | None, str | None, str | None, bool]`
- Type49: `tuple[Path, Path, str]`
- Type50: `tuple[bool, str | None]`
- Type51: `list[str] | None`
- Type52: `tuple[int, str, str]`
- Type53: `HerdrClient | None`
- Type54: `HerdrTarget | None`
- Type55: `EventLogTailer | None`
- Type56: `HerdrError | None`
- Type57: `tuple[dict[str, str], str, str, list[str]]`
- Type58: `asyncio.Task[bytes] | None`
- Type59: `tuple[int | None, str | None]`
- Type60: `tuple[Path, Path, EventLogTailer]`
- Type61: `FactoryError | None`
- Type62: `Callable[[ForgetfulConnection, str | None], dict[str, str]]`
- Type63: `Callable[[ForgetfulConnection], list[str]]`
- Type64: `dict[tuple[str, Path], list[str]]`
- Type65: `bool | None`
- Type66: `list[str | None]`
- Type67: `Sequence[str | None]`
- Type68: `dict[str, Path]`
- Type69: `tuple[str, str | None, str | None, str, str | None, str | None]`
- Type70: `dict[str, bytes]`
- Type71: `dict[Path, None]`
- Type72: `frozenset[tuple[int, int]]`
- Type73: `Callable[[str], bool]`
- Type74: `Callable[[str], None]`
- Type75: `tuple[str, ...] | list[str]`
- Type76: `socket.socket | None`
- Type77: `DiscordSettings | None`
- Type78: `RuntimeSettings | None`
- Type79: `AgentShellOwner | HerdrForemanOwner`
- Type80: `tuple[str | None, ...]`
- Type81: `tuple[str | None, ...] | Callable[[], tuple[str | None, ...]]`
- Type82: `DiscordLink | None`
- Type83: `bytes | None`
- Type84: `tuple[str | None, ...] | list[str]`
- Type85: `tuple[FactoryConfiguration, InitialAgentChoices]`
- Type86: `list[Path] | None`
- Type87: `ForgetfulConnection | None`
- Type88: `list[str] | tuple[str, ...]`
- Type89: `int | dict`
- Type90: `list[str | None] | None`
- Type91: `int | dict | str`
- Type92: `WatchLog | None`
- Type93: `BaseException | None`
- Type94: `Callable[[WatchLog], None]`
- Type95: `FactoryConfiguration | None`
- Type96: `tuple[int, int]`
- Type97: `Iterator[PlainWatchObservation | None]`
- Type98: `tuple[RepositoryReference, ...]`
- Type99: `tuple[int, ...] | None`
- Type100: `'CleanupSet'`
- Type101: `ChatChannel | None`
- Type102: `dict[int, int]`
- Type103: `tuple | None`
- Type104: `dict[str, set[int]]`
- Type105: `tuple[dict, dict] | None`
- Type106: `dict[int, list[dict]]`
- Type107: `list[dict] | None`
- Type108: `list[CompletedWork] | None`
- Type109: `CleanupState | None`
- Type110: `Callable[[str], str]`
- Type111: `Callable[[ForgetfulConnection], Sequence[ToolInstaller]]`
- Type112: `Callable[[list[str]], None]`
- Type113: `Callable[[str, str], bool]`
- Type114: `dict[str, RepositoryReference]`
- Type115: `dict[TicketSource, tuple[Label, ...]]`
- Type116: `Callable[[], FactoryConfiguration | None]`
- Type117: `tuple[ToolInstaller | None, str | None]`
- Type118: `tuple[list[dict], list[dict]]`
- Type119: `tuple[Ticket, dict] | None`
- Type120: `Ticket | None`
- Type121: `tuple[int, ...]`
- Type122: `Callable[[], Launch]`
- Type123: `Callable[[], bool]`
- Type124: `Callable[[str, BaseException | None], None]`
- Type125: `tuple[set[str], bool]`
- Type126: `dict[TicketSource, tuple[Ticket, ...]]`
- Type127: `tuple[TicketSource, ...]`
- Type128: `tuple[Ticket, ...]`
- Type129: `dict[str, Ticket]`
- Type130: `BlockedWork | None`
- Type131: `tuple[Ticket, ...] | None`
- Type132: `dict[str, BlockedWork]`
- Type133: `dict[TicketSource, int]`
- Type134: `Callable[[], dict | None]`
- Type135: `tuple[Label, ...]`
- Type136: `list[tuple[int, str, str]]`
- Type137: `dict[str, list[str] | FactoryError]`
- Type138: `tuple[Path, list[dict]]`
- Type139: `tuple[Path, Path] | None`
- Type140: `tuple[Path, Path, dict | None]`

## Signature key

- Signature1: `runForgetful(workspace: unknown, config: unknown, machine: unknown, exe: unknown,
  toolName: unknown, toolArgs: unknown) unknown`
- Signature2: `renderFleetMember(t: unknown, member: unknown, paneList: unknown, agentList: unknown)
  unknown`
- Signature3: `renderWorkspaceBody(t: unknown, active: unknown, paneList: unknown, agentList:
  unknown) unknown`
- Signature4: `validateSafeString(value: unknown, field: unknown, { allowLeadingDash = false } = {}:
  unknown) unknown`
- Signature5: `groupTerminalsByWorkspace(live: unknown, byAddr: unknown, spaceById: unknown,
  allowedWorkspaces: unknown) unknown`
- Signature6: `appendFleetNode(term: unknown, depth: unknown, prefix: unknown, childrenOf: unknown,
  seen: unknown, fleet: unknown) unknown`
- Signature7: `discoverWorkspaces(terminalList = []: unknown, spaceList = []: unknown,
  trustedWorkspaces = null: unknown) unknown`
- Signature8: `resolveExecutablePath(workspace: unknown, configured: unknown, userHome = "":
  unknown) unknown`
- Signature9: `buildForgetfulCommand(workspace: unknown, config: unknown, toolName: unknown,
  toolArgs: unknown, resolvedExe: unknown) unknown`
- Signature10: `openTerminal(address: unknown, { paneList = panes(), agentList = agents() } = {}:
  unknown) unknown`
- Signature11: `+interact(session: unknown, reader: unknown, reply: unknown, name: unknown,
  deadlines: unknown, persistent: unknown, startup_warning: unknown, replies: unknown) None`
- Signature12: `+send_line(session: unknown, line: unknown, reply: unknown, deadlines: unknown,
  persistent: unknown) bool`
- Signature13: `+open_session(state: unknown, shell: unknown, resources_type: unknown, config:
  unknown, reply: unknown, opened: unknown) None`
- Signature14: `+replace_failed_exit_task(state: unknown, exit_task: unknown, session: unknown,
  config: unknown, reply: unknown, failed: unknown) unknown`
- Signature15: `+supervise_session(state: unknown, reader: unknown, config: unknown, reply: unknown)
  None`
- Signature16: `-_remove_control_socket(server: unknown, endpoint: unknown, socket_identity:
  unknown) None`
- Signature17: `-_cleanup(server: unknown, endpoint: unknown, socket_identity: unknown, observer:
  unknown, disconnected: unknown) None`
- Signature18: `+main(workspace: unknown, python: unknown, directory: unknown, endpoint: unknown,
  handover: unknown) unknown`
- Signature19: `-__init__(workspace: Path, python: str, deadlines: AgentShellLifecycleDeadlines,
  host: SessionHost) unknown`
- Signature20: `+start_owner(workspace: Path, python: str, environment: dict, launch: dict,
  deadlines: AgentShellLifecycleDeadlines, host: SessionHost) dict`
- Signature21: `-__init__(python: str, environment: dict[str, str] | None, resources: dict | None,
  prompt: str | None, cwd: str | None, model: str | None, effort: str | None, deadlines:
  AgentShellLifecycleDeadlines, host: SessionHost, channel: Channel, replies: bool, output:
  Callable[[str], None] | None) unknown`
- Signature22: `-__init__(workspace: Path | str | None, session: str | None, hc_executable: str |
  Path | None, env: Mapping[str, str] | None, request_timeout: float) None`
- Signature23: `-_build_run_params(argv: Sequence[str], cwd: str | Path, env: dict[str, str] | None,
  name: str | None, labels: dict[str, str] | None, parent: str | None, no_parent: bool, no_notify:
  bool) dict[str, Any]`
- Signature24: `+run_terminal(argv: Sequence[str], cwd: str | Path, env: dict[str, str] | None,
  name: str | None, labels: dict[str, str] | None, parent: str | None, no_parent: bool, no_notify:
  bool) HerdrTarget`
- Signature25: `+send_text(target: HerdrTarget, text: str, force: bool, if_status: str | None, wait:
  bool, wait_timeout: float | None, caller: str | None) dict[str, Any]`
- Signature26: `+run_terminal_sync(argv: Sequence[str], cwd: str | Path, env: dict[str, str] | None,
  name: str | None, labels: dict[str, str] | None, parent: str | None, no_parent: bool, no_notify:
  bool) HerdrTarget`
- Signature27: `+send_text_sync(target: HerdrTarget, text: str, force: bool, if_status: str | None,
  wait: bool, timeout: float | None, caller: str | None) dict[str, Any]`
- Signature28: `-_resolve_agent_type(explicit_harness: object, default_harness: str | None,
  explicit_model: object, default_model: str | None) str | None`
- Signature29: `-_resolve_model_and_effort(raw: dict, same_as_default: bool, default_model: str |
  None, default_effort: str | None) tuple[str | None, str | None]`
- Signature30: `-_load_role_dir(role_dir: Path, environment: Mapping[str, str], require_model: bool,
  agent_json_path: Path | None) RoleDefinition`
- Signature31: `-_probe_hc_terminal(workspace: Path, terminal_id: str, environment: Mapping[str,
  str], session: str | None) dict | None`
- Signature32: `-_inspect_previous_terminal(workspace: Path, prev_tid: str, environment:
  Mapping[str, str], session: str | None) tuple[str, dict | None]`
- Signature33: `-_verify_parent_record(workspace: Path, parent_tid: str, core_id: object,
  environment: Mapping[str, str]) tuple[int, bool] | None`
- Signature34: `-_lookup_parent_terminal_policy(workspace: Path, environment: Mapping[str, str],
  current_snapshot: dict | None, expected_core_id: str | None) tuple[int, bool] | None`
- Signature35: `-_record_terminal_policy(workspace: Path, environment: Mapping[str, str], depth:
  int, can_delegate: bool, role_name: str, session_id: str, hc_snapshot: dict | None) None`
- Signature36: `-_scoped_environment(base_env: Mapping[str, str], workspace: Path, role:
  RoleDefinition, launch_cwd: Path, session_id: str, child_depth: int, is_root: bool, events_file:
  str | None, osc_target: str | None, session_file: str | None) dict[str, str]`
- Signature37: `-_role_guidance_text(role: RoleDefinition, launch_cwd: Path,
  include_local_agents_md: bool, include_append_system: bool) str`
- Signature38: `-_append_pi_isolation_flags(command: list[str], role: RoleDefinition, launch_cwd:
  Path, env: dict[str, str]) None`
- Signature39: `-_build_pi_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path, env:
  dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None)
  list[str]`
- Signature40: `-_build_claude_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path, _env:
  dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None)
  list[str]`
- Signature41: `-_build_codex_command(role: RoleDefinition, launch_cwd: Path, _hook_dir: Path, _env:
  dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None)
  list[str]`
- Signature42: `-_prepare_opencode_config(role: RoleDefinition, launch_cwd: Path, plugin: Path, env:
  dict[str, str]) str`
- Signature43: `-_build_opencode_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path,
  env: dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str |
  None) list[str]`
- Signature44: `-_build_antigravity_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path,
  _env: dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str |
  None) list[str]`
- Signature45: `-_run_subprocess(command: list[str], cwd: Path, env: dict[str, str], role_name: str,
  on_ready: Callable[[], None] | None) int`
- Signature46: `-_maybe_fire_pty_ready(on_ready: Callable[[], None] | None, ready_fired: bool,
  ready_deadline: float, process: subprocess.Popen) bool`
- Signature47: `-_should_stop_pty(process: subprocess.Popen, pending_to_master: bytearray, master:
  int) bool`
- Signature48: `-_pump_agy_pty_step(master: int, stdin_fd: int, stdout_fd: int, pending_to_master:
  bytearray, stdin_open: bool, osc_target: str | None, wait_step: float) tuple[bool, bool]`
- Signature49: `-_pump_agy_pty(process: subprocess.Popen, master: int, stdin_fd: int, stdout_fd:
  int, osc_target: str | None, on_ready: Callable[[], None] | None) tuple[int, bool]`
- Signature50: `-_run_agy_pty(command: list[str], cwd: Path, env: dict[str, str], role_name: str,
  osc_target: str | None, on_ready: Callable[[], None] | None) int`
- Signature51: `-_resolve_current_depth(resolved_ws: Path, effective_env: Mapping[str, str],
  current_tid: str, current_hc_snapshot: dict | None, hc_parent_id: str | None, expected_core: str |
  None) int`
- Signature52: `-_resolve_delegation_depth(resolved_ws: Path, effective_env: Mapping[str, str],
  is_root: bool, current_tid: str, current_hc_snapshot: dict | None, hc_parent_id: str | None,
  expected_core: str | None) int`
- Signature53: `-_check_previous_terminal_liveness(resolved_ws: Path, resume_id: str, saved_session:
  dict, current_tid: str, effective_env: Mapping[str, str]) None`
- Signature54: `-_validate_resumed_session(resolved_ws: Path, resume_id: str | None, saved_session:
  dict | None, role: RoleDefinition, current_tid: str, effective_env: Mapping[str, str]) None`
- Signature55: `-_resolve_launch_cwd(cwd: Path | None, resume_id: str | None, saved_session: dict |
  None, role: RoleDefinition, resolved_ws: Path) Path`
- Signature56: `-_write_initial_session_record(resolved_ws: Path, session_id: str, resume_id: str |
  None, saved_session: dict | None, role: RoleDefinition, launch_cwd: Path, current_tid: str,
  current_hc_snapshot: dict | None) tuple[Path, str]`
- Signature57: `-_build_post_spawn_ready_callback(role: RoleDefinition, events_path: str | None,
  osc_target: str | None, session_id: str, prompt: str | None) Callable[[], None] | None`
- Signature58: `-_execute_role_command(role: RoleDefinition, launch_cwd: Path, child_env: dict[str,
  str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None,
  events_path: str | None, osc_target: str | None, session_id: str) int`
- Signature59: `-_prepare_locked_session(resolved_ws: Path, session_id: str, resume_id: str | None,
  role: RoleDefinition, cwd: Path | None, current_tid: str, current_hc_snapshot: dict | None,
  effective_env: Mapping[str, str]) tuple[Path, Path, str]`
- Signature60: `+launch_role(role_arg: str, workspace: Path | None, cwd: Path | None, auto_approve:
  bool, events_file: str | None, resume_id: str | None, prompt: str | None, root: bool, environment:
  Mapping[str, str]) int`
- Signature61: `-_handle_claude_hook(payload: dict, events_file: str | None, osc_target: str | None,
  session_file: str | None) None`
- Signature62: `-_handle_codex_hook(payload: dict, events_file: str | None, osc_target: str | None,
  session_file: str | None) None`
- Signature63: `-_handle_antigravity_hook(payload: dict, events_file: str | None, osc_target: str |
  None, session_file: str | None) str`
- Signature64: `-_run_discovery(command: list[str], cwd: Path, environment: Mapping[str, str],
  harness: str, term_grace: float, input_data: str | None, timeout: float) tuple[int, str, str]`
- Signature65: `+list_native_models(harness: str, cwd: Path, environment: Mapping[str, str],
  term_grace: float) list[str]`
- Signature66: `-__init__(workspace: Path, python: str, deadlines: AgentShellLifecycleDeadlines,
  host: SessionHost) None`
- Signature67: `-_spawn_foreman_target(argv: list[str], launch_cwd: str, session_name: str, labels:
  dict[str, str], disconnected: asyncio.Task[bytes]) HerdrTarget`
- Signature68: `-_complete_handover(writer: asyncio.StreamWriter, disconnected: asyncio.Task[bytes])
  None`
- Signature69: `-_cleanup(server: unknown, endpoint: Path, socket_identity: unknown, disconnected:
  asyncio.Task[bytes] | None) None`
- Signature70: `+start_herdr_owner(workspace: Path, python: str, environment: dict[str, str],
  launch: dict, deadlines: AgentShellLifecycleDeadlines, host: SessionHost) dict`
- Signature71: `+subprocess_popen_owner(workspace: Path, python: str, child_fd: int, log: unknown,
  environment: dict[str, str]) unknown`
- Signature72: `+main(workspace: Path, python: str, directory: Path, endpoint: Path, handover:
  socket.socket) None`
- Signature73: `+foreman_argv(workspace: Path, python: str, environment: Mapping[str, str] | None,
  events_path: Path, cwd: str | None, prompt: str | None) list[str]`
- Signature74: `-__init__(workspace: Path, python: str, environment: dict[str, str] | None, prompt:
  str | None, cwd: str | None, deadlines: AgentShellLifecycleDeadlines, host: SessionHost, channel:
  Channel, replies: bool, output: Callable[[str], None] | None, **_unused_launch: object) None`
- Signature75: `-__init__(workspace: Path, term_grace: float, role_environment:
  Callable[[ForgetfulConnection, str | None], dict[str, str]], missing_tools:
  Callable[[ForgetfulConnection], list[str]], runtime_kind: str) unknown`
- Signature76: `+validate_setup(connection: ForgetfulConnection, include_home_system_prompt: bool,
  include_memory_extension: bool, foreman_agent_file: str | None) None`
- Signature77: `-_validate_role_catalog(connection: ForgetfulConnection, role_name: str, harness:
  str, model: str, label: str) None`
- Signature78: `-_validate_herdr_role_catalogs(choices: InitialAgentChoices, connection:
  ForgetfulConnection) None`
- Signature79: `+prepare_roles(choices: InitialAgentChoices, execution_enabled: bool, repositories:
  Sequence[str], connection: ForgetfulConnection) None`
- Signature80: `+validate_worker_models(choices: InitialAgentChoices, repositories: Sequence[str],
  connection: ForgetfulConnection) None`
- Signature81: `-_resolve_owner_and_research_choices(choices: unknown, foreman_harness: str,
  foreman_effort: str | None) tuple[str, str | None, str | None, str, str | None, str | None]`
- Signature82: `-_write_agent(name: unknown, agent_type: unknown, model: unknown, effort: unknown,
  description: unknown, children: unknown, resources: unknown) unknown`
- Signature83: `-_inherited_effort(harness: str, explicit_effort: str | None, fallback_harness: str,
  fallback_effort: str | None) str | None`
- Signature84: `+plan_update(directory: Path, include_agentshell: bool, include_pi_forgetful: bool)
  ResourceUpdate`
- Signature85: `-_validate_single_worker(configuration: InitialAgentChoices, role: str,
  allow_effortless: bool) None`
- Signature86: `-_validate_non_pi_research(configuration: InitialAgentChoices, owner_harness: str,
  effective_owner_effort: str | None) None`
- Signature87: `+validate_initial_agents(configuration: InitialAgentChoices, allow_non_pi_owners:
  bool) None`
- Signature88: `-__init__(settings: DiscordSettings, env_file: Path, explicit_env_file: bool, warn:
  Callable[[str], None], command: tuple[str, ...] | list[str], environment: Mapping[str, str],
  close_wait: float) unknown`
- Signature89: `+build_owner(workspace: Path, python: str, deadlines: DeadlinePolicy, runtime:
  RuntimeSettings | None) AgentShellOwner | HerdrForemanOwner`
- Signature90: `+build_tools(workspace: Path, connection: ForgetfulConnection, term_grace: float,
  runtime: RuntimeSettings | None, harnesses: tuple[str | None, ...], foreman_agent_file: str |
  None) unknown`
- Signature91: `+build_team(workspace: Path, term_grace: float, runtime: RuntimeSettings | None,
  foreman_agent_file: str | None) PiAgentTeam`
- Signature92: `+build_initialiser(workspace: Path, deadlines: DeadlinePolicy, runtime:
  RuntimeSettings | None, harnesses: tuple[str | None, ...] | Callable[[], tuple[str | None, ...]])
  InitialiseFactory`
- Signature93: `+build_watcher(python: str, config: FactoryConfiguration, workspace: Path, terminal:
  unknown, deadlines: DeadlinePolicy, observation: unknown, warn: Callable[[str], None],
  chat_interval: float, pi_output: Callable[[str], None] | None) WatchFactory`
- Signature94: `+prepare_foreman_launch(config: FactoryConfiguration, workspace: Path, complete:
  unknown, term_grace: float) unknown`
- Signature95: `+build_watch_status(workspace: Path, python: str, deadlines: DeadlinePolicy,
  runtime: RuntimeSettings | None) WatchStatus`
- Signature96: `+build_start_foreman(workspace: Path, python: str, deadlines: DeadlinePolicy,
  runtime: RuntimeSettings | None) StartForeman`
- Signature97: `-__init__(application: InitialiseFactory, args: argparse.Namespace, is_herdr: bool,
  active: list[str | None]) None`
- Signature98: `-_confirm_discovered_repositories(application: InitialiseFactory, workspace: Path)
  list[Path]`
- Signature99: `-_configure_new_factory(application: InitialiseFactory, workspace: Path, args:
  argparse.Namespace, paths: list[Path] | None, connection: ForgetfulConnection, home: str | None,
  runtime: RuntimeSettings | None, foreman_harness: str) tuple[FactoryConfiguration,
  InitialAgentChoices]`
- Signature100: `-_check_existing_connection(args: argparse.Namespace, existing:
  ForgetfulConnection, executable: str | None) None`
- Signature101: `-_connection(args: argparse.Namespace, workspace: Path, existing:
  ForgetfulConnection | None) ForgetfulConnection`
- Signature102: `-_prepare_foreman(application: unknown, connection: unknown, args: unknown,
  prepared: unknown) unknown`
- Signature103: `-_select_model(application: unknown, connection: unknown, home: str | None,
  requested: str | None, owner: str | None, harness: str, cwd: Path | None) str`
- Signature104: `-_select_project(application: InitialiseFactory, connection: ForgetfulConnection,
  workspace: Path) int`
- Signature105: `-_owner_choices(args: argparse.Namespace, choices: InitialAgentChoices)
  InitialAgentChoices`
- Signature106: `-_research_choices(args: argparse.Namespace, config: InitialAgentChoices)
  InitialAgentChoices`
- Signature107: `-_prompt_herdr_owner(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature108: `-_prompt_herdr_research(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature109: `-_prompt_herdr_coordinators(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature110: `-_prompt_coordinator_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, is_herdr: bool) InitialAgentChoices`
- Signature111: `-_foreman_memory_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, connection: ForgetfulConnection, is_herdr: bool) InitialAgentChoices`
- Signature112: `-_worker_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, is_herdr: bool) InitialAgentChoices`
- Signature113: `-_complete_setup(application: InitialiseFactory, config: FactoryConfiguration,
  workspace: Path, login: bool, initial: bool) None`
- Signature114: `-_finish_existing_setup(application: InitialiseFactory, config:
  FactoryConfiguration, args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int |
  dict`
- Signature115: `-_discover_worker_models(harness: unknown, role: unknown, application:
  InitialiseFactory, args: argparse.Namespace, workspace: Path, state: _InitialSetupState, is_herdr:
  bool, ensure_harness: unknown) unknown`
- Signature116: `-_validate_initial_model(application: InitialiseFactory, args: argparse.Namespace,
  choices: InitialAgentChoices, home: str | None, workspace: Path, state: _InitialSetupState,
  is_herdr: bool) FactoryConfiguration`
- Signature117: `-_finalize_initial_setup(application: InitialiseFactory, args: argparse.Namespace,
  config: FactoryConfiguration, workspace: Path, deadlines: DeadlinePolicy, memory_enabled: bool)
  int | dict`
- Signature118: `-_start_initial_setup(application: InitialiseFactory, args: argparse.Namespace,
  workspace: Path, paths: list[Path] | None, deadlines: DeadlinePolicy, runtime: RuntimeSettings |
  None, harnesses_holder: list[str | None] | None) int | dict`
- Signature119: `-_initialise_locked(args: argparse.Namespace, workspace: Path, deadlines:
  DeadlinePolicy) int | dict | str`
- Signature120: `-_launch_setup_foreman(application: unknown, config: unknown, workspace: unknown,
  args: unknown, deadlines: unknown) unknown`
- Signature121: `-_refresh_role_runtime(workspace: Path, is_herdr: bool, no_install: bool,
  term_grace: float) None`
- Signature122: `+update_resources(args: argparse.Namespace, workspace: Path, deadlines:
  DeadlinePolicy) None`
- Signature123: `-__init__(code: str, diagnostic: str, plan_id: int | None, plan_ids: tuple[int,
  ...] | None, task_ids: tuple[int, ...] | None, candidate_task_ids: tuple[int, ...] | None, paths:
  tuple[str, ...], cause: str | None) unknown`
- Signature124: `+send(subject: str, error: FactoryError, scope: str, code: str, retry: str,
  identities: unknown) None`
- Signature125: `-__init__(records: FactoryRecords, worktrees: Worktrees, receipts: CleanupReceipts,
  ticketing: Ticketing) unknown`
- Signature126: `-_finish_plans(done: list[CompletedWork], references: dict[str, set[int]], alerts:
  WatcherAlerts) bool`
- Signature127: `-_claim_indexes(inventory: list[dict], plans: list[dict], tasks: dict[int,
  list[dict]], identities: dict[str, str], alerts: WatcherAlerts) tuple[dict, dict] | None`
- Signature128: `-_dispose(work: CompletedWork, mapping: dict, claims: dict, references: dict,
  identities: dict[str, str], alerts: WatcherAlerts, report: unknown) bool`
- Signature129: `-_mapping_identity(plan_id: int, reference: str, mapping: dict, workspace: str |
  None) CleanupSet`
- Signature130: `+agree_definition_of_done(agreement: AgreementStore, config: FactoryConfiguration,
  ask: Callable[[str], str], say: Callable[[str], None]) bool`
- Signature131: `-__init__(planning: PlanStore, workspace: Path, config: FactoryConfiguration,
  repositories: LocalRepositories, forge: Forge, ticketing: Ticketing) unknown`
- Signature132: `-__init__(tracking: Ticketing, storage: ConfigurationStore, repositories:
  LocalRepositories, forge: Forge, team: AgentTeam, planning: PlanningSetup, tools:
  Callable[[ForgetfulConnection], Sequence[ToolInstaller]]) unknown`
- Signature133: `+prepare_foreman(connection: ForgetfulConnection, install: Callable[[list[str]],
  None], confirm: Callable[[str, str], bool]) None`
- Signature134: `-__init__(planning: PlanStore, worktrees: Worktrees, workspace: Path, config:
  FactoryConfiguration, repositories: LocalRepositories, forge: Forge, ticketing: Ticketing)
  unknown`
- Signature135: `-_setup_ownership(plan_id: int, issue: Ticket, context: dict, initial_mappings:
  list[dict]) tuple[list[dict], list[dict]]`
- Signature136: `-_create_ownership(plan_id: int, external_ref: str, context: dict, mappings:
  list[dict]) list[dict]`
- Signature137: `-_validate_recovery_candidates(owners: list[dict], current_ids: tuple[int, ...],
  known_ids: tuple[int, ...] | None) None`
- Signature138: `-_ensure_validated_mapping(repository: RepositoryReference, mapping: dict,
  recorded: bool) None`
- Signature139: `-__init__(lease: WatchLease, owner: PersistentForeman, channel: Channel, prepare:
  Callable[[], Launch]) unknown`
- Signature140: `-__init__(tracking: Ticketing, terminal: ForemanTerminal, scaffold: ScaffoldIssue,
  cleanup: CleanupCompleted, chat: ChatChannel | None, chat_interval: float) unknown`
- Signature141: `+run(config: FactoryConfiguration, workspace: Path, interval: float,
  choose_existing: Callable[[], bool], report: Callable[[str], None], report_error: Callable[[str,
  BaseException | None], None]) None`
- Signature142: `-_watch(config: FactoryConfiguration, interval: float, existing: bool, report:
  Callable[[str], None], report_error: Callable[[str, BaseException | None], None]) None`
- Signature143: `-_remember_inventory_candidate(reference: str, plan_ids: list[int], state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature144: `-_recover_work(subject: str, work: BlockedWork, state: _WatchState, alerts:
  WatcherAlerts, report: Callable[[str], None]) _WorkAction`
- Signature145: `-_handle_recovery_repository_problem(work: BlockedWork, error: RepositoryProblem,
  state: _WatchState, alerts: WatcherAlerts) None`
- Signature146: `-_handle_recovery_read_problem(work: BlockedWork, error: ScaffoldReadProblem,
  alerts: WatcherAlerts) None`
- Signature147: `-_complete_recovery(subject: str, work: BlockedWork, result: tuple[Ticket, dict] |
  None, state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) None`
- Signature148: `-_read_sources(sources: tuple[TicketSource, ...], config: FactoryConfiguration,
  existing: bool, state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None])
  dict[TicketSource, tuple[Ticket, ...]]`
- Signature149: `-_process_sources(current: dict[TicketSource, tuple[Ticket, ...]], config:
  FactoryConfiguration, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature150: `-_process_source(source: TicketSource, issues: tuple[Ticket, ...], repository:
  RepositoryReference, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature151: `-_baseline_source(source: TicketSource, issues: tuple[Ticket, ...], state:
  _WatchState, report: Callable[[str], None]) None`
- Signature152: `-_repository_for_source(config: FactoryConfiguration, source: TicketSource)
  RepositoryReference`
- Signature153: `-_include_pending_lookups(source: TicketSource, current: dict[str, Ticket],
  pending_lookup: dict[str, Ticket]) None`
- Signature154: `-_process_issues(issues: tuple[Ticket, ...], eligible: set[str], repository:
  RepositoryReference, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature155: `-_process_issue(issue: Ticket, eligible: set[str], repository: RepositoryReference,
  state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) _WorkAction`
- Signature156: `-_handle_intake_repository_problem(issue: Ticket, repository: RepositoryReference,
  error: RepositoryProblem, state: _WatchState, alerts: WatcherAlerts) None`
- Signature157: `-_handle_intake_read_problem(issue: Ticket, error: ScaffoldReadProblem, state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature158: `-_handle_intake_scaffold_problem(issue: Ticket, error: ScaffoldProblem, state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature159: `-_complete_intake(issue: Ticket, scaffold: dict | None, work: BlockedWork | None,
  state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) None`
- Signature160: `-_submit(issue: Ticket, scaffold: dict | None, seen: dict[str, str], report:
  Callable[[str], None], recovered: bool) None`
- Signature161: `-_read_issues(source: TicketSource, config: FactoryConfiguration, state:
  _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) tuple[Ticket, ...] | None`
- Signature162: `-__init__(plain: Callable[[], dict | None], owner: PersistentForeman, storage:
  ConfigurationStore, team: AgentTeam) unknown`
- Signature163: `+role_environment(workspace: Path, connection: ForgetfulConnection, pi_home: str |
  None, hidden: Iterable[str]) dict[str, str]`
- Signature164: `-__init__(workspace: Path, connection: ForgetfulConnection, execution_enabled:
  bool, term_grace: float) unknown`
- Signature165: `+run_install(args: list[str], cwd: Path, term_grace: float, interactive: bool,
  extra_env: dict[str, str] | None) str`
- Signature166: `+run_owned(args: list[str], cwd: Path, env: dict[str, str], login: bool, timeout:
  float | None, term_grace: float) str`
- Signature167: `-_validate_registered_worktree(root: Path, target: Path, branch: str, path: str,
  match: dict) None`
- Signature168: `-_disposal_state(repository: str, branch: str, path: str, remote: str,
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
- `Unresolved or out-of-scope base: ForgetfulFactoryMod -> View`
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
- `Unresolved or out-of-scope base: _RpcReplyError -> Exception`
- `Unresolved or out-of-scope base: _UncachedLoader -> importlib.machinery.SourceFileLoader`
- `Unresolved or out-of-scope base: _UnexpectedEof -> Exception`
- `Unresolved or out-of-scope base: _WorkAction -> Enum`
