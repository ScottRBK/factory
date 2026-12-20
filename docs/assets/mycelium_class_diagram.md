# Mermaid class diagrams

Declared types and signatures; unknown types are `unknown`. Receivers are omitted.
Fields are associations, not lifetime ownership. Calls are static heuristic estimates.
Members and connections within each view are uncapped.
Parallel arrows are summarized.
Cross-diagram relationships are retained in the complete relationship list.

Included: 178 boxes. Calls without in-scope endpoints: 0.

## Test filtering

Mode: exclude.
Saved detector version: 2.
Test paths: `tests`.
Keep paths: none.
Calls removed by test filtering: 7401. Type relationships removed: 152.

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
- `tests/test_agent_definitions.py`: 22 source occurrences (test-path).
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
- `tests/test_herdr_foreman_owner.py`: 74 source occurrences (test-path).
- `tests/test_herdr_forgetful_memory.py`: 23 source occurrences (test-path).
- `tests/test_herdr_launcher.py`: 68 source occurrences (test-path).
- `tests/test_herdr_lifecycle.py`: 70 source occurrences (test-path).
- `tests/test_herdr_mod.py`: 19 source occurrences (test-path).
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
        isWide() unknown
        logicalWidth() unknown
        onTick(cx: unknown) unknown
        activeWorkspace(workspaces: unknown) unknown
        loadCachedBoard(wsKey: unknown) unknown
        saveCachedBoard(board: unknown) unknown
        sessionsForWorkspace(wsKey: unknown) unknown
        resolveExecutable(Signature1)
        runForgetfulCli(Signature2)
        fetchHttpJson(url: unknown) unknown
        fetchPlansHttp(config: unknown) unknown
        fetchPlanTasksHttp(config: unknown, planId: unknown) unknown
        resolveClaimSessions(active: unknown, wsKey: unknown, tasksByPlan: unknown) unknown
        fetchViaHttp(Signature3)
        fetchViaCli(Signature4)
        loadSinglePlanTasks(active: unknown, planId: unknown, cx: unknown) unknown
        loadWorkspaceState(Signature5)
        refresh(Signature6)
        selectPlan(Signature7)
        toggleExpanded(key: unknown, cx: unknown) unknown
        renderSpinner(Signature8)
        renderAgentStatus(Signature9)
        renderTaskGlyph(t: unknown, task: unknown, planId: unknown) unknown
        renderBadge(t: unknown, text: unknown, color: unknown) unknown
        renderSegmentBar(Signature10)
        renderHeaderIconButton(Signature11)
        renderHeader(Signature12)
        renderWorkspaceTabs(t: unknown, workspaces: unknown, active: unknown) unknown
        renderErrorStrip(t: unknown) unknown
        renderLoadingSkeleton(t: unknown) unknown
        renderPlanListGlyphs(t: unknown, planId: unknown, planAgents: unknown) unknown
        renderClosedPlanRow(Signature13)
        renderOpenPlanRow(Signature14)
        renderAgentRow(Signature15)
        renderTaskRow(Signature16)
        renderSectionHeading(Signature17)
        renderPlanDetail(Signature18)
        renderWorkspaceStrip(Signature19)
        renderEmptyWorkspace(t: unknown) unknown
        renderPlanListItems(Signature20)
        renderLoadedBoard(Signature21)
        renderWorkspaceBody(Signature22)
        render(cx: unknown) unknown
    }
    class c0001["docs/herdr-mod/forgetful-factory/main.js"] {
        <<module>>
        trimTrailingSlashes(path: unknown) unknown
        clamp(min: unknown, value: unknown, max: unknown) unknown
        isUuid(value: unknown) unknown
        stopMouseDown(el: unknown) unknown
        stepTomlQuote(ch: unknown, state: unknown) unknown
        stripTomlComment(line: unknown) unknown
        parseTomlValue(raw: unknown) unknown
        validateSafeString(Signature23)
        validateForgetfulExecutable(raw: unknown) unknown
        isLoopbackHost(hostname: unknown) unknown
        validateServerUrl(raw: unknown) unknown
        restBase(serverUrl: unknown) unknown
        pickTransport(Signature24)
        parseTomlHeader(line: unknown) unknown
        extractForgetfulSection(tomlText: unknown) unknown
        buildForgetfulConfig(raw: unknown) unknown
        parseForgetfulToml(tomlText: unknown) unknown
        targetSignature(config: unknown) unknown
        workspaceKey(active: unknown) unknown
        inferRoleFromArgv(argv: unknown) unknown
        inferRole(term: unknown, depth: unknown) unknown
        inferMachine(term: unknown, spaceById: unknown) unknown
        readTermStatus(term: unknown) unknown
        readTermReport(term: unknown) unknown
        normalizeTrustedWorkspaces(trustedWorkspaces: unknown) unknown
        resolveWorkspaceForTerm(term: unknown, allByAddr: unknown) unknown
        groupTerminalsByWorkspace(Signature25)
        sortWorkspaceTerms(a: unknown, b: unknown) unknown
        findNearestLiveAncestor(term: unknown, liveMembers: unknown) unknown
        continueTreeLine(glyph: unknown) unknown
        nextTreeLead(lines: unknown, isLast: unknown) unknown
        appendFleetNode(Signature26)
        resolveLiveParentAddress(Signature27)
        buildSortedFleet(group: unknown, allByAddr: unknown) unknown
        discoverWorkspaces(Signature28)
        resolveExecutablePath(Signature29)
        buildForgetfulCommand(Signature30)
        tryParseForgetfulObject(text: unknown) unknown
        parseForgetfulJson(stdout: unknown) unknown
        worktreeSlug(externalRef: unknown) unknown
        shortExternalRef(externalRef: unknown) unknown
        extractIssueKey(externalRef: unknown) unknown
        sessionPath(workspace: unknown, uuid: unknown) unknown
        parseSession(text: unknown) unknown
        accumulateTask(counts: unknown, task: unknown) unknown
        summarizeTasks(tasks #61; #91;#93;: unknown) unknown
        isOpenPlan(plan: unknown) unknown
        isLiveTaskState(state: unknown) unknown
        isNotDoneTaskState(state: unknown) unknown
        recordPlanIndexEntry(Signature31)
        indexOpenPlans(openPlans: unknown, tasksByPlan: unknown) unknown
        resolveSessionMember(Signature32)
        recordTaskClaim(Signature33)
        selectSinglePlanClaim(claims: unknown) unknown
        readAssignedAgent(task: unknown) unknown
        collectPlanTaskClaims(Signature34)
        applyClaimLinks(Signature35)
        applyWorktreeLinks(nonRoots: unknown, slugPlan: unknown, links: unknown) unknown
        propagateUpward(nonRoots: unknown, childrenByParent: unknown, links: unknown) unknown
        propagateDownward(nonRoots: unknown, byAddr: unknown, links: unknown) unknown
        applyNameGuesses(Signature36)
        applyTaskHints(Signature37)
        correlate(Signature38)
        buildPlanAgentTree(members: unknown, links: unknown) unknown
        sortPlans(plans: unknown) unknown
        buildSegments(tasks: unknown, fallbackCount #61; 0: unknown) unknown
        pickDefaultOpenPlanId(visiblePlans: unknown, agentsByPlan: unknown) unknown
        buildBoard(Signature39)
        tickAction(Signature40)
        formatFreshness(now: unknown, fetchedAt: unknown) unknown
        openTerminal(Signature41)
        resolveActiveTabId(focusInfo: unknown, spaceList: unknown) unknown
        findSplitTargetPane(focusInfo: unknown, activeTabId: unknown, paneList: unknown) unknown
        dockModRight(Signature42)
        openModInTab(Signature43)
        floatModWindow(Signature44)
        readStorageJson(key: unknown, fallback: unknown) unknown
        writeStorageJson(key: unknown, value: unknown) unknown
        runPool(items: unknown, limit: unknown, worker: unknown) unknown
        programIcon(program: unknown, size: unknown, color: unknown) unknown
        planStatusColor(t: unknown, status: unknown) unknown
        alertStatusColor(t: unknown, status: unknown) unknown
        planRowBorderColor(t: unknown, attention: unknown, selected: unknown) unknown
        agentNameColor(t: unknown, guessed: unknown, isFocused: unknown) unknown
        taskTitleColor(t: unknown, task: unknown) unknown
        formatFilterLabel(showAllPlans: unknown, boardModel: unknown) unknown
        segmentColor(t: unknown, kind: unknown) unknown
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
        +interact(Signature45)
        +become_ready(session: unknown, name: unknown, deadlines: unknown) None
        +send_line(Signature46)
        +worker_exited(descriptor: unknown) None
        +resume_exit_observation(session: unknown) int
        +runtime() unknown
        +load_host(kind: str) unknown
        +validate_launch_config(config: unknown) None
        +build_shell(config: unknown) unknown
        +open_session(Signature47)
        +capture_worker(state: unknown, reply: unknown) None
        +replace_failed_exit_task(Signature48)
        +cancel_tasks(tasks: unknown) None
        +supervise_session(Signature49)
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
        -_remove_control_socket(Signature50)
        -_cleanup(Signature51)
        +run(handover: unknown, endpoint: unknown) unknown
    }
    class c0010["src/forgetful_factory/agents/adapters/agentshell/owner.py"] {
        <<module>>
        -_validate_target(target: unknown) None
        -_controller_event(line: bytes) dict
        -_watcher_request(line: bytes) dict
        -_acquire_owner_lock(directory: Path, workspace: Path) int
        -_prepare_owner_startup(workspace: Path) Type4
        +main(Signature52)
        -_report_startup_error(handover: unknown, error: unknown) None
        +entrypoint() None
    }
    class c0011["AgentShellOwner"] {
        <<class>>
        -__init__(Signature53)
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
        +start_owner(Signature54)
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
        -__init__(Signature55)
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
    class c0016["AgyPtyCompactionState"] {
        <<class>>
        +osc_target: Type3
        +compact_signal: Type12
        +compact_meta: Type12
        +compact_deadline_seconds: float
        +compacting: bool
        +compact_started_at: float
        +compact_tail: str
        +input_line: str
        +input_overflow: bool
        +esc_buf: str
        +last_stdin_at: float
        +last_submit_wall: float
        +signal_seen_at: Type13
        +compact_transcript: Type12
        +transcript_offset: int
        +transcript_remainder: bytes
        +last_checkpoint_poll: float
    }
    class c0017["src/forgetful_factory/agents/adapters/herdr/agy_compaction.py"] {
        <<module>>
        -_read_private_json_nofollow(path: Type12) Type5
        +write_private_json_atomic(path: Path, payload: dict) bool
        -_parse_transcript_usage(raw: str, fallback_index: int) Type14
        -_iter_lines_reversed_bounded(path: Path) list[str]
        +read_active_context_tokens(transcript_path: object) Type15
        -_parse_positive_int_env(name: str) Type1
        +parse_compact_deadline_env() float
        +record_stop_transcript(transcript_path: object) None
        -_already_requested(state_path: Type12, conv_id: object, step_index: int) bool
        -_publish_compaction_signal(record: dict, events_file: Type3, append_event: Type16) bool
        +maybe_signal_compaction(Signature56)
        -_stat_file_size_nofollow(path: Type12) int
        -_transcript_from_meta(meta_path: Type12) Type12
        +start_compacting(Signature57)
        +finish_compacting(state: AgyPtyCompactionState, emit_idle: Type18) None
        +check_compact_output(data: bytes, state: AgyPtyCompactionState, emit_idle: Type18) None
        -_read_appended_bytes(path: Path, offset: int) Type19
        -_bytes_have_checkpoint(data: bytes) bool
        +poll_compact_completion(state: AgyPtyCompactionState, emit_idle: Type18) None
        -_is_escape_complete(buf: str, ch: str) bool
        -_advance_escape_state(state: AgyPtyCompactionState, ch: str) Type3
        -_apply_plain_char(state: AgyPtyCompactionState, ch: str) None
        +consume_stdin_for_compact(data: bytes, state: AgyPtyCompactionState) Type20
        -_validate_child_signal(data: Type5, state: AgyPtyCompactionState) Type21
        +maybe_trigger_child_compact(Signature58)
    }
    class c0018["HarnessCliInstall"] {
        <<class>>
        -__init__(workspace: Path, harnesses: Type22) None
        +workspace: unknown
        +executables: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0019["src/forgetful_factory/agents/adapters/herdr/cli_install.py"] {
        <<module>>
        +required_harness_executables(harnesses: Type22) list[str]
    }
    class c0020["HerdrClient"] {
        <<class>>
        -__init__(Signature59)
        +workspace: unknown
        +session: unknown
        +hc_executable: unknown
        +env: unknown
        +request_timeout: unknown
        -_conn: Type26
        -_rpc_lock: Type27
        -_rpc_lock_loop: Type28
        -_next_id: unknown
        -__aenter__() Self
        -__aexit__(#42;exc: object) None
        -_lock() asyncio.Lock
        -_resolved_session() str
        -_resolve_executable() str
        -_connect_command() list[str]
        -_drain_stderr(stream: Type29, lines: collections.deque[str]) None
        -_open_connection() _ConnectProcess
        -_close_connection(conn: Type26) None
        +close() None
        -_drop_connection() None
        -_ensure_connection() _ConnectProcess
        -_eof_error(conn: _ConnectProcess, context: str) HerdrError
        -_decode_json_line(raw: bytes, context: str) Type30
        -_match_rpc_reply(message: Type30, req_id: int, method: str) Type31
        -_send_and_await(conn: _ConnectProcess, method: str, params: Type32, budget: float) Any
        -_rpc_once(method: str, params: Type32, budget: float) Any
        -_rpc(method: str, params: Type32, idempotent: bool, budget: Type13) Any
        +server_status() Type30
        +get_terminal(terminal_id: str) Type30
        -_extract_core_id(status: Type30) Type3
        +inspect_terminal(terminal_id: str) Type30
        -_validate_captured_target(terminal_id: str, status: Type30, info: Type30) HerdrTarget
        +capture_target(terminal_id: str) HerdrTarget
        -_build_run_params(Signature60)
        -_cleanup_failed_run(address: str) None
        +run_terminal(Signature61)
        +verify_target(target: HerdrTarget) Type30
        +send_text(Signature62)
        +send_keys(target: HerdrTarget, keys: Sequence[str], caller: Type3) Type30
        +read_terminal(target: HerdrTarget, lines: int, caller: Type3) str
        +kill_terminal(terminal_id: str, caller: Type3) None
        +remove_terminal(terminal_id: str, caller: Type3) None
        -_process_notification(message: Type30, last_seq: int, finished_seen: set[str]) Type34
        -_subscribe_params(terminal_id: Type3, children_of: Type3, labels: Type8) Type30
        -_open_subscription(conn: _ConnectProcess, params: Type30) Type35
        +subscribe_events(terminal_id: Type3, children_of: Type3, labels: Type8) Type36
        -_run_sync(factory: Type37) T
        +server_status_sync() Type30
        +get_terminal_sync(terminal_id: str) Type30
        +inspect_terminal_sync(terminal_id: str) Type30
        +capture_target_sync(terminal_id: str) HerdrTarget
        +run_terminal_sync(Signature63)
        +verify_target_sync(target: HerdrTarget) Type30
        +send_text_sync(Signature64)
        +send_keys_sync(target: HerdrTarget, keys: Sequence[str], caller: Type3) Type30
        +read_terminal_sync(target: HerdrTarget, lines: int, caller: Type3) str
        +kill_terminal_sync(terminal_id: str, caller: Type3) None
        +remove_terminal_sync(terminal_id: str, caller: Type3) None
    }
    class c0021["HerdrError"] {
        <<class>>
        -__init__(message: str, code: Type1, kind: Type3, hint: Type3, data: Any) None
        +code: unknown
        +kind: unknown
        +hint: unknown
        +data: unknown
    }
    class c0022["HerdrTarget"] {
        <<class>>
        +session: str
        +core_id: str
        +server_pid: int
        +terminal_id: str
        +created_ms: int
        +terminal_pid: int
        -__post_init__() None
        +to_dict() Type38
    }
    class c0023["_ConnectProcess"] {
        <<class>>
        +process: asyncio.subprocess.Process
        +loop: asyncio.AbstractEventLoop
        +stderr_lines: collections.deque[str]
        +stderr_task: asyncio.Task[None]
        +is_usable(current_loop: asyncio.AbstractEventLoop) bool
    }
    class c0024["_RpcReplyError"] {
        <<class>>
        -__init__(error: HerdrError) None
        +error: unknown
    }
    class c0025["_UnexpectedEof"] {
        <<class>>
        -__init__(error: HerdrError) None
        +error: unknown
    }
    class c0026["src/forgetful_factory/agents/adapters/herdr/client.py"] {
        <<module>>
        -_require_nonempty_str(value: object, field: str) str
        -_require_positive_int(value: object, field: str) int
        +validate_herdr_target(value: object) HerdrTarget
        -_sanitize_workspace_name(workspace: Path) str
        +foreman_labels(workspace: Path, space: Type3, tab: Type3, ui_labels: bool) Type6
        -_validate_send_text(text: str) str
        -_rpc_error_from_payload(error: object) HerdrError
        -_synthetic_finished_events(terminals: object, seq: int, finished_seen: set[str]) Type39
    }
    class c0027["RoleDefinition"] {
        <<class>>
        +name: str
        +description: str
        +agent_type: Type3
        +model: Type3
        +effort: Type3
        +directory: Path
        +cwd: Type12
        +can_delegate: bool
        +resources: dict
        +skill_sources: Type40
        +skill_files: Type41
        +agents_md: Type12
        +compaction: CompactionSettings
    }
    class c0028["src/forgetful_factory/agents/adapters/herdr/launcher.py"] {
        <<module>>
        -_js_hook_preamble(app_name: str) str
        -_pi_extension_source(child_reporting: Type3) str
        -_encode_b64(text: str) str
        -_normalize_app(app: Type3) Type3
        +format_osc7501(state: str, app: Type3, title: Type3, msg: Type3, kind: Type3) str
        -_runtime_directory(workspace: Path, create: bool) Path
        +herdr_role_launcher(workspace: Path, python: str) Path
        -_resolve_osc_target(env: Type42) Type3
        -_emit_osc7501(sequence: str, target: Type3) None
        -_append_event(events_file: Type3, record: dict) None
        -_local_path(directory: Path, value: str, field: str) Path
        -_agents_md_description(path: Path) str
        -_validate_resources(value: object) dict
        -_read_agent_json(path: Path) dict
        -_resolve_role_skills(role_dir: Path, resources: dict) Type43
        -_validate_selector(value: Type3, field: str) Type3
        -_resolve_agent_type(Signature65)
        -_resolve_model_and_effort(Signature66)
        -_validate_loaded_role(name: str, agent_type: Type3, model: Type3, effort: Type3) None
        -_role_name_and_description(raw: dict, role_dir: Path, agents_md: Path) Type45
        -_load_role_dir(Signature67)
        +discover_roles(workspace: Path, environment: Type42) list[dict]
        -_find_path_role(candidate: Path, raw_ws: Type12) Type46
        -_infer_workspace_from_role(resolved_dir: Path, raw_ws: Type12) Path
        -_find_named_role_dir(ws: Path, role_arg: str, environment: Type42) Type12
        -_resolve_role_target(role_arg: str, workspace: Type12, environment: Type42) Type47
        -_parse_depth(value: str, name: str) int
        -_workspace_secret_names(workspace: Path) set[str]
        -_safe_child_record_path(directory: Path, record_id: str) Path
        -_terminals_directory(workspace: Path, create: bool) Path
        -_read_private_json(path: Path) Type5
        -_probe_hc_terminal(Signature68)
        -_inspect_previous_terminal(Signature69)
        -_save_root_env(workspace: Path, env: Type42, hc_snapshot: Type5) None
        -_merge_saved_root_env(workspace: Path, environment: Type42) Type6
        -_verify_parent_record(Signature70)
        -_lookup_parent_terminal_policy(Signature71)
        -_record_terminal_policy(Signature72)
        -_sessions_directory(workspace: Path, create: bool) Path
        -_session_record_path(workspace: Path, session_id: str, create: bool) Path
        -_lock_session_file(workspace: Path, session_id: str) unknown
        -_write_session_record(path: Path, record: dict) None
        -_read_session_record(workspace: Path, session_id: str) Type5
        -_update_native_session_id(session_file: Type3, native_id: object) None
        -_strip_hidden_secrets(env: Type6, workspace: Path) None
        -_prepend_runtime_bins(env: Type6, workspace: Path) None
        -_apply_root_defaults(env: Type6, role: RoleDefinition) None
        -_restore_saved_env(env: Type6, base_key: str, target_key: str) None
        -_snapshot_env_baseline(env: Type6, base_key: str, target_key: str) None
        -_scoped_environment(Signature73)
        -_child_reporting_guidance(is_root: bool, hc_parent_id: Type3) Type3
        -_role_guidance_text(Signature74)
        -_prompt_with_skills(Signature75)
        -_append_pi_isolation_flags(Signature76)
        -_build_pi_command(Signature77)
        -_apply_claude_compaction(role: RoleDefinition, env: Type6) None
        -_build_claude_command(Signature78)
        -_build_codex_command(Signature79)
        -_apply_opencode_compaction(config: dict, role: RoleDefinition) None
        -_prepare_opencode_config(Signature80)
        -_build_opencode_command(Signature81)
        -_write_antigravity_skills(role: RoleDefinition, agents_cfg_dir: Path) None
        -_build_antigravity_command(Signature82)
        -_copy_winsize(src_fd: int, dst_fd: int) None
        -_poll_startup_ready(process: subprocess.Popen, on_ready: Type50) bool
        -_run_subprocess(Signature83)
        -_write_all(fd: int, payload: bytes) None
        -_open_agy_pty(command: list[str], cwd: Path, env: Type6, role_name: str) Type51
        -_read_pty_master(Signature84)
        -_read_pty_stdin(Signature85)
        -_write_pty_master(master: int, pending_to_master: bytearray) None
        -_maybe_fire_pty_ready(Signature86)
        -_should_stop_pty(Signature87)
        -_pump_agy_pty_step(Signature88)
        -_pump_agy_pty(Signature89)
        -_run_agy_pty(Signature90)
        -_extract_hc_parent_id(current_hc_snapshot: Type5) Type3
        -_enforce_pi_consent(resolved_ws: Path, role: RoleDefinition, effective_env: Type6) None
        -_resolve_current_depth(Signature91)
        -_resolve_delegation_depth(Signature92)
        -_is_live_matching_terminal(prev_snap: dict, saved_session: dict) bool
        -_check_previous_terminal_liveness(Signature93)
        -_validate_resumed_session(Signature94)
        -_resolve_launch_cwd(Signature95)
        -_attach_hc_metadata(record: Type53, current_tid: str, current_hc_snapshot: Type5) None
        -_write_initial_session_record(Signature96)
        -_build_post_spawn_ready_callback(Signature97)
        -_execute_role_command(Signature98)
        -_resolve_root_context(resolved_ws: Path, environment: Type42, root: bool) Type55
        -_prepare_locked_session(Signature99)
        +launch_role(Signature100)
        -_handle_claude_notification(payload: dict, osc_target: Type3) None
        -_handle_claude_hook(Signature101)
        -_handle_codex_hook(Signature102)
        -_extract_agy_tool_name(payload: dict) Type3
        -_read_agy_full_line(transcript: Path, index: int, fallback: dict) dict
        -_inspect_agy_entry(path: Path, index: int, raw: str) Type57
        -_agy_reply_from_transcript(transcript_path: object) Type3
        -_handle_antigravity_hook(Signature103)
        -_parse_hook_payload(raw: str) Type5
        -_run_internal_hook(harness: str, extra: list[str]) None
        -_print_role_list(roles: list[dict], as_json: bool) None
        +main(argv: Type58) int
    }
    class c0029["src/forgetful_factory/agents/adapters/herdr/model_catalog.py"] {
        <<module>>
        -_terminate_group(process: subprocess.Popen, term_grace: float) None
        -_run_discovery(Signature104)
        -_parse_pi(stdout: str, stderr: str, returncode: int) list[str]
        -_extract_claude_model_values(models: object) list[str]
        -_extract_claude_models(event: object) Type58
        -_parse_claude_code(stdout: str, _stderr: str, returncode: int) list[str]
        -_parse_codex(stdout: str, _stderr: str, returncode: int) list[str]
        -_parse_opencode(stdout: str, _stderr: str, returncode: int) list[str]
        -_split_agy_effort(slug: str) str
        -_parse_antigravity(stdout: str, _stderr: str, returncode: int) list[str]
        +list_native_models(Signature105)
        +main(argv: Type58) int
    }
    class c0030["HerdrForemanOwner"] {
        <<class>>
        -__init__(Signature106)
        +workspace: unknown
        +python: unknown
        +deadlines: unknown
        +host: unknown
        +saved() Type5
        +status() dict
        +start(environment: Type6, launch: dict) dict
        +report() Type5
    }
    class c0031["HerdrOwnerDaemon"] {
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
        -_pending_compact: unknown
        -_compact_task: Type60
        +client: Type61
        +send_client: Type61
        -_session: Type3
        +target: Type62
        -_pending_session_name: Type3
        +pidfd: Type1
        +startup_warning: Type3
        +events_dir: Type12
        +events_path: Type12
        -_tailer: Type63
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
        -_recheck_after_stream_drop(target: HerdrTarget, error: Type64) bool
        -_consume_subscribe_stream(target: HerdrTarget) bool
        -_subscribe_loop(target: HerdrTarget) None
        -_await_exit_confirmation(target: HerdrTarget, deadline: float) bool
        -_watch_pidfd(target: HerdrTarget, descriptor: int) None
        -_handle_verify_failure(target: HerdrTarget, error: HerdrError) None
        -_consume_owner_events() None
        -_run_compact_send() None
        -_schedule_compact() None
        -_verify_loop(target: HerdrTarget) None
        -_start_supervision(target: HerdrTarget) None
        -_relay_request(value: dict) None
        +state#91;#39;watcher#39;#93;: unknown
        +relay(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) None
        +reap_watcher(child: unknown, relay: asyncio.Task[None]) None
        +start_watcher(value: dict) None
        +stop_watcher() None
        +control(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) None
        -_prepare_launch_resources(launch: dict) Type65
        +events_dir#44; self.events_path#44; self._tailer: unknown
        -_spawn_foreman_target(Signature107)
        +state#91;#39;target#39;#93;: unknown
        -_poll_owner_ready_event() bool
        -_wait_for_owner_ready(disconnected: asyncio.Task[bytes]) None
        -_launch_foreman(launch: dict, disconnected: asyncio.Task[bytes]) None
        +pidfd#44; self.startup_warning: unknown
        -_complete_handover(Signature108)
        -_remove_control_socket(server: unknown, endpoint: Path, socket_identity: unknown) None
        -_terminate_owned_foreman() None
        -_close_clients() None
        -_cleanup(Signature109)
        +run(handover: socket.socket, endpoint: Path) None
    }
    class c0032["src/forgetful_factory/agents/adapters/herdr/owner.py"] {
        <<module>>
        +start_herdr_owner(Signature110)
        +subprocess_popen_owner(Signature111)
        -_reap_unadopted(process: unknown, timeout: float) None
        +main(Signature112)
        -_report_startup_error(handover: socket.socket, error: BaseException) None
        +entrypoint() None
    }
    class c0033["EventLogTailer"] {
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
    class c0034["src/forgetful_factory/agents/adapters/herdr/supervision.py"] {
        <<module>>
        +send_rpc_timeout(controller_send: float) float
        +open_pidfd(pid: int) int
        +pidfd_exited(pidfd: Type1) bool
        +close_pidfd(pidfd: Type1) None
        +pin_herdr_pidfd(client: HerdrClient, target: HerdrTarget) Type67
        +create_events_log(workspace: Path, prefix: str) Type68
        +drain_and_truncate_log(tailer: Type63) None
        +remove_events_dir(events_dir: Type12, tailer: Type63) None
        +foreman_role_arg(workspace: Path, environment: Type25) str
        +foreman_argv(Signature113)
        -_verify_owned_info(info: dict, target: HerdrTarget) None
        -_kill_and_remove_terminal(client: HerdrClient, terminal_id: str, kill_first: bool) None
        +cleanup_owned_target(client: HerdrClient, target: HerdrTarget, budget: float) None
        +cleanup_terminal(client: HerdrClient, terminal_id: str, budget: float) None
    }
    class c0035["HerdrForemanTerminal"] {
        <<class>>
        -__init__(Signature114)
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
        +target: Type62
        +pidfd: Type1
        +events_dir: Type12
        +events_path: Type12
        -_tailer: Type63
        -_received: list[ForemanReply]
        -_pending_compact: unknown
        -_startup_cleanup_error: Type69
        -_identity_uncertain: unknown
        +startup_hint() str
        -_client(request_timeout: float) HerdrClient
        -_warn(message: str) None
        -_consume_event(record: dict) None
        -_maybe_send_compact() None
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
    class c0036["src/forgetful_factory/agents/adapters/pi/agent_definitions.py"] {
        <<module>>
        +relative_path(directory: Path, value: str) Path
        -_local_selection(value: object, field: str, message: str) str
        -_validate_agent_compaction(value: dict, runtime_kind: str) None
        -_validate_agent(value: object, runtime_kind: str) dict
        -_validate_roster(path: Path, value: object, agent_type: str) None
        -_validate_resources(value: object) None
        +read_definition(path: Path, runtime_kind: str) dict
        -_read_foreman_agent(path: Path, runtime_kind: str) dict
        -_resolve_resource_path(base_dir: Path, key: str, value: str) str
        -_resolve_foreman_resources(base_dir: Path, raw_resources: dict) dict
        +foreman_launch(path: Path, runtime_kind: str) dict
        -_agent_file_harness(path: Path) Type3
        -_configured_foreman_ref(factory_dir: Path) Type12
        -_dedupe_harnesses(candidates: list[Path]) Type40
        +configured_workspace_harnesses(workspace: Path, foreman_agent_file: Type3) Type40
    }
    class c0037["PiAgentTeam"] {
        <<class>>
        -__init__(Signature115)
        +workspace: unknown
        +term_grace: unknown
        +role_environment: unknown
        +missing_tools: unknown
        +runtime_kind: unknown
        +directory: unknown
        +foreman_skill: unknown
        +bundle_directory: unknown
        -_pi_choice: Type5
        -_model_catalogs: Type72
        -_managed_memory_selected: Type73
        +prepare_setup_guidance() None
        +validate_setup(Signature116)
        +validate_bundled_resources(include_memory_extension: bool) None
        -_install_resources() None
        -_protect_runtime() None
        +prepare() None
        +save_profile_choice() None
        -_selected_role_harnesses(choices: InitialAgentChoices, execution_enabled: bool) Type74
        -_ensure_herdr_clis(choices: InitialAgentChoices, execution_enabled: bool) None
        -_validate_role_catalog(Signature117)
        -_validate_herdr_role_catalogs(Signature118)
        +prepare_roles(Signature119)
        +validate_worker_models(Signature120)
        +choose_shared_profile(requested: Type3, confirm: unknown) str
        +require_pi_home(directory: str) None
        +shared_profile() str
        +uses_pi_profile(extra_harnesses: Type75, foreman_agent_file: Type3) bool
        +uses_shared_profile(harnesses: Type75) bool
        +optional_shared_profile(foreman_agent_file: Type3) Type3
        -_existing_pi_home() Type3
        +list_models(connection: ForgetfulConnection, harness: str, cwd: Type12) list[str]
        -_model_catalogs#91;key#93;: unknown
        -_resolve_required_foreman_skills(skills: Sequence[Path]) Type76
        -_validate_claude_foreman_md() None
        -_validate_claude_foreman_plugin(launch: dict, required: Type76) None
        -_validate_herdr_foreman_files(launch: dict, required: Type76) None
        +selected_launch(agent_file: str, connection: ForgetfulConnection) dict
        +managed_memory_notice() Type3
        +record_completion(agent_file: str, connection: ForgetfulConnection) bool
        +begin_setup() None
        +validate_completion() None
        -_read_guidance(path: Path) str
        +validate_guidance(include_home_system_prompt: bool) None
    }
    class c0038["CoordinatorProfiles"] {
        <<class>>
        -__init__(workspace: Path, runtime_kind: str) unknown
        +workers: unknown
        +directory: unknown
        +runtime_kind: unknown
        +validate_depth(pi_home: Type3) None
        -_write_role_templates(grill_me_skill: Type3) None
        -_write_herdr_skills() None
        -_resolve_owner_and_research_choices(Signature121)
        +prepare(execution_enabled: bool, choices: unknown) None
        -_prepare_foreman_resources(foreman_harness: str, owner_extensions: list[str]) dict
        -_write_foreman_memory(choices: unknown) None
        -_write_agent(Signature122)
        +validate_guidance(execution_enabled: bool) None
    }
    class c0039["src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py"] {
        <<module>>
        +selected_resources(skills: list[str], extensions: list[str]) dict
        +role_resources(harness: str, skills: list[str], extensions: list[str]) dict
        -_inherited_effort(Signature123)
    }
    class c0040["src/forgetful_factory/agents/adapters/pi/native_home.py"] {
        <<module>>
        +saved_pi_home(workspace: Path) str
    }
    class c0041["ResourceUpdate"] {
        <<class>>
        +directory: Path
        +files: Type78
        +add: Type40
        +replace: Type40
        +edited: Type40
    }
    class c0042["src/forgetful_factory/agents/adapters/pi/role_resources.py"] {
        <<module>>
        -_digest(data: bytes) str
        +bundled_files(include_agentshell: bool, include_pi_forgetful: bool) Type78
        +plan_update(Signature124)
        -_back_up(update: ResourceUpdate, backups: Path) Path
        +apply_update(update: ResourceUpdate, backups: Path) Type12
    }
    class c0043["PiInstall"] {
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
    class c0044["src/forgetful_factory/agents/adapters/pi/selected_skills.py"] {
        <<module>>
        -_add_skill_file(path: Path, files: Type79) None
        -_walk_skill_directory(directory: Path, ancestors: Type80, files: Type79) None
        +selected_skill_files(values: list[str]) list[Path]
    }
    class c0045["WorkerProfiles"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +directory: unknown
        +prepare(choices: InitialAgentChoices, runtime_kind: str) None
    }
    class c0046["AgentShellLifecycleDeadlines"] {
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
    class c0047["CompactionSettings"] {
        <<class>>
        +max_tokens: Type1
    }
    class c0048["ForemanReply"] {
        <<class>>
        +text: str
        +error: Type3
    }
    class c0049["InitialAgentChoices"] {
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
        +implementation_skills: Type40
        +review_skills: Type40
        +research_agent_model: Type3
        +research_agent_harness: Type3
        +research_agent_effort: Type3
        +foreman_agent_harness: str
        +execution_enabled: bool
    }
    class c0050["src/forgetful_factory/agents/model.py"] {
        <<module>>
        +validate_compaction(value: object) CompactionSettings
        +validate_role_app(harness: str, role: str) None
        -_validate_native_selector(value: str, label: str) str
        -_validate_role_effort(harness: str, effort: Type3, role: str) None
        -_validate_single_worker(Signature125)
        +validate_workers(configuration: InitialAgentChoices, allow_effortless: bool) None
        +skill_paths(data: dict, field: str) Type40
        -_validate_foreman_memory(configuration: InitialAgentChoices) None
        -_validate_non_pi_research(Signature126)
        -_validate_non_pi_owners(configuration: InitialAgentChoices) None
        +validate_initial_agents(Signature127)
        +unknown_status(source: str, observation: str) dict
    }
    class c0051["AgentTeam"] {
        <<class>>
        +prepare() None
        +prepare_setup_guidance() None
        +choose_shared_profile(requested: Type3, confirm: Type81) str
        +save_profile_choice() None
        +shared_profile() str
        +uses_shared_profile(harnesses: Type75) bool
        +list_models(connection: ForgetfulConnection, harness: str, cwd: Type12) list[str]
        +prepare_roles(Signature119)
        +selected_launch(agent_file: str, connection: ForgetfulConnection) dict
        +managed_memory_notice() Type3
        +begin_setup() None
        +record_completion(agent_file: str, connection: ForgetfulConnection) bool
        +validate_completion() None
        +validate_bundled_resources(include_memory_extension: bool) None
    }
    class c0052["ForemanTerminal"] {
        <<class>>
        +startup_hint() str
        +start() None
        +send(message: str) None
        +wait(interval: float) list[ForemanReply]
        +close() None
    }
    class c0053["PersistentForeman"] {
        <<class>>
        +saved() Type5
        +status() dict
        +report() Type5
        +start(environment: Type6, launch: dict) dict
    }
    class c0054["DiscordLink"] {
        <<class>>
        +name: unknown
        -__init__(Signature128)
        +settings: unknown
        +env_file: unknown
        +explicit_env_file: unknown
        +warn: unknown
        +command: unknown
        +environment: unknown
        +close_wait: unknown
        +process: Type11
        +connection: Type84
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
    class c0055["Relay"] {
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
    class c0056["src/forgetful_factory/channels/adapters/discord/relay.py"] {
        <<module>>
        +split_reply(text: str) list[str]
        +intents(discord: unknown) unknown
        +client_type(discord: unknown) unknown
        +serve(connection: socket.socket) int
        +main(argv: list[str]) int
    }
    class c0057["TerminalChannel"] {
        <<class>>
        -__init__(host: SessionHost) unknown
        +host: unknown
        +how_to_reach(session_name: str) str
        +open(target: dict) None
    }
    class c0058["ChatMessage"] {
        <<class>>
        +id: str
        +author: str
        +text: str
    }
    class c0059["Delivery"] {
        <<class>>
        +SENT: unknown
        +UNCERTAIN: unknown
        +NOT_READY: unknown
    }
    class c0060["DiscordSettings"] {
        <<class>>
        +channel_id: str
        +allowed_users: Type40
        +token_variable: str
    }
    class c0061["src/forgetful_factory/channels/model.py"] {
        <<module>>
        +discord_from_mapping(data: object) DiscordSettings
        +secret_names(settings: Type85) Type40
    }
    class c0062["Channel"] {
        <<class>>
        +how_to_reach(session_name: str) str
        +open(target: dict) None
    }
    class c0063["ChatChannel"] {
        <<class>>
        +name: str
        +start() None
        +online() None
        +post(text: str) None
        +receive() list[ChatMessage]
        +mark(message_id: str, delivery: Delivery) None
        +close(reason: str) None
    }
    class c0064["src/forgetful_factory/cli/bootstrap.py"] {
        <<module>>
        +select_runtime(runtime: Type86) unknown
        +loaded_runtime(workspace: Path) Type86
        +build_host(runtime: Type86) SessionHost
        +build_channel(runtime: Type86) TerminalChannel
        +build_owner(Signature129)
        +build_tools(Signature130)
        +build_team(Signature131)
        +build_initialiser(Signature132)
        +select_ticketing(config: FactoryConfiguration, command_timeout: float) Ticketing
        -_warn(message: str) None
        +build_chat(config: FactoryConfiguration, warn: Type82) Type90
        +build_watcher(Signature133)
        +prepare_foreman_launch(Signature134)
        +build_watch_status(Signature135)
        +build_start_foreman(Signature136)
    }
    class c0065["DeadlinePolicy"] {
        <<class>>
        +external_command: float
        +owned_process_term_grace: float
        +agentshell: AgentShellLifecycleDeadlines
        -__post_init__() None
    }
    class c0066["src/forgetful_factory/cli/herdr_mod.py"] {
        <<module>>
        -_read_bundled_mod_files() Type78
        -_ensure_safe_target_dir(target_dir: Path) None
        -_read_existing_file(path: Path) Type91
        -_write_atomic(directory_fd: int, filename: str, payload: bytes) None
        +export_herdr_mod(destination: Path, force: bool) Path
        +run_herdr_mod_command(export_dir: Path, force: bool) int
        -_build_parser() argparse.ArgumentParser
        +main(argv: Type58) int
    }
    class c0067["_InitialSetupState"] {
        <<class>>
        +connection: ForgetfulConnection
        +config: FactoryConfiguration
        +prepared: bool
    }
    class c0068["_PiSetupTracker"] {
        <<class>>
        -__init__(Signature137)
        +application: unknown
        +args: unknown
        +is_herdr: unknown
        +active: unknown
        +home: Type3
        +pi_checked: unknown
        +record(harnesses: Type92) None
        +ensure_pi_profile() str
        +ensure_pi_prepared(state: _InitialSetupState) None
        +ensure_harness(harness: str, state: _InitialSetupState) None
    }
    class c0069["src/forgetful_factory/cli/main.py"] {
        <<module>>
        +select_repositories(application: InitialiseFactory, workspace: Path) list[Path]
        -_parse_arguments() argparse.Namespace
        -_selected_runtime(args: argparse.Namespace) Type86
        -_foreman_model_cwd(workspace: Path, is_herdr: bool, harness: str) Type12
        -_confirm_discovered_repositories(Signature138)
        -_select_role_effort(label: str, harness: str, requested: Type3) Type3
        -_select_foreman_effort(args: argparse.Namespace, foreman_harness: str) Type3
        -_configure_new_factory(Signature139)
        -_check_existing_connection(Signature140)
        -_connection(Signature141)
        -_prepare_foreman(Signature142)
        -_print_models(models: list[str]) None
        -_select_numbered(label: str, choices: Type96, show_choices: bool, prompt: Type3) str
        -_select_model(Signature143)
        -_confirm_pi_home(home: str, args: argparse.Namespace) bool
        -_install_missing(commands: list[str]) None
        -_choose_existing(args: argparse.Namespace) bool
        -_change_managed_watch(args: argparse.Namespace, workspace: Path) int
        -_watch_status(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_watch(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_foreman(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_watch_locked(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_listed_project_id(answer: str, projects: list[dict]) int
        -_select_project(Signature144)
        -_owner_choices(Signature145)
        -_worker_arguments(args: argparse.Namespace) dict
        -_research_choices(Signature146)
        -_prompt_worker(role: str, discover_models: unknown, is_herdr: bool) dict
        -_prompt_workers(discover_models: unknown, is_herdr: bool) dict
        -_select_setup_route(args: argparse.Namespace) bool
        -_prompt_herdr_owner(Signature147)
        -_prompt_herdr_research(Signature148)
        -_prompt_herdr_coordinators(Signature149)
        -_prompt_coordinator_choices(Signature150)
        -_validate_server_memory_target(connection: ForgetfulConnection) None
        -_prompt_foreman_memory_enabled(args: argparse.Namespace) bool
        -_foreman_memory_choices(Signature151)
        -_managed_rest_mapping_available(connection: ForgetfulConnection) bool
        -_worker_choices(Signature152)
        -_complete_setup(Signature153)
        -_initialise(args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int
        -_offer_factory_launch(args: argparse.Namespace, workspace: Path) int
        -_validate_setup_owner(args: argparse.Namespace, workspace: Path, state: Type5) None
        -_finish_existing_setup(Signature154)
        -_discover_worker_models(Signature155)
        -_validate_initial_model(Signature156)
        -_validate_runtime_harness_flags(args: argparse.Namespace, is_herdr: bool) None
        -_choices_harnesses(choices: InitialAgentChoices) list[str]
        -_choose_initial_foreman_harness(args: argparse.Namespace, is_herdr: bool) str
        -_finalize_initial_setup(Signature157)
        -_start_initial_setup(Signature158)
        -_initialise_locked(Signature159)
        -_launch_setup_foreman(Signature160)
        +main(deadlines: DeadlinePolicy) int
    }
    class c0070["src/forgetful_factory/cli/numbered_selection.py"] {
        <<module>>
        +parse_numbered_selection(label: str, answer: str, choice_count: int) int
    }
    class c0071["src/forgetful_factory/cli/resource_update.py"] {
        <<module>>
        -_report(update: unknown, force: bool) None
        -_refresh_role_runtime(Signature161)
        +update_resources(Signature162)
    }
    class c0072["WatchOutput"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +log: Type100
        +say(message: str) None
        +warn(message: str) None
        +complain(message: str, error: Type101) None
        +pi(line: str) None
        +stopped(error: BaseException) None
        +close() None
        -_log(write: Type102) None
    }
    class c0073["src/forgetful_factory/configuration.py"] {
        <<module>>
        +load_configuration(workspace: Type33) FactoryConfiguration
    }
    class c0074["FileCleanupReceipts"] {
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
    class c0075["src/forgetful_factory/factory/adapters/cleanup_receipts.py"] {
        <<module>>
        -_unique_object(pairs: unknown) unknown
        -_identity(value: object, kind: type, paths: Type40) unknown
        -_rows(value: dict, key: str, kind: type, paths: Type40, workspace: str) list
        -_sorted(rows: unknown) list[dict]
    }
    class c0076["MarkdownAgreement"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +path: unknown
        +location: str
        +found() bool
        +write(text: str) None
        +read() str
    }
    class c0077["TomlConfigurationStore"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +path: unknown
        +load() Type103
        +save(configuration: FactoryConfiguration) None
    }
    class c0078["src/forgetful_factory/factory/adapters/toml_configuration.py"] {
        <<module>>
        +quote(value: str) str
        -_append_runtime_section(lines: list[str], runtime: unknown) None
        -_append_optional_sections(lines: list[str], configuration: FactoryConfiguration) None
        -_render_toml_lines(configuration: FactoryConfiguration, config_dir: Path) list[str]
    }
    class c0079["WorkspaceWatchLease"] {
        <<class>>
        -__init__(workspace: Path) unknown
        +workspace: unknown
        +directory: unknown
        +hold() Iterator[None]
        -_hold_directory(directory: Path) Iterator[None]
    }
    class c0080["WatchLog"] {
        <<class>>
        -__init__(workspace: Path) unknown
        -_handler: unknown
        +info(text: str) None
        +warning(text: str) None
        +error(text: str, error: Type101) None
        +close() None
        -_write(level: int, text: str, error: Type101) None
    }
    class c0081["_Handler"] {
        <<class>>
        +handleError(record: logging.LogRecord) None
    }
    class c0082["_PrintableFormatter"] {
        <<class>>
        +format(record: logging.LogRecord) str
    }
    class c0083["ObservedTerminal"] {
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
    class c0084["PlainWatchObservation"] {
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
    class c0085["src/forgetful_factory/factory/adapters/watch_status.py"] {
        <<module>>
        -_observation_json(data: bytes) object
        -_discovery_path(workspace: Path) Path
        +private_watch_directory(workspace: Path) Path
        -_endpoint(run_id: str) str
        -_frame(connection: socket.socket) dict
        -_peer(connection: socket.socket) Type104
        -_read_discovery(workspace: Path) dict
        +plain_watch_status(workspace: Path) Type5
        +observe_plain_watch(workspace: Path, report_unavailable: Type82) Type105
    }
    class c0086["FactoryConfiguration"] {
        <<class>>
        +watcher_label: Type40
        +foreman_agent_file: str
        +repository: Type106
        +forgetful: Type95
        +execution_enabled: bool
        +env_file: Type3
        +discord: Type85
        +alert_after_failed_polls: int
        +runtime: Type86
    }
    class c0087["src/forgetful_factory/factory/model/configuration.py"] {
        <<module>>
        +validate(configuration: FactoryConfiguration) None
        +from_mapping(data: dict) FactoryConfiguration
        +unique_labels(labels: list[str]) Type40
    }
    class c0088["RepositoryReference"] {
        <<class>>
        +local_dir: str
        +remote: str
        +work_source: TicketSource
    }
    class c0089["IntakeProblem"] {
        <<class>>
    }
    class c0090["RepositoryProblem"] {
        <<class>>
    }
    class c0091["ScaffoldProblem"] {
        <<class>>
        -__init__(Signature163)
        +code: unknown
        +plan_id: unknown
        +plan_ids: unknown
        +task_ids: unknown
        +candidate_task_ids: unknown
        +paths: unknown
        +cause: unknown
    }
    class c0092["ScaffoldReadProblem"] {
        <<class>>
    }
    class c0093["UncertainScaffold"] {
        <<class>>
    }
    class c0094["WatcherAlerts"] {
        <<class>>
        -__init__(terminal: unknown, report_error: unknown) unknown
        +terminal: unknown
        +report_error: unknown
        +sent: Type6
        +last_diagnostic: Type6
        +clear(subject: str) None
        +note(subject: str, error: FactoryError) None
        +last_diagnostic#91;subject#93;: unknown
        +send(Signature164)
        +sent#91;subject#93;: unknown
    }
    class c0095["src/forgetful_factory/factory/model/watcher_problems.py"] {
        <<module>>
        -_source_recovery(cause: Type3) str
        -_cleanup_recovery(code: str) str
    }
    class c0096["AgreementStore"] {
        <<class>>
        +location: str
        +found() bool
        +write(text: str) None
        +read() str
    }
    class c0097["CleanupPlan"] {
        <<class>>
        +workspace: str
        +backend: str
        +plan_id: int
        +external_ref: str
    }
    class c0098["CleanupReceipts"] {
        <<class>>
        +load() FinishedCleanup
        +confirm(resource: CleanupSet) None
        +confirm_plans(plans: Collection[CleanupPlan]) None
    }
    class c0099["CleanupSet"] {
        <<class>>
        +workspace: str
        +backend: str
        +plan_id: int
        +external_ref: str
        +repository: str
        +local_dir: str
        +branch: str
        +path: str
        +overlaps(other: Type108) bool
    }
    class c0100["ConfigurationStore"] {
        <<class>>
        +load() Type103
        +save(configuration: FactoryConfiguration) None
    }
    class c0101["FinishedCleanup"] {
        <<class>>
        +sets: frozenset[CleanupSet]
        +plans: frozenset[CleanupPlan]
    }
    class c0102["ToolInstaller"] {
        <<class>>
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0103["WatchLease"] {
        <<class>>
        +hold() AbstractContextManager[None]
    }
    class c0104["ChatRelay"] {
        <<class>>
        -__init__(terminal: ForemanTerminal, chat: Type109, interval: float) unknown
        +terminal: unknown
        +chat: unknown
        +interval: unknown
        +lock: unknown
        +turn: unknown
        +foreman: unknown
        +thread: Type10
        +stopping: unknown
        +failed: unknown
        +failure: Type101
        +start() None
        +online() None
        +wait(interval: float) None
        +check() None
        +halt() None
        +stop(error: Type101) None
        +use_terminal(action: unknown, arguments: unknown) unknown
        -_fail(error: BaseException) None
        -_run() None
        -_exchange() None
        -_post(reply: ForemanReply) None
        -_deliver(message: ChatMessage) None
    }
    class c0105["_SharedTerminal"] {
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
    class c0106["src/forgetful_factory/factory/services/chat_relay.py"] {
        <<module>>
        +stop_reason(error: Type101) str
    }
    class c0107["CleanupCompleted"] {
        <<class>>
        -__init__(Signature165)
        +records: unknown
        +ticketing: unknown
        +worktrees: unknown
        +owners: Type110
        +receipts: unknown
        +confirmed: set[CleanupSet]
        +finished_plans: frozenset[CleanupPlan]
        +cursor: Type111
        +poll(alerts: WatcherAlerts, report: unknown) None
        -_check_summaries(inventory: list[dict]) None
        -_references(inventory: list[dict], plans: list[dict]) Type112
        -_open(plan: dict) bool
        -_plan_identity(plan_id: int, reference: str) CleanupPlan
        -_finish_plans(Signature166)
        -_claim_indexes(Signature167)
        -_read_plans(inventory: list[dict], alerts: WatcherAlerts) Type115
        -_candidates(plans: list[dict], tasks: Type114, alerts: WatcherAlerts) Type116
        -_candidate(plan: dict, tasks: list[dict]) CompletedWork
        -_read_problem(plan_id: int, error: FactoryError, alerts: WatcherAlerts) None
        -_in_scope(plan: dict) bool
        -_repository_identities(alerts: WatcherAlerts) Type8
        -_keys(mapping: dict, identities: Type6) set[tuple]
        -_claims(tasks: list[dict], plan_id: int, claims: dict, identities: Type6) None
        -_task_mappings(task: dict) list[dict]
        -_validate_claim_mapping(mapping: object) None
        -_overlaps(mapping: dict, claims: dict) bool
        -_dispose(Signature168)
        -_order(work: CompletedWork, mapping: dict) tuple
        -_check_namespaces(mappings: list[dict], identities: Type6) None
        -_mapping_identity(Signature169)
        -_is_confirmed(plan_id: int, reference: str, mapping: dict, workspace: Type3) bool
        -_still_completed(work: CompletedWork) bool
    }
    class c0108["CompletedWork"] {
        <<class>>
        +plan_id: int
        +reference: str
        +task_id: int
        +mappings: list[dict]
    }
    class c0109["src/forgetful_factory/factory/services/cleanup_completed.py"] {
        <<module>>
        -_claim_path(value: str) str
    }
    class c0110["CleanupMarkerError"] {
        <<class>>
    }
    class c0111["src/forgetful_factory/factory/services/cleanup_marker.py"] {
        <<module>>
        +validate_cleanup_marker(mapping: dict, forge: Forge, repository: RepositoryRef) Type117
    }
    class c0112["src/forgetful_factory/factory/services/definition_of_done.py"] {
        <<module>>
        +agree_definition_of_done(Signature170)
        -_deployment_agreement(answer: str, ask: Type118, say: Type82) str
    }
    class c0113["FactoryRecords"] {
        <<class>>
        -__init__(Signature171)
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
    class c0114["InitialiseFactory"] {
        <<class>>
        -__init__(Signature172)
        +tracking: unknown
        +storage: unknown
        +repositories: unknown
        +forge: unknown
        +team: unknown
        +planning: unknown
        +tools: unknown
        +prepare_foreman(Signature173)
        +check_foreman(config: FactoryConfiguration, login: bool) str
        +load_existing(paths: Type94, labels: Type58) Type103
        +discover(workspace: Path) list[Path]
        +inspect(paths: list[Path]) Type122
        +configure(paths: list[Path], labels: list[str], agent_file: str) FactoryConfiguration
        -_preflight(config: FactoryConfiguration) Type123
        -_ensure_label(source: TicketSource, name: str, existing: set[str]) str
        +initialise(config: FactoryConfiguration, before_writes: Type124, save: bool) list[str]
    }
    class c0115["src/forgetful_factory/factory/services/initialise_factory.py"] {
        <<module>>
        +missing_tools(tools: Sequence[ToolInstaller]) list[str]
        -_reviewed_install(tools: Sequence[ToolInstaller], name: str) Type125
    }
    class c0116["ScaffoldIssue"] {
        <<class>>
        -__init__(Signature174)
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
        -_setup_ownership(Signature175)
        -_ensure_setup_worktrees(mappings: list[dict], tasks: list[dict]) None
        -_create_ownership(Signature176)
        +lookup(issue: Ticket) Type1
        -_create_plan(issue: Ticket) dict
        +unfinished() list[dict]
        +recover(plan_id: int, external_ref: str, issue: Type128, task_ids: Type107) Type127
        -_recovery_plan(plan_id: int, external_ref: str) dict
        -_validate_recovery_candidates(Signature177)
        -_sole_recovery_owner(owners: list[dict], context: dict) dict
        -_is_unfinished_factory_plan(summary: dict, prefixes: set[str]) bool
        -_ensure_worktrees(mappings: list[dict], recorded: bool) None
        -_ensure_validated_mapping(Signature178)
        -_ensure_mapping(repository: unknown, mapping: dict, recorded: bool) None
    }
    class c0117["src/forgetful_factory/factory/services/scaffold_issue.py"] {
        <<module>>
        +worktree_name(ticket: Ticket) str
    }
    class c0118["StartForeman"] {
        <<class>>
        -__init__(Signature179)
        +lease: unknown
        +owner: unknown
        +channel: unknown
        +prepare: unknown
        +run(attach: bool, notify: Type82) None
    }
    class c0119["BlockedWork"] {
        <<class>>
        +reference: str
        +plan_id: Type1
        +issue: Type128
        +task_ids: Type107
        +recovered: bool
        +setup_paths: Type40
        +setup_cause: Type3
    }
    class c0120["WatchFactory"] {
        <<class>>
        -__init__(Signature180)
        +tracking: unknown
        +relay: unknown
        +terminal: unknown
        +scaffold: unknown
        +cleanup: unknown
        +run(Signature181)
        -_watch(Signature182)
        -_check_pending_repositories(state: _WatchState, alerts: WatcherAlerts) None
        -_check_planning_access(state: _WatchState, alerts: WatcherAlerts, report: Type82) bool
        -_load_inventory(state: _WatchState, alerts: WatcherAlerts) bool
        -_remember_inventory_candidate(Signature183)
        -_recover_blocked(state: _WatchState, alerts: WatcherAlerts, report: Type82) Type133
        -_recover_work(Signature184)
        -_handle_recovery_repository_problem(Signature185)
        -_handle_recovery_read_problem(Signature186)
        -_remember_task_ids(work: BlockedWork, task_ids: Type107) None
        -_complete_recovery(Signature187)
        -_read_sources(Signature188)
        -_process_sources(Signature189)
        -_process_source(Signature190)
        -_baseline_source(Signature191)
        -_repository_for_source(Signature192)
        -_include_pending_lookups(Signature193)
        -_process_issues(Signature194)
        -_skip_issue(issue: Ticket, state: _WatchState, attempted: set[str]) bool
        -_process_issue(Signature195)
        -_handle_intake_repository_problem(Signature196)
        -_handle_intake_read_problem(Signature197)
        -_handle_intake_scaffold_problem(Signature198)
        -_complete_intake(Signature199)
        -_sole_task_id(task_ids: Type107) Type1
        -_alert_plan(alerts: WatcherAlerts, work: BlockedWork, error: ScaffoldProblem) None
        -_submit(Signature200)
        -_read_issues(Signature201)
    }
    class c0121["_WatchState"] {
        <<class>>
        +seen: Type6
        +baseline: Type6
        +baselined: set[TicketSource]
        +blocked: Type140
        +pending_lookup: Type137
        +known: Type140
        +recovered: set[str]
        +pending_repositories: Type122
        +checked: bool
        +inventoried: bool
        +manual_pause: bool
        +source_failures: Type141
    }
    class c0122["_WorkAction"] {
        <<class>>
        +COMPLETE: unknown
        +RETRY: unknown
        +PAUSE_READS: unknown
        +PAUSE_MANUAL: unknown
    }
    class c0123["WatchStatus"] {
        <<class>>
        -__init__(Signature202)
        +plain: unknown
        +owner: unknown
        +storage: unknown
        +team: unknown
        +report() dict
        -_without_live_plain(plain: Type5) dict
        -_setup() str
    }
    class c0124["GitHubForge"] {
        <<class>>
        +repository(remote: str) RepositoryRef
        +is_change_request(repository: RepositoryRef, url: str) bool
    }
    class c0125["RepositoryRef"] {
        <<class>>
        +forge: str
        +reference: str
    }
    class c0126["Forge"] {
        <<class>>
        +repository(remote: str) RepositoryRef
        +is_change_request(repository: RepositoryRef, url: str) bool
    }
    class c0127["src/forgetful_factory/planning/adapters/forgetful/authentication.py"] {
        <<module>>
        +uses_browser_login(connection: ForgetfulConnection) bool
    }
    class c0128["AgentForgetfulConnection"] {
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
    class c0129["src/forgetful_factory/planning/adapters/forgetful/connection.py"] {
        <<module>>
        +role_environment(Signature203)
        -_catalog_tools(catalog: object) dict
    }
    class c0130["ForgetfulInstall"] {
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
    class c0131["ForgetfulPlanStore"] {
        <<class>>
        -__init__(Signature204)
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
    class c0132["src/forgetful_factory/planning/adapters/forgetful/plan_store.py"] {
        <<module>>
        -_positive_id(value: object) bool
    }
    class c0133["ForgetfulSetup"] {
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
    class c0134["ForgetfulConnection"] {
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
    class c0135["src/forgetful_factory/planning/model.py"] {
        <<module>>
        +loopback_host(host: str) bool
        +connection_from_mapping(data: object) Type95
    }
    class c0136["PlanStore"] {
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
    class c0137["PlanningReadError"] {
        <<class>>
    }
    class c0138["PlanningSetup"] {
        <<class>>
        +projects(connection: ForgetfulConnection) list[dict]
        +create_project(connection: ForgetfulConnection, name: str) int
        +prepare(connection: ForgetfulConnection) None
        +uses_browser_login(connection: ForgetfulConnection) bool
        +login(connection: ForgetfulConnection) None
        +check(connection: ForgetfulConnection, execution_enabled: bool) str
    }
    class c0139["ForgetfulFactoryMod"] {
        <<class>>
        init(_props: unknown, cx: unknown) unknown
        isWide() unknown
        logicalWidth() unknown
        onTick(cx: unknown) unknown
        activeWorkspace(workspaces: unknown) unknown
        loadCachedBoard(wsKey: unknown) unknown
        saveCachedBoard(board: unknown) unknown
        sessionsForWorkspace(wsKey: unknown) unknown
        resolveExecutable(Signature1)
        runForgetfulCli(Signature2)
        fetchHttpJson(url: unknown) unknown
        fetchPlansHttp(config: unknown) unknown
        fetchPlanTasksHttp(config: unknown, planId: unknown) unknown
        resolveClaimSessions(active: unknown, wsKey: unknown, tasksByPlan: unknown) unknown
        fetchViaHttp(Signature3)
        fetchViaCli(Signature4)
        loadSinglePlanTasks(active: unknown, planId: unknown, cx: unknown) unknown
        loadWorkspaceState(Signature5)
        refresh(Signature6)
        selectPlan(Signature7)
        toggleExpanded(key: unknown, cx: unknown) unknown
        renderSpinner(Signature8)
        renderAgentStatus(Signature9)
        renderTaskGlyph(t: unknown, task: unknown, planId: unknown) unknown
        renderBadge(t: unknown, text: unknown, color: unknown) unknown
        renderSegmentBar(Signature10)
        renderHeaderIconButton(Signature11)
        renderHeader(Signature12)
        renderWorkspaceTabs(t: unknown, workspaces: unknown, active: unknown) unknown
        renderErrorStrip(t: unknown) unknown
        renderLoadingSkeleton(t: unknown) unknown
        renderPlanListGlyphs(t: unknown, planId: unknown, planAgents: unknown) unknown
        renderClosedPlanRow(Signature13)
        renderOpenPlanRow(Signature14)
        renderAgentRow(Signature15)
        renderTaskRow(Signature16)
        renderSectionHeading(Signature17)
        renderPlanDetail(Signature18)
        renderWorkspaceStrip(Signature19)
        renderEmptyWorkspace(t: unknown) unknown
        renderPlanListItems(Signature20)
        renderLoadedBoard(Signature21)
        renderWorkspaceBody(Signature22)
        render(cx: unknown) unknown
    }
    class c0140["src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js"] {
        <<module>>
        trimTrailingSlashes(path: unknown) unknown
        clamp(min: unknown, value: unknown, max: unknown) unknown
        isUuid(value: unknown) unknown
        stopMouseDown(el: unknown) unknown
        stepTomlQuote(ch: unknown, state: unknown) unknown
        stripTomlComment(line: unknown) unknown
        parseTomlValue(raw: unknown) unknown
        validateSafeString(Signature23)
        validateForgetfulExecutable(raw: unknown) unknown
        isLoopbackHost(hostname: unknown) unknown
        validateServerUrl(raw: unknown) unknown
        restBase(serverUrl: unknown) unknown
        pickTransport(Signature24)
        parseTomlHeader(line: unknown) unknown
        extractForgetfulSection(tomlText: unknown) unknown
        buildForgetfulConfig(raw: unknown) unknown
        parseForgetfulToml(tomlText: unknown) unknown
        targetSignature(config: unknown) unknown
        workspaceKey(active: unknown) unknown
        inferRoleFromArgv(argv: unknown) unknown
        inferRole(term: unknown, depth: unknown) unknown
        inferMachine(term: unknown, spaceById: unknown) unknown
        readTermStatus(term: unknown) unknown
        readTermReport(term: unknown) unknown
        normalizeTrustedWorkspaces(trustedWorkspaces: unknown) unknown
        resolveWorkspaceForTerm(term: unknown, allByAddr: unknown) unknown
        groupTerminalsByWorkspace(Signature25)
        sortWorkspaceTerms(a: unknown, b: unknown) unknown
        findNearestLiveAncestor(term: unknown, liveMembers: unknown) unknown
        continueTreeLine(glyph: unknown) unknown
        nextTreeLead(lines: unknown, isLast: unknown) unknown
        appendFleetNode(Signature26)
        resolveLiveParentAddress(Signature27)
        buildSortedFleet(group: unknown, allByAddr: unknown) unknown
        discoverWorkspaces(Signature28)
        resolveExecutablePath(Signature29)
        buildForgetfulCommand(Signature30)
        tryParseForgetfulObject(text: unknown) unknown
        parseForgetfulJson(stdout: unknown) unknown
        worktreeSlug(externalRef: unknown) unknown
        shortExternalRef(externalRef: unknown) unknown
        extractIssueKey(externalRef: unknown) unknown
        sessionPath(workspace: unknown, uuid: unknown) unknown
        parseSession(text: unknown) unknown
        accumulateTask(counts: unknown, task: unknown) unknown
        summarizeTasks(tasks #61; #91;#93;: unknown) unknown
        isOpenPlan(plan: unknown) unknown
        isLiveTaskState(state: unknown) unknown
        isNotDoneTaskState(state: unknown) unknown
        recordPlanIndexEntry(Signature31)
        indexOpenPlans(openPlans: unknown, tasksByPlan: unknown) unknown
        resolveSessionMember(Signature32)
        recordTaskClaim(Signature33)
        selectSinglePlanClaim(claims: unknown) unknown
        readAssignedAgent(task: unknown) unknown
        collectPlanTaskClaims(Signature34)
        applyClaimLinks(Signature35)
        applyWorktreeLinks(nonRoots: unknown, slugPlan: unknown, links: unknown) unknown
        propagateUpward(nonRoots: unknown, childrenByParent: unknown, links: unknown) unknown
        propagateDownward(nonRoots: unknown, byAddr: unknown, links: unknown) unknown
        applyNameGuesses(Signature36)
        applyTaskHints(Signature37)
        correlate(Signature38)
        buildPlanAgentTree(members: unknown, links: unknown) unknown
        sortPlans(plans: unknown) unknown
        buildSegments(tasks: unknown, fallbackCount #61; 0: unknown) unknown
        pickDefaultOpenPlanId(visiblePlans: unknown, agentsByPlan: unknown) unknown
        buildBoard(Signature39)
        tickAction(Signature40)
        formatFreshness(now: unknown, fetchedAt: unknown) unknown
        openTerminal(Signature41)
        resolveActiveTabId(focusInfo: unknown, spaceList: unknown) unknown
        findSplitTargetPane(focusInfo: unknown, activeTabId: unknown, paneList: unknown) unknown
        dockModRight(Signature42)
        openModInTab(Signature43)
        floatModWindow(Signature44)
        readStorageJson(key: unknown, fallback: unknown) unknown
        writeStorageJson(key: unknown, value: unknown) unknown
        runPool(items: unknown, limit: unknown, worker: unknown) unknown
        programIcon(program: unknown, size: unknown, color: unknown) unknown
        planStatusColor(t: unknown, status: unknown) unknown
        alertStatusColor(t: unknown, status: unknown) unknown
        planRowBorderColor(t: unknown, attention: unknown, selected: unknown) unknown
        agentNameColor(t: unknown, guessed: unknown, isFocused: unknown) unknown
        taskTitleColor(t: unknown, task: unknown) unknown
        formatFilterLabel(showAllPlans: unknown, boardModel: unknown) unknown
        segmentColor(t: unknown, kind: unknown) unknown
    }
    class c0141["HerdrHost"] {
        <<class>>
        -__init__(settings: Type86) unknown
        +settings: unknown
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0142["HerdrInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +term_grace: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(_name: str) Type3
        +install(_name: str) None
    }
    class c0143["src/forgetful_factory/runtime/adapters/herdr.py"] {
        <<module>>
        -_attach_command(target_id: str, session: Type3) str
    }
    class c0144["TmuxHost"] {
        <<class>>
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0145["TmuxInstall"] {
        <<class>>
        -__init__(workspace: Path, term_grace: float) unknown
        +workspace: unknown
        +term_grace: unknown
        +absent() list[str]
        +unready() list[str]
        +describe(name: str) Type3
        +install(name: str) None
    }
    class c0146["src/forgetful_factory/runtime/adapters/tmux.py"] {
        <<module>>
        +ubuntu_tmux() bool
    }
    class c0147["RuntimeSettings"] {
        <<class>>
        +kind: str
        +session: Type3
        +space: Type3
        +tab: Type3
        +ui_labels: bool
        +validate() None
    }
    class c0148["src/forgetful_factory/runtime/model.py"] {
        <<module>>
        +runtime_from_mapping(value: object) Type86
    }
    class c0149["SessionHost"] {
        <<class>>
        +spec() dict
        +how_to_attach(session_name: str) str
        +enter(target: dict) None
    }
    class c0150["CommandFailed"] {
        <<class>>
        -__init__(message: str, stderr: str, timed_out: bool) unknown
        +stderr: unknown
        +timed_out: unknown
    }
    class c0151["src/forgetful_factory/shared/command.py"] {
        <<module>>
        +run_command(arguments: list[str], timeout: float, env: Type8, stdin: Type1) str
    }
    class c0152["src/forgetful_factory/shared/env_file.py"] {
        <<module>>
        +read_env_file(path: Path) Type6
        +find_secret(name: str, env_file: Path, explicit: bool, environment: Type42) Type44
    }
    class c0153["FactoryError"] {
        <<class>>
    }
    class c0154["src/forgetful_factory/shared/executables.py"] {
        <<module>>
        +executable_path(workspace: Path) str
    }
    class c0155["src/forgetful_factory/shared/installation.py"] {
        <<module>>
        +sync_fingerprint(inputs: Type41) str
        +runtime_ready(runtime: Path, inputs: Type41, probe: str, term_grace: float) bool
        +install_environment(extra: Type8) Type6
        +run_install(Signature205)
        +check_uv(workspace: Path, term_grace: float) None
        +require_manager(manager: str) None
        +install_locks(directory: Path, names: Type40) str
        +no_installer() FactoryError
    }
    class c0156["src/forgetful_factory/shared/printable.py"] {
        <<module>>
        +printable(text: str) str
    }
    class c0157["src/forgetful_factory/shared/resource_files.py"] {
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
    class c0158["src/forgetful_factory/shared/resources.py"] {
        <<module>>
        +resource_root() Path
    }
    class c0159["src/forgetful_factory/shared/sensitive_command.py"] {
        <<module>>
        -_close_capture_streams(process: subprocess.Popen) None
        -_terminate_owned_process(process: subprocess.Popen, term_grace: float) None
        +run_owned(Signature206)
    }
    class c0160["src/forgetful_factory/shared/validation.py"] {
        <<module>>
        +nonblank(value: object, field: str) str
        +positive_duration(name: str, value: object) None
    }
    class c0161["WatchStop"] {
        <<class>>
        +requested: bool
        +interrupt(_signum: unknown, _frame: unknown) None
    }
    class c0162["src/forgetful_factory/shared/watch_stop.py"] {
        <<module>>
        +watch_stop_scope() unknown
        +check_watch_stop() None
    }
    class c0163["GitHubTicketing"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +check_ready() None
        +validate_source(source: TicketSource) None
        +is_key(text: str) bool
        +could_be_key(text: str) bool
        -_api(source: TicketSource, suffix: str, #42;arguments: str) object
        +check_access(source: TicketSource) None
        +list_labels(source: TicketSource) Type143
        +create_label(source: TicketSource, label: Label) None
        +list_open(source: TicketSource, labels: Type40) Type136
        -_ticket(source: TicketSource, item: dict) Ticket
        -_comments(source: TicketSource, number: int) Type144
        -_milestone(item: object) object
        -_validate_issue(source: TicketSource, item: dict) None
    }
    class c0164["src/forgetful_factory/ticketing/adapters/github.py"] {
        <<module>>
        -_reason(error: Exception) str
        -_malformed(source: TicketSource, what: str) SourceReadError
    }
    class c0165["Label"] {
        <<class>>
        +name: str
    }
    class c0166["SourceReadError"] {
        <<class>>
        -__init__(message: str, reason: str) unknown
        +reason: unknown
    }
    class c0167["Ticket"] {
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
    class c0168["TicketSource"] {
        <<class>>
        +provider: str
        +reference: str
        +id_prefix: str
    }
    class c0169["Ticketing"] {
        <<class>>
        +check_ready() None
        +validate_source(source: TicketSource) None
        +is_key(text: str) bool
        +could_be_key(text: str) bool
        +check_access(source: TicketSource) None
        +list_labels(source: TicketSource) Type143
        +create_label(source: TicketSource, label: Label) None
        +list_open(source: TicketSource, labels: Type40) Type136
    }
    class c0170["GitRepositories"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +origin(path: Path) str
        +discover(workspace: Path) list[Path]
    }
    class c0171["src/forgetful_factory/workspace/adapters/git/repositories.py"] {
        <<module>>
        -_resolve_repository(path: Path) Path
    }
    class c0172["GitWorktrees"] {
        <<class>>
        -__init__(command_timeout: float) unknown
        +command_timeout: unknown
        +cleanup_defaults: Type145
        +begin_cleanup_cycle() None
        +repository_identity(repository: str) str
        +target_branch(repository: str) str
        -_read_git(arguments: list[str]) str
        +inspect(repository: str, branch: str, path: str, remote: str) None
        -_repository_entries(repository: str, remote: str) Type146
        +verify_removed(repository: str, branch: str, path: str, remote: str) None
        -_verify_removed(repository: str, branch: str, path: str, remote: str) None
        +ensure(repository: str, branch: str, path: str, recorded: bool, remote: str) None
        -_inspect(repository: str, branch: str, path: str, recorded: bool, remote: str) Type147
        -_validate_registered_worktree(Signature207)
        -_validate_registration(target: Path, branch: str, path: str, match: dict) None
        -_validate_common_directory(root: Path, target: Path, path: str) str
        -_validate_target_identity(target: Path, path: str, match: dict, expected: str) None
        +dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
        -_disposal_state(Signature208)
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
    class c0173["src/forgetful_factory/workspace/adapters/git/worktrees.py"] {
        <<module>>
        -_worktree_entries(output: str) list[dict]
    }
    class c0174["LocalRepositories"] {
        <<class>>
        +origin(path: Path) str
        +discover(workspace: Path) list[Path]
    }
    class c0175["WorktreeProblem"] {
        <<class>>
        -__init__(code: str, diagnostic: str, path: Type3) unknown
        +code: unknown
        +paths: unknown
    }
    class c0176["WorktreeReadError"] {
        <<class>>
    }
    class c0177["Worktrees"] {
        <<class>>
        +begin_cleanup_cycle() None
        +repository_identity(repository: str) str
        +target_branch(repository: str) str
        +inspect(repository: str, branch: str, path: str, remote: str) None
        +ensure(repository: str, branch: str, path: str, recorded: bool, remote: str) None
        +verify_removed(repository: str, branch: str, path: str, remote: str) None
        +dispose(repository: str, branch: str, path: str, remote: str, target_branch: str) None
    }
    c0000 ..> c0000 : 70 relationships (see list)
    c0000 ..> c0001 : 59 relationships (see list)
    c0001 ..> c0001 : 77 relationships (see list)
    c0001 ..> c0140 : appendFleetNode() calls appendFleetNode()
    c0002 ..> c0002 : 2 relationships (see list)
    c0002 ..> c0014 : close() calls close()
    c0002 ..> c0048 : type in wait
    c0002 ..> c0153 : 2 relationships (see list)
    c0002 ..> c0162 : 2 relationships (see list)
    c0003 ..> c0002 : write() calls close()
    c0003 ..> c0076 : write() calls write()
    c0006 ..> c0002 : 5 relationships (see list)
    c0006 ..> c0004 : serve() constructs SessionState
    c0006 ..> c0005 : load_host() constructs _UncachedLoader
    c0006 ..> c0006 : 20 relationships (see list)
    c0006 ..> c0015 : 2 relationships (see list)
    c0006 ..> c0020 : send_line() calls send_text()
    c0006 ..> c0131 : 5 relationships (see list)
    c0007 ..> c0003 : factory_launcher() calls write()
    c0007 ..> c0007 : factory_launcher() calls runtime_directory()
    c0007 ..> c0078 : factory_launcher() calls quote()
    c0007 ..> c0153 : 2 relationships (see list)
    c0007 ..> c0157 : runtime_directory() calls check_real_path()
    c0008 ..> c0037 : main() calls list_models()
    c0009 ..> c0002 : 11 relationships (see list)
    c0009 ..> c0003 : 6 relationships (see list)
    c0009 ..> c0009 : 27 relationships (see list)
    c0009 ..> c0010 : 2 relationships (see list)
    c0009 ..> c0046 : 2 relationships (see list)
    c0009 ..> c0078 : _apply_controller_problem() calls quote()
    c0009 ..> c0131 : 2 relationships (see list)
    c0009 ..> c0153 : 10 relationships (see list)
    c0009 ..> c0157 : save() calls replace_generated_json()
    c0010 ..> c0002 : 3 relationships (see list)
    c0010 ..> c0007 : _prepare_owner_startup() calls runtime_directory()
    c0010 ..> c0009 : 3 relationships (see list)
    c0010 ..> c0010 : 5 relationships (see list)
    c0010 ..> c0012 : _prepare_owner_startup() calls read_state()
    c0010 ..> c0078 : _acquire_owner_lock() calls quote()
    c0010 ..> c0131 : main() calls create_task()
    c0010 ..> c0153 : 3 relationships (see list)
    c0011 ..> c0012 : 4 relationships (see list)
    c0011 ..> c0046 : 2 relationships (see list)
    c0011 ..> c0149 : type in __init__
    c0012 ..> c0002 : 2 relationships (see list)
    c0012 ..> c0007 : 3 relationships (see list)
    c0012 ..> c0009 : start_owner() calls run()
    c0012 ..> c0012 : 8 relationships (see list)
    c0012 ..> c0046 : 2 relationships (see list)
    c0012 ..> c0050 : report_owner_status() calls unknown_status()
    c0012 ..> c0055 : request() calls connect()
    c0012 ..> c0078 : 2 relationships (see list)
    c0012 ..> c0141 : start_owner() calls spec()
    c0012 ..> c0149 : type in start_owner
    c0012 ..> c0153 : 4 relationships (see list)
    c0012 ..> c0157 : read_state() calls read_generated_json()
    c0013 ..> c0013 : 3 relationships (see list)
    c0013 ..> c0153 : install() constructs FactoryError
    c0013 ..> c0155 : 5 relationships (see list)
    c0014 ..> c0002 : 2 relationships (see list)
    c0014 ..> c0003 : _write() calls write()
    c0014 ..> c0014 : 11 relationships (see list)
    c0014 ..> c0046 : 2 relationships (see list)
    c0014 --> c0048 : field received
    c0014 ..> c0048 : 2 relationships (see list)
    c0014 ..> c0057 : startup_hint() calls how_to_reach()
    c0014 ..> c0062 : type in __init__
    c0014 ..> c0076 : _receive() calls read()
    c0014 ..> c0141 : start() calls spec()
    c0014 ..> c0149 : type in __init__
    c0014 ..> c0153 : 7 relationships (see list)
    c0014 ..> c0162 : 3 relationships (see list)
    c0015 ..> c0002 : pin_worker() calls close()
    c0017 ..> c0002 : 4 relationships (see list)
    c0017 ..> c0003 : write_private_json_atomic() calls write()
    c0017 ..> c0016 : 9 relationships (see list)
    c0017 ..> c0017 : 24 relationships (see list)
    c0017 ..> c0074 : _read_private_json_nofollow() calls load()
    c0017 ..> c0076 : 2 relationships (see list)
    c0018 ..> c0019 : __init__() calls required_harness_executables()
    c0018 ..> c0154 : absent() calls executable_path()
    c0018 ..> c0155 : install() calls no_installer()
    c0020 ..> c0002 : _close_connection() calls wait()
    c0020 ..> c0003 : _send_and_await() calls write()
    c0020 ..> c0009 : _run_sync() calls run()
    c0020 ..> c0020 : 79 relationships (see list)
    c0020 ..> c0021 : 18 relationships (see list)
    c0020 ..> c0022 : 13 relationships (see list)
    c0020 --> c0023 : field _conn
    c0020 ..> c0023 : 8 relationships (see list)
    c0020 ..> c0024 : _match_rpc_reply() constructs _RpcReplyError
    c0020 ..> c0025 : _send_and_await() constructs _UnexpectedEof
    c0020 ..> c0026 : 12 relationships (see list)
    c0020 ..> c0131 : _open_connection() calls create_task()
    c0020 ..> c0154 : _resolve_executable() calls executable_path()
    c0021 --|> c0153 : inherits
    c0022 ..> c0026 : 2 relationships (see list)
    c0024 ..> c0002 : __init__() calls __init__()
    c0024 ..> c0021 : type in __init__
    c0024 ..> c0026 : __init__() calls _require_nonempty_str()
    c0025 ..> c0021 : type in __init__
    c0026 ..> c0021 : 7 relationships (see list)
    c0026 ..> c0022 : 2 relationships (see list)
    c0026 ..> c0026 : foreman_labels() calls _sanitize_workspace_name()
    c0027 --> c0047 : field compaction
    c0028 ..> c0002 : 8 relationships (see list)
    c0028 ..> c0003 : 7 relationships (see list)
    c0028 ..> c0016 : 5 relationships (see list)
    c0028 ..> c0017 : 8 relationships (see list)
    c0028 ..> c0020 : 5 relationships (see list)
    c0028 ..> c0027 : 23 relationships (see list)
    c0028 ..> c0028 : 141 relationships (see list)
    c0028 ..> c0033 : 3 relationships (see list)
    c0028 ..> c0040 : _enforce_pi_consent() calls saved_pi_home()
    c0028 ..> c0044 : _resolve_role_skills() calls selected_skill_files()
    c0028 ..> c0047 : _load_role_dir() constructs CompactionSettings
    c0028 ..> c0050 : _load_role_dir() calls validate_compaction()
    c0028 ..> c0074 : _read_private_json() calls load()
    c0028 ..> c0076 : 3 relationships (see list)
    c0028 ..> c0078 : herdr_role_launcher() calls quote()
    c0028 ..> c0080 : main() calls error()
    c0028 ..> c0084 : 2 relationships (see list)
    c0028 ..> c0094 : _write_pty_master() calls clear()
    c0028 ..> c0153 : 30 relationships (see list)
    c0028 ..> c0157 : 7 relationships (see list)
    c0028 ..> c0160 : 5 relationships (see list)
    c0029 ..> c0002 : 2 relationships (see list)
    c0029 ..> c0029 : 6 relationships (see list)
    c0029 ..> c0153 : 9 relationships (see list)
    c0029 ..> c0162 : _run_discovery() calls check_watch_stop()
    c0030 ..> c0012 : 3 relationships (see list)
    c0030 ..> c0032 : start() calls start_herdr_owner()
    c0030 ..> c0046 : type in __init__
    c0030 ..> c0149 : type in __init__
    c0031 ..> c0002 : 11 relationships (see list)
    c0031 ..> c0003 : 4 relationships (see list)
    c0031 ..> c0010 : relay() calls _watcher_request()
    c0031 --> c0020 : 2 relationships (see list)
    c0031 ..> c0020 : 11 relationships (see list)
    c0031 ..> c0021 : 2 relationships (see list)
    c0031 --> c0022 : field target
    c0031 ..> c0022 : 12 relationships (see list)
    c0031 ..> c0026 : _prepare_launch_resources() calls foreman_labels()
    c0031 ..> c0031 : 52 relationships (see list)
    c0031 --> c0033 : field _tailer
    c0031 ..> c0033 : 4 relationships (see list)
    c0031 ..> c0034 : 9 relationships (see list)
    c0031 ..> c0046 : 2 relationships (see list)
    c0031 ..> c0078 : _relay_request() calls quote()
    c0031 ..> c0131 : 5 relationships (see list)
    c0031 ..> c0153 : 11 relationships (see list)
    c0031 ..> c0157 : save() calls replace_generated_json()
    c0032 ..> c0002 : 3 relationships (see list)
    c0032 ..> c0007 : start_herdr_owner() calls runtime_directory()
    c0032 ..> c0010 : entrypoint() calls _prepare_owner_startup()
    c0032 ..> c0012 : start_herdr_owner() calls _reply()
    c0032 ..> c0020 : 2 relationships (see list)
    c0032 ..> c0031 : 3 relationships (see list)
    c0032 ..> c0032 : 4 relationships (see list)
    c0032 ..> c0046 : 2 relationships (see list)
    c0032 ..> c0131 : main() calls create_task()
    c0032 ..> c0141 : start_herdr_owner() calls spec()
    c0032 ..> c0149 : type in start_herdr_owner
    c0032 ..> c0153 : 2 relationships (see list)
    c0033 ..> c0002 : close() calls close()
    c0033 ..> c0076 : poll() calls read()
    c0034 ..> c0020 : 9 relationships (see list)
    c0034 ..> c0022 : 3 relationships (see list)
    c0034 ..> c0028 : 2 relationships (see list)
    c0034 ..> c0033 : 9 relationships (see list)
    c0034 ..> c0034 : 7 relationships (see list)
    c0034 ..> c0153 : 5 relationships (see list)
    c0034 ..> c0157 : create_events_log() calls check_real_path()
    c0035 ..> c0009 : 3 relationships (see list)
    c0035 ..> c0020 : 9 relationships (see list)
    c0035 --> c0022 : field target
    c0035 ..> c0022 : type in _is_confirmed_own_exit
    c0035 ..> c0026 : start() calls foreman_labels()
    c0035 --> c0033 : field _tailer
    c0035 ..> c0033 : 4 relationships (see list)
    c0035 ..> c0034 : 12 relationships (see list)
    c0035 ..> c0035 : 23 relationships (see list)
    c0035 ..> c0046 : 2 relationships (see list)
    c0035 --> c0048 : field _received
    c0035 ..> c0048 : 2 relationships (see list)
    c0035 ..> c0057 : 4 relationships (see list)
    c0035 ..> c0062 : type in __init__
    c0035 ..> c0141 : 2 relationships (see list)
    c0035 ..> c0149 : type in __init__
    c0035 --> c0153 : field _startup_cleanup_error
    c0035 ..> c0153 : 7 relationships (see list)
    c0035 ..> c0162 : 4 relationships (see list)
    c0036 ..> c0036 : 18 relationships (see list)
    c0036 ..> c0050 : _validate_agent_compaction() calls validate_compaction()
    c0036 ..> c0153 : 5 relationships (see list)
    c0036 ..> c0160 : 4 relationships (see list)
    c0037 ..> c0003 : _protect_runtime() calls write()
    c0037 ..> c0013 : _ensure_herdr_clis() calls absent()
    c0037 ..> c0018 : _ensure_herdr_clis() constructs HarnessCliInstall
    c0037 ..> c0029 : list_models() calls list_native_models()
    c0037 ..> c0036 : 2 relationships (see list)
    c0037 ..> c0037 : 38 relationships (see list)
    c0037 ..> c0038 : 4 relationships (see list)
    c0037 ..> c0040 : shared_profile() calls saved_pi_home()
    c0037 ..> c0042 : _install_resources() calls bundled_files()
    c0037 ..> c0044 : selected_launch() calls selected_skill_files()
    c0037 ..> c0049 : 5 relationships (see list)
    c0037 ..> c0074 : choose_shared_profile() calls confirm()
    c0037 ..> c0078 : require_pi_home() calls quote()
    c0037 ..> c0115 : validate_setup() calls missing_tools()
    c0037 ..> c0129 : list_models() calls role_environment()
    c0037 ..> c0134 : 9 relationships (see list)
    c0037 ..> c0153 : 19 relationships (see list)
    c0037 ..> c0154 : require_pi_home() calls executable_path()
    c0037 ..> c0157 : 13 relationships (see list)
    c0037 ..> c0159 : list_models() calls run_owned()
    c0038 ..> c0037 : prepare() calls prepare()
    c0038 ..> c0038 : 7 relationships (see list)
    c0038 ..> c0039 : 4 relationships (see list)
    c0038 ..> c0045 : __init__() constructs WorkerProfiles
    c0038 ..> c0153 : 4 relationships (see list)
    c0038 ..> c0157 : 10 relationships (see list)
    c0039 ..> c0039 : role_resources() calls selected_resources()
    c0040 ..> c0153 : saved_pi_home() constructs FactoryError
    c0040 ..> c0157 : saved_pi_home() calls read_generated_json()
    c0042 ..> c0003 : apply_update() calls write()
    c0042 ..> c0041 : 4 relationships (see list)
    c0042 ..> c0042 : 4 relationships (see list)
    c0042 ..> c0076 : bundled_files() calls read()
    c0042 ..> c0153 : 2 relationships (see list)
    c0042 ..> c0157 : plan_update() calls check_real_path()
    c0043 ..> c0040 : unready() calls saved_pi_home()
    c0043 ..> c0043 : unready() calls ready()
    c0043 ..> c0154 : 2 relationships (see list)
    c0043 ..> c0155 : 6 relationships (see list)
    c0043 ..> c0159 : ready() calls run_owned()
    c0044 ..> c0002 : _add_skill_file() calls close()
    c0044 ..> c0044 : 3 relationships (see list)
    c0044 ..> c0153 : 3 relationships (see list)
    c0045 ..> c0049 : type in prepare
    c0045 ..> c0084 : prepare() calls update()
    c0045 ..> c0157 : 3 relationships (see list)
    c0046 ..> c0160 : __post_init__() calls positive_duration()
    c0050 ..> c0047 : 2 relationships (see list)
    c0050 ..> c0049 : 6 relationships (see list)
    c0050 ..> c0050 : 15 relationships (see list)
    c0050 ..> c0153 : 10 relationships (see list)
    c0050 ..> c0160 : 8 relationships (see list)
    c0051 ..> c0049 : type in prepare_roles
    c0051 ..> c0134 : 4 relationships (see list)
    c0052 ..> c0048 : type in wait
    c0054 ..> c0002 : 2 relationships (see list)
    c0054 ..> c0054 : 15 relationships (see list)
    c0054 --> c0058 : field inbox
    c0054 ..> c0058 : 2 relationships (see list)
    c0054 ..> c0059 : type in mark
    c0054 ..> c0060 : type in __init__
    c0054 ..> c0072 : 5 relationships (see list)
    c0054 ..> c0152 : start() calls find_secret()
    c0055 ..> c0002 : 7 relationships (see list)
    c0055 ..> c0003 : tell() calls write()
    c0055 ..> c0055 : 16 relationships (see list)
    c0055 ..> c0056 : 3 relationships (see list)
    c0055 ..> c0094 : stop() calls clear()
    c0055 ..> c0131 : run() calls create_task()
    c0056 ..> c0002 : serve() calls close()
    c0056 ..> c0003 : serve() calls write()
    c0056 ..> c0055 : 3 relationships (see list)
    c0056 ..> c0056 : main() calls serve()
    c0057 ..> c0141 : 2 relationships (see list)
    c0057 ..> c0149 : type in __init__
    c0061 ..> c0060 : 3 relationships (see list)
    c0061 ..> c0153 : discord_from_mapping() constructs FactoryError
    c0063 ..> c0058 : type in receive
    c0063 ..> c0059 : type in mark
    c0064 ..> c0007 : prepare_foreman_launch() calls factory_launcher()
    c0064 ..> c0011 : 2 relationships (see list)
    c0064 ..> c0013 : build_tools() constructs AgentShellRuntimeInstall
    c0064 ..> c0014 : build_watcher() constructs AgentShellTerminal
    c0064 ..> c0018 : build_tools() constructs HarnessCliInstall
    c0064 ..> c0019 : build_tools() calls required_harness_executables()
    c0064 ..> c0028 : prepare_foreman_launch() calls herdr_role_launcher()
    c0064 ..> c0030 : 2 relationships (see list)
    c0064 ..> c0035 : build_watcher() constructs HerdrForemanTerminal
    c0064 ..> c0036 : build_tools() calls configured_workspace_harnesses()
    c0064 ..> c0037 : 6 relationships (see list)
    c0064 ..> c0043 : build_tools() constructs PiInstall
    c0064 ..> c0054 : 2 relationships (see list)
    c0064 ..> c0057 : 2 relationships (see list)
    c0064 ..> c0061 : 2 relationships (see list)
    c0064 ..> c0064 : 23 relationships (see list)
    c0064 ..> c0065 : 10 relationships (see list)
    c0064 ..> c0072 : build_watcher() calls warn()
    c0064 ..> c0074 : build_watcher() constructs FileCleanupReceipts
    c0064 ..> c0077 : 2 relationships (see list)
    c0064 ..> c0079 : build_start_foreman() constructs WorkspaceWatchLease
    c0064 ..> c0083 : build_watcher() constructs ObservedTerminal
    c0064 ..> c0086 : 4 relationships (see list)
    c0064 ..> c0107 : build_watcher() constructs CleanupCompleted
    c0064 ..> c0114 : 2 relationships (see list)
    c0064 ..> c0115 : build_team() calls missing_tools()
    c0064 ..> c0116 : build_watcher() constructs ScaffoldIssue
    c0064 ..> c0118 : 2 relationships (see list)
    c0064 ..> c0120 : 2 relationships (see list)
    c0064 ..> c0123 : 2 relationships (see list)
    c0064 ..> c0124 : 2 relationships (see list)
    c0064 ..> c0129 : prepare_foreman_launch() calls role_environment()
    c0064 ..> c0130 : build_tools() constructs ForgetfulInstall
    c0064 ..> c0131 : build_watcher() constructs ForgetfulPlanStore
    c0064 ..> c0133 : build_initialiser() constructs ForgetfulSetup
    c0064 ..> c0134 : type in build_tools
    c0064 ..> c0141 : build_host() constructs HerdrHost
    c0064 ..> c0147 : 10 relationships (see list)
    c0064 ..> c0148 : loaded_runtime() calls runtime_from_mapping()
    c0064 ..> c0149 : type in build_host
    c0064 ..> c0153 : 5 relationships (see list)
    c0064 ..> c0163 : 3 relationships (see list)
    c0064 ..> c0169 : type in select_ticketing
    c0064 ..> c0170 : 2 relationships (see list)
    c0064 ..> c0172 : build_watcher() constructs GitWorktrees
    c0065 --> c0046 : field agentshell
    c0065 ..> c0160 : __post_init__() calls positive_duration()
    c0066 ..> c0002 : export_herdr_mod() calls close()
    c0066 ..> c0003 : 2 relationships (see list)
    c0066 ..> c0066 : 7 relationships (see list)
    c0066 ..> c0076 : _read_existing_file() calls read()
    c0066 ..> c0153 : 4 relationships (see list)
    c0066 ..> c0156 : main() calls printable()
    c0066 ..> c0157 : 2 relationships (see list)
    c0066 ..> c0158 : _read_bundled_mod_files() calls resource_root()
    c0067 --> c0086 : field config
    c0067 --> c0134 : field connection
    c0068 ..> c0037 : ensure_pi_profile() calls choose_shared_profile()
    c0068 ..> c0067 : 2 relationships (see list)
    c0068 ..> c0068 : 3 relationships (see list)
    c0068 ..> c0069 : 2 relationships (see list)
    c0068 ..> c0114 : type in __init__
    c0069 ..> c0002 : 2 relationships (see list)
    c0069 ..> c0009 : 2 relationships (see list)
    c0069 ..> c0011 : _watch_status() calls report()
    c0069 ..> c0012 : 7 relationships (see list)
    c0069 ..> c0013 : _discover_worker_models() calls absent()
    c0069 ..> c0018 : _discover_worker_models() constructs HarnessCliInstall
    c0069 ..> c0032 : _launch_setup_foreman() calls start_herdr_owner()
    c0069 ..> c0037 : 11 relationships (see list)
    c0069 ..> c0049 : 12 relationships (see list)
    c0069 ..> c0050 : _start_initial_setup() calls validate_initial_agents()
    c0069 ..> c0064 : 8 relationships (see list)
    c0069 ..> c0065 : 11 relationships (see list)
    c0069 ..> c0066 : main() calls run_herdr_mod_command()
    c0069 ..> c0067 : 3 relationships (see list)
    c0069 ..> c0068 : 6 relationships (see list)
    c0069 ..> c0069 : 69 relationships (see list)
    c0069 ..> c0070 : _select_numbered() calls parse_numbered_selection()
    c0069 ..> c0071 : main() calls update_resources()
    c0069 ..> c0072 : 3 relationships (see list)
    c0069 ..> c0073 : _watch_locked() calls load_configuration()
    c0069 ..> c0074 : _initialise_locked() calls load()
    c0069 ..> c0076 : 2 relationships (see list)
    c0069 ..> c0077 : _initialise_locked() constructs TomlConfigurationStore
    c0069 ..> c0078 : 5 relationships (see list)
    c0069 ..> c0079 : 4 relationships (see list)
    c0069 ..> c0084 : _prompt_workers() calls update()
    c0069 ..> c0085 : _watch_locked() calls observe_plain_watch()
    c0069 ..> c0086 : 5 relationships (see list)
    c0069 ..> c0087 : _connection() calls validate()
    c0069 ..> c0112 : 2 relationships (see list)
    c0069 ..> c0114 : 19 relationships (see list)
    c0069 ..> c0127 : _complete_setup() calls uses_browser_login()
    c0069 ..> c0128 : 2 relationships (see list)
    c0069 ..> c0134 : 8 relationships (see list)
    c0069 ..> c0141 : _launch_setup_foreman() calls spec()
    c0069 ..> c0147 : 4 relationships (see list)
    c0069 ..> c0153 : 26 relationships (see list)
    c0069 ..> c0156 : 4 relationships (see list)
    c0069 ..> c0157 : 2 relationships (see list)
    c0069 ..> c0162 : _watch_locked() calls watch_stop_scope()
    c0070 ..> c0153 : parse_numbered_selection() constructs FactoryError
    c0071 ..> c0006 : _refresh_role_runtime() calls ready()
    c0071 ..> c0012 : update_resources() calls read_state()
    c0071 ..> c0013 : 2 relationships (see list)
    c0071 ..> c0028 : _refresh_role_runtime() calls herdr_role_launcher()
    c0071 ..> c0037 : update_resources() calls validate_bundled_resources()
    c0071 ..> c0042 : 2 relationships (see list)
    c0071 ..> c0064 : 3 relationships (see list)
    c0071 ..> c0065 : type in update_resources
    c0071 ..> c0071 : 2 relationships (see list)
    c0071 ..> c0079 : 2 relationships (see list)
    c0071 ..> c0153 : 3 relationships (see list)
    c0072 ..> c0002 : close() calls close()
    c0072 ..> c0003 : _log() calls write()
    c0072 ..> c0072 : 9 relationships (see list)
    c0072 --> c0080 : field log
    c0072 ..> c0080 : 8 relationships (see list)
    c0072 ..> c0156 : 2 relationships (see list)
    c0073 ..> c0074 : load_configuration() calls load()
    c0073 ..> c0077 : load_configuration() constructs TomlConfigurationStore
    c0073 ..> c0086 : type in load_configuration
    c0073 ..> c0153 : load_configuration() constructs FactoryError
    c0074 ..> c0002 : _load() calls close()
    c0074 ..> c0074 : 5 relationships (see list)
    c0074 ..> c0075 : 2 relationships (see list)
    c0074 ..> c0076 : _load() calls read()
    c0074 ..> c0097 : type in confirm_plans
    c0074 ..> c0099 : type in confirm
    c0074 ..> c0101 : 3 relationships (see list)
    c0074 ..> c0153 : 2 relationships (see list)
    c0074 ..> c0157 : 2 relationships (see list)
    c0074 ..> c0162 : 3 relationships (see list)
    c0075 ..> c0075 : _rows() calls _identity()
    c0076 ..> c0157 : 2 relationships (see list)
    c0077 ..> c0002 : 2 relationships (see list)
    c0077 ..> c0003 : 2 relationships (see list)
    c0077 ..> c0074 : load() calls load()
    c0077 ..> c0078 : save() calls _render_toml_lines()
    c0077 ..> c0086 : 2 relationships (see list)
    c0077 ..> c0087 : load() calls from_mapping()
    c0077 ..> c0153 : 2 relationships (see list)
    c0078 ..> c0078 : 5 relationships (see list)
    c0078 ..> c0086 : 2 relationships (see list)
    c0079 ..> c0002 : _hold_directory() calls close()
    c0079 ..> c0079 : hold() calls _hold_directory()
    c0079 ..> c0153 : _hold_directory() constructs FactoryError
    c0080 ..> c0002 : close() calls close()
    c0080 ..> c0080 : 3 relationships (see list)
    c0080 ..> c0081 : __init__() constructs _Handler
    c0080 ..> c0082 : __init__() constructs _PrintableFormatter
    c0080 ..> c0085 : __init__() calls private_watch_directory()
    c0082 ..> c0156 : format() calls printable()
    c0083 ..> c0002 : 5 relationships (see list)
    c0083 ..> c0048 : type in wait
    c0083 ..> c0050 : __init__() calls unknown_status()
    c0083 ..> c0052 : type in __init__
    c0083 ..> c0084 : 3 relationships (see list)
    c0084 ..> c0055 : __enter__() calls listen()
    c0084 ..> c0083 : 2 relationships (see list)
    c0084 ..> c0084 : 9 relationships (see list)
    c0084 ..> c0085 : 7 relationships (see list)
    c0084 ..> c0157 : 2 relationships (see list)
    c0085 ..> c0050 : plain_watch_status() calls unknown_status()
    c0085 ..> c0055 : plain_watch_status() calls connect()
    c0085 ..> c0076 : _read_discovery() calls read()
    c0085 ..> c0084 : 4 relationships (see list)
    c0085 ..> c0085 : 8 relationships (see list)
    c0085 ..> c0153 : private_watch_directory() constructs FactoryError
    c0085 ..> c0157 : 2 relationships (see list)
    c0086 --> c0060 : field discord
    c0086 --> c0088 : field repository
    c0086 --> c0134 : field forgetful
    c0086 --> c0147 : field runtime
    c0087 ..> c0061 : from_mapping() calls discord_from_mapping()
    c0087 ..> c0086 : 3 relationships (see list)
    c0087 ..> c0087 : from_mapping() calls validate()
    c0087 ..> c0088 : from_mapping() constructs RepositoryReference
    c0087 ..> c0134 : validate() calls validate()
    c0087 ..> c0135 : from_mapping() calls connection_from_mapping()
    c0087 ..> c0148 : from_mapping() calls runtime_from_mapping()
    c0087 ..> c0153 : 2 relationships (see list)
    c0087 ..> c0160 : 2 relationships (see list)
    c0087 ..> c0168 : from_mapping() constructs TicketSource
    c0088 --> c0168 : field work_source
    c0089 --|> c0091 : inherits
    c0090 --|> c0091 : inherits
    c0091 --|> c0153 : inherits
    c0092 --|> c0091 : inherits
    c0093 --|> c0091 : inherits
    c0094 ..> c0002 : 2 relationships (see list)
    c0094 ..> c0094 : send() calls note()
    c0094 ..> c0095 : 2 relationships (see list)
    c0094 ..> c0153 : 2 relationships (see list)
    c0098 ..> c0097 : type in confirm_plans
    c0098 ..> c0099 : type in confirm
    c0098 ..> c0101 : type in load
    c0100 ..> c0086 : 2 relationships (see list)
    c0101 --> c0097 : field plans
    c0101 --> c0099 : field sets
    c0104 ..> c0048 : type in _post
    c0104 ..> c0052 : type in __init__
    c0104 ..> c0054 : 4 relationships (see list)
    c0104 ..> c0058 : type in _deliver
    c0104 ..> c0063 : type in __init__
    c0104 ..> c0104 : 6 relationships (see list)
    c0104 ..> c0105 : 4 relationships (see list)
    c0104 ..> c0106 : stop() calls stop_reason()
    c0105 ..> c0002 : 4 relationships (see list)
    c0105 ..> c0048 : type in wait
    c0105 ..> c0104 : 4 relationships (see list)
    c0105 ..> c0105 : __init__() constructs _SharedTerminal
    c0107 ..> c0002 : 6 relationships (see list)
    c0107 ..> c0011 : _dispose() calls report()
    c0107 ..> c0074 : 3 relationships (see list)
    c0107 ..> c0084 : 4 relationships (see list)
    c0107 ..> c0091 : 8 relationships (see list)
    c0107 ..> c0094 : 12 relationships (see list)
    c0107 --> c0097 : field finished_plans
    c0107 ..> c0097 : 2 relationships (see list)
    c0107 ..> c0098 : type in __init__
    c0107 --> c0099 : field confirmed
    c0107 ..> c0099 : 3 relationships (see list)
    c0107 ..> c0107 : 35 relationships (see list)
    c0107 ..> c0108 : 7 relationships (see list)
    c0107 ..> c0109 : 6 relationships (see list)
    c0107 ..> c0113 : 9 relationships (see list)
    c0107 ..> c0131 : 8 relationships (see list)
    c0107 ..> c0137 : _check_summaries() constructs PlanningReadError
    c0107 ..> c0153 : type in _read_problem
    c0107 ..> c0163 : _in_scope() calls could_be_key()
    c0107 ..> c0169 : type in __init__
    c0107 ..> c0172 : 4 relationships (see list)
    c0107 ..> c0177 : type in __init__
    c0111 ..> c0110 : validate_cleanup_marker() constructs CleanupMarkerError
    c0111 ..> c0124 : validate_cleanup_marker() calls is_change_request()
    c0111 ..> c0125 : type in validate_cleanup_marker
    c0111 ..> c0126 : type in validate_cleanup_marker
    c0112 ..> c0003 : agree_definition_of_done() calls write()
    c0112 ..> c0072 : 2 relationships (see list)
    c0112 ..> c0076 : 2 relationships (see list)
    c0112 ..> c0086 : type in agree_definition_of_done
    c0112 ..> c0096 : type in agree_definition_of_done
    c0112 ..> c0112 : agree_definition_of_done() calls _deployment_agreement()
    c0112 ..> c0153 : 2 relationships (see list)
    c0113 ..> c0086 : type in __init__
    c0113 ..> c0088 : 3 relationships (see list)
    c0113 ..> c0090 : 2 relationships (see list)
    c0113 ..> c0091 : 5 relationships (see list)
    c0113 ..> c0113 : 2 relationships (see list)
    c0113 ..> c0124 : check_source() calls repository()
    c0113 ..> c0125 : type in check_source
    c0113 ..> c0126 : type in __init__
    c0113 ..> c0131 : ownership() calls tasks()
    c0113 ..> c0136 : type in __init__
    c0113 ..> c0163 : 2 relationships (see list)
    c0113 ..> c0167 : 2 relationships (see list)
    c0113 ..> c0168 : snapshot() constructs TicketSource
    c0113 ..> c0169 : type in __init__
    c0113 ..> c0170 : check_repository() calls origin()
    c0113 ..> c0174 : type in __init__
    c0114 ..> c0009 : initialise() calls save()
    c0114 ..> c0013 : prepare_foreman() calls install()
    c0114 ..> c0037 : prepare_foreman() calls prepare()
    c0114 ..> c0051 : type in __init__
    c0114 ..> c0074 : 2 relationships (see list)
    c0114 ..> c0086 : 6 relationships (see list)
    c0114 ..> c0087 : 3 relationships (see list)
    c0114 ..> c0088 : 2 relationships (see list)
    c0114 ..> c0100 : type in __init__
    c0114 ..> c0102 : type in __init__
    c0114 ..> c0104 : check_foreman() calls check()
    c0114 ..> c0114 : 3 relationships (see list)
    c0114 ..> c0115 : 2 relationships (see list)
    c0114 ..> c0124 : 2 relationships (see list)
    c0114 ..> c0126 : type in __init__
    c0114 ..> c0128 : check_foreman() calls login()
    c0114 ..> c0134 : 2 relationships (see list)
    c0114 ..> c0138 : type in __init__
    c0114 ..> c0153 : 5 relationships (see list)
    c0114 ..> c0163 : 4 relationships (see list)
    c0114 ..> c0165 : 2 relationships (see list)
    c0114 ..> c0168 : 3 relationships (see list)
    c0114 ..> c0169 : type in __init__
    c0114 ..> c0170 : 3 relationships (see list)
    c0114 ..> c0174 : type in __init__
    c0115 ..> c0013 : 3 relationships (see list)
    c0115 ..> c0102 : 2 relationships (see list)
    c0116 ..> c0084 : recover() calls snapshot()
    c0116 ..> c0086 : type in __init__
    c0116 ..> c0088 : 3 relationships (see list)
    c0116 ..> c0089 : preflight() constructs IntakeProblem
    c0116 ..> c0091 : 8 relationships (see list)
    c0116 ..> c0092 : 5 relationships (see list)
    c0116 ..> c0093 : 5 relationships (see list)
    c0116 ..> c0104 : check() calls check()
    c0116 ..> c0111 : _ensure_mapping() calls validate_cleanup_marker()
    c0116 ..> c0113 : 11 relationships (see list)
    c0116 ..> c0114 : preflight() calls inspect()
    c0116 ..> c0116 : 22 relationships (see list)
    c0116 ..> c0117 : _initial_mappings() calls worktree_name()
    c0116 ..> c0126 : type in __init__
    c0116 ..> c0131 : 12 relationships (see list)
    c0116 ..> c0136 : type in __init__
    c0116 ..> c0153 : _is_unfinished_factory_plan() constructs FactoryError
    c0116 ..> c0167 : 8 relationships (see list)
    c0116 ..> c0168 : type in _repository
    c0116 ..> c0169 : type in __init__
    c0116 ..> c0172 : 3 relationships (see list)
    c0116 ..> c0174 : type in __init__
    c0116 ..> c0177 : type in __init__
    c0117 ..> c0167 : type in worktree_name
    c0118 ..> c0002 : run() calls start()
    c0118 ..> c0011 : 2 relationships (see list)
    c0118 ..> c0037 : run() calls prepare()
    c0118 ..> c0053 : type in __init__
    c0118 ..> c0062 : type in __init__
    c0118 ..> c0079 : run() calls hold()
    c0118 ..> c0103 : type in __init__
    c0118 ..> c0153 : run() constructs FactoryError
    c0119 --> c0167 : field issue
    c0120 ..> c0002 : 15 relationships (see list)
    c0120 ..> c0011 : 6 relationships (see list)
    c0120 ..> c0033 : _watch() calls poll()
    c0120 ..> c0037 : _process_issue() calls prepare()
    c0120 ..> c0052 : type in __init__
    c0120 ..> c0054 : _watch() calls online()
    c0120 ..> c0055 : _watch() calls stop()
    c0120 ..> c0063 : type in __init__
    c0120 ..> c0086 : 6 relationships (see list)
    c0120 ..> c0088 : 5 relationships (see list)
    c0120 ..> c0090 : 2 relationships (see list)
    c0120 ..> c0091 : 3 relationships (see list)
    c0120 ..> c0092 : 2 relationships (see list)
    c0120 ..> c0094 : 30 relationships (see list)
    c0120 ..> c0104 : 3 relationships (see list)
    c0120 ..> c0107 : type in __init__
    c0120 ..> c0113 : _check_pending_repositories() calls check_repository()
    c0120 ..> c0116 : 5 relationships (see list)
    c0120 ..> c0119 : 13 relationships (see list)
    c0120 ..> c0120 : 36 relationships (see list)
    c0120 ..> c0121 : 21 relationships (see list)
    c0120 ..> c0122 : 2 relationships (see list)
    c0120 ..> c0153 : _read_issues() constructs FactoryError
    c0120 ..> c0162 : 3 relationships (see list)
    c0120 ..> c0163 : _read_issues() calls list_open()
    c0120 ..> c0167 : 15 relationships (see list)
    c0120 ..> c0168 : 8 relationships (see list)
    c0120 ..> c0169 : type in __init__
    c0121 --> c0088 : field pending_repositories
    c0121 --> c0119 : 2 relationships (see list)
    c0121 --> c0167 : field pending_lookup
    c0121 --> c0168 : 2 relationships (see list)
    c0123 ..> c0037 : _setup() calls validate_completion()
    c0123 ..> c0050 : _without_live_plain() calls unknown_status()
    c0123 ..> c0051 : type in __init__
    c0123 ..> c0053 : type in __init__
    c0123 ..> c0074 : _setup() calls load()
    c0123 ..> c0100 : type in __init__
    c0123 ..> c0123 : 3 relationships (see list)
    c0124 ..> c0125 : 3 relationships (see list)
    c0124 ..> c0153 : repository() constructs FactoryError
    c0126 ..> c0125 : 2 relationships (see list)
    c0127 ..> c0012 : uses_browser_login() calls request()
    c0127 ..> c0076 : uses_browser_login() calls read()
    c0127 ..> c0134 : type in uses_browser_login
    c0128 ..> c0128 : 7 relationships (see list)
    c0128 ..> c0129 : 2 relationships (see list)
    c0128 ..> c0134 : 7 relationships (see list)
    c0128 ..> c0153 : 5 relationships (see list)
    c0128 ..> c0159 : 2 relationships (see list)
    c0128 ..> c0162 : command() calls check_watch_stop()
    c0129 ..> c0084 : role_environment() calls update()
    c0129 ..> c0134 : type in role_environment
    c0129 ..> c0154 : role_environment() calls executable_path()
    c0130 ..> c0130 : 6 relationships (see list)
    c0130 ..> c0134 : type in __init__
    c0130 ..> c0153 : _python() constructs FactoryError
    c0130 ..> c0154 : _selected() calls executable_path()
    c0130 ..> c0155 : 7 relationships (see list)
    c0130 ..> c0159 : _python() calls run_owned()
    c0131 ..> c0104 : check() calls check()
    c0131 ..> c0128 : 2 relationships (see list)
    c0131 ..> c0131 : 12 relationships (see list)
    c0131 ..> c0132 : 3 relationships (see list)
    c0131 ..> c0134 : type in __init__
    c0131 ..> c0137 : 4 relationships (see list)
    c0133 ..> c0104 : check() calls check()
    c0133 ..> c0127 : uses_browser_login() calls uses_browser_login()
    c0133 ..> c0128 : 5 relationships (see list)
    c0133 ..> c0133 : 4 relationships (see list)
    c0133 ..> c0134 : 6 relationships (see list)
    c0134 ..> c0134 : validate() calls _validate_server()
    c0134 ..> c0135 : _validate_server() calls loopback_host()
    c0134 ..> c0153 : 2 relationships (see list)
    c0134 ..> c0160 : 2 relationships (see list)
    c0135 ..> c0134 : 3 relationships (see list)
    c0135 ..> c0153 : connection_from_mapping() constructs FactoryError
    c0137 --|> c0153 : inherits
    c0138 ..> c0134 : 6 relationships (see list)
    c0139 ..> c0139 : 70 relationships (see list)
    c0139 ..> c0140 : 59 relationships (see list)
    c0140 ..> c0001 : appendFleetNode() calls appendFleetNode()
    c0140 ..> c0140 : 77 relationships (see list)
    c0141 ..> c0009 : enter() calls run()
    c0141 ..> c0143 : 2 relationships (see list)
    c0141 ..> c0147 : type in __init__
    c0141 ..> c0153 : enter() constructs FactoryError
    c0142 ..> c0154 : absent() calls executable_path()
    c0142 ..> c0155 : install() calls no_installer()
    c0143 ..> c0078 : _attach_command() calls quote()
    c0144 ..> c0009 : enter() calls run()
    c0144 ..> c0153 : enter() constructs FactoryError
    c0145 ..> c0146 : 2 relationships (see list)
    c0145 ..> c0153 : install() constructs FactoryError
    c0145 ..> c0154 : absent() calls executable_path()
    c0145 ..> c0155 : 2 relationships (see list)
    c0147 ..> c0153 : validate() constructs FactoryError
    c0147 ..> c0160 : validate() calls nonblank()
    c0148 ..> c0147 : 3 relationships (see list)
    c0148 ..> c0153 : runtime_from_mapping() constructs FactoryError
    c0150 ..> c0002 : __init__() calls __init__()
    c0150 --|> c0153 : inherits
    c0151 ..> c0009 : run_command() calls run()
    c0151 ..> c0150 : run_command() constructs CommandFailed
    c0151 ..> c0153 : run_command() constructs FactoryError
    c0151 ..> c0162 : run_command() calls check_watch_stop()
    c0152 ..> c0152 : find_secret() calls read_env_file()
    c0155 ..> c0076 : install_locks() calls read()
    c0155 ..> c0153 : 6 relationships (see list)
    c0155 ..> c0155 : 4 relationships (see list)
    c0155 ..> c0157 : install_locks() calls write_new()
    c0155 ..> c0159 : 3 relationships (see list)
    c0157 ..> c0002 : 2 relationships (see list)
    c0157 ..> c0003 : 3 relationships (see list)
    c0157 ..> c0074 : read_generated_json() calls load()
    c0157 ..> c0153 : 6 relationships (see list)
    c0157 ..> c0157 : 9 relationships (see list)
    c0159 ..> c0002 : 2 relationships (see list)
    c0159 ..> c0153 : run_owned() constructs FactoryError
    c0159 ..> c0159 : 2 relationships (see list)
    c0159 ..> c0162 : run_owned() calls check_watch_stop()
    c0160 ..> c0153 : nonblank() constructs FactoryError
    c0162 ..> c0033 : watch_stop_scope() calls reset()
    c0162 ..> c0161 : watch_stop_scope() constructs WatchStop
    c0163 ..> c0151 : 2 relationships (see list)
    c0163 ..> c0153 : 3 relationships (see list)
    c0163 ..> c0163 : 9 relationships (see list)
    c0163 ..> c0164 : 7 relationships (see list)
    c0163 ..> c0165 : 3 relationships (see list)
    c0163 ..> c0166 : _api() constructs SourceReadError
    c0163 ..> c0167 : 3 relationships (see list)
    c0163 ..> c0168 : 9 relationships (see list)
    c0164 ..> c0166 : 2 relationships (see list)
    c0164 ..> c0168 : type in _malformed
    c0166 ..> c0002 : __init__() calls __init__()
    c0166 --|> c0153 : inherits
    c0167 --> c0168 : field source
    c0169 ..> c0165 : 2 relationships (see list)
    c0169 ..> c0167 : type in list_open
    c0169 ..> c0168 : 5 relationships (see list)
    c0170 ..> c0151 : origin() calls run_command()
    c0170 ..> c0153 : origin() constructs FactoryError
    c0170 ..> c0171 : origin() calls _resolve_repository()
    c0171 ..> c0153 : _resolve_repository() constructs FactoryError
    c0172 ..> c0003 : ensure() calls write()
    c0172 ..> c0078 : _network_git() calls quote()
    c0172 ..> c0094 : begin_cleanup_cycle() calls clear()
    c0172 ..> c0151 : 4 relationships (see list)
    c0172 --> c0153 : field cleanup_defaults
    c0172 ..> c0153 : ensure() constructs FactoryError
    c0172 ..> c0162 : ensure() calls check_watch_stop()
    c0172 ..> c0172 : 35 relationships (see list)
    c0172 ..> c0173 : _repository_entries() calls _worktree_entries()
    c0172 ..> c0175 : 14 relationships (see list)
    c0172 ..> c0176 : 6 relationships (see list)
    c0175 ..> c0002 : __init__() calls __init__()
    c0175 --|> c0153 : inherits
    c0176 --|> c0153 : inherits
```

## Source index

- c0000: `ForgetfulFactoryMod` — `docs/herdr-mod/forgetful-factory/main.js`:1352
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
- c0016: `AgyPtyCompactionState` —
  `src/forgetful_factory/agents/adapters/herdr/agy_compaction.py`:39
- c0017: `src/forgetful_factory/agents/adapters/herdr/agy_compaction.py` —
  `src/forgetful_factory/agents/adapters/herdr/agy_compaction.py`:1
- c0018: `HarnessCliInstall` — `src/forgetful_factory/agents/adapters/herdr/cli_install.py`:29
- c0019: `src/forgetful_factory/agents/adapters/herdr/cli_install.py` —
  `src/forgetful_factory/agents/adapters/herdr/cli_install.py`:1
- c0020: `HerdrClient` — `src/forgetful_factory/agents/adapters/herdr/client.py`:221
- c0021: `HerdrError` — `src/forgetful_factory/agents/adapters/herdr/client.py`:31
- c0022: `HerdrTarget` — `src/forgetful_factory/agents/adapters/herdr/client.py`:63
- c0023: `_ConnectProcess` — `src/forgetful_factory/agents/adapters/herdr/client.py`:205
- c0024: `_RpcReplyError` — `src/forgetful_factory/agents/adapters/herdr/client.py`:951
- c0025: `_UnexpectedEof` — `src/forgetful_factory/agents/adapters/herdr/client.py`:945
- c0026: `src/forgetful_factory/agents/adapters/herdr/client.py` —
  `src/forgetful_factory/agents/adapters/herdr/client.py`:1
- c0027: `RoleDefinition` — `src/forgetful_factory/agents/adapters/herdr/launcher.py`:366
- c0028: `src/forgetful_factory/agents/adapters/herdr/launcher.py` —
  `src/forgetful_factory/agents/adapters/herdr/launcher.py`:1
- c0029: `src/forgetful_factory/agents/adapters/herdr/model_catalog.py` —
  `src/forgetful_factory/agents/adapters/herdr/model_catalog.py`:1
- c0030: `HerdrForemanOwner` — `src/forgetful_factory/agents/adapters/herdr/owner.py`:143
- c0031: `HerdrOwnerDaemon` — `src/forgetful_factory/agents/adapters/herdr/owner.py`:179
- c0032: `src/forgetful_factory/agents/adapters/herdr/owner.py` —
  `src/forgetful_factory/agents/adapters/herdr/owner.py`:1
- c0033: `EventLogTailer` — `src/forgetful_factory/agents/adapters/herdr/supervision.py`:96
- c0034: `src/forgetful_factory/agents/adapters/herdr/supervision.py` —
  `src/forgetful_factory/agents/adapters/herdr/supervision.py`:1
- c0035: `HerdrForemanTerminal` — `src/forgetful_factory/agents/adapters/herdr/terminal.py`:42
- c0036: `src/forgetful_factory/agents/adapters/pi/agent_definitions.py` —
  `src/forgetful_factory/agents/adapters/pi/agent_definitions.py`:1
- c0037: `PiAgentTeam` — `src/forgetful_factory/agents/adapters/pi/agent_team.py`:53
- c0038: `CoordinatorProfiles` —
  `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py`:48
- c0039: `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py` —
  `src/forgetful_factory/agents/adapters/pi/coordinator_profiles.py`:1
- c0040: `src/forgetful_factory/agents/adapters/pi/native_home.py` —
  `src/forgetful_factory/agents/adapters/pi/native_home.py`:1
- c0041: `ResourceUpdate` — `src/forgetful_factory/agents/adapters/pi/role_resources.py`:44
- c0042: `src/forgetful_factory/agents/adapters/pi/role_resources.py` —
  `src/forgetful_factory/agents/adapters/pi/role_resources.py`:1
- c0043: `PiInstall` — `src/forgetful_factory/agents/adapters/pi/runtime_install.py`:22
- c0044: `src/forgetful_factory/agents/adapters/pi/selected_skills.py` —
  `src/forgetful_factory/agents/adapters/pi/selected_skills.py`:1
- c0045: `WorkerProfiles` — `src/forgetful_factory/agents/adapters/pi/worker_profiles.py`:16
- c0046: `AgentShellLifecycleDeadlines` — `src/forgetful_factory/agents/model.py`:255
- c0047: `CompactionSettings` — `src/forgetful_factory/agents/model.py`:11
- c0048: `ForemanReply` — `src/forgetful_factory/agents/model.py`:35
- c0049: `InitialAgentChoices` — `src/forgetful_factory/agents/model.py`:43
- c0050: `src/forgetful_factory/agents/model.py` — `src/forgetful_factory/agents/model.py`:1
- c0051: `AgentTeam` — `src/forgetful_factory/agents/ports.py`:38
- c0052: `ForemanTerminal` — `src/forgetful_factory/agents/ports.py`:9
- c0053: `PersistentForeman` — `src/forgetful_factory/agents/ports.py`:22
- c0054: `DiscordLink` — `src/forgetful_factory/channels/adapters/discord/link.py`:25
- c0055: `Relay` — `src/forgetful_factory/channels/adapters/discord/relay.py`:78
- c0056: `src/forgetful_factory/channels/adapters/discord/relay.py` —
  `src/forgetful_factory/channels/adapters/discord/relay.py`:1
- c0057: `TerminalChannel` — `src/forgetful_factory/channels/adapters/terminal.py`:8
- c0058: `ChatMessage` — `src/forgetful_factory/channels/model.py`:22
- c0059: `Delivery` — `src/forgetful_factory/channels/model.py`:13
- c0060: `DiscordSettings` — `src/forgetful_factory/channels/model.py`:29
- c0061: `src/forgetful_factory/channels/model.py` — `src/forgetful_factory/channels/model.py`:1
- c0062: `Channel` — `src/forgetful_factory/channels/ports.py`:6
- c0063: `ChatChannel` — `src/forgetful_factory/channels/ports.py`:16
- c0064: `src/forgetful_factory/cli/bootstrap.py` — `src/forgetful_factory/cli/bootstrap.py`:1
- c0065: `DeadlinePolicy` — `src/forgetful_factory/cli/deadlines.py`:9
- c0066: `src/forgetful_factory/cli/herdr_mod.py` — `src/forgetful_factory/cli/herdr_mod.py`:1
- c0067: `_InitialSetupState` — `src/forgetful_factory/cli/main.py`:895
- c0068: `_PiSetupTracker` — `src/forgetful_factory/cli/main.py`:1051
- c0069: `src/forgetful_factory/cli/main.py` — `src/forgetful_factory/cli/main.py`:1
- c0070: `src/forgetful_factory/cli/numbered_selection.py` —
  `src/forgetful_factory/cli/numbered_selection.py`:1
- c0071: `src/forgetful_factory/cli/resource_update.py` —
  `src/forgetful_factory/cli/resource_update.py`:1
- c0072: `WatchOutput` — `src/forgetful_factory/cli/watch_output.py`:12
- c0073: `src/forgetful_factory/configuration.py` — `src/forgetful_factory/configuration.py`:1
- c0074: `FileCleanupReceipts` — `src/forgetful_factory/factory/adapters/cleanup_receipts.py`:60
- c0075: `src/forgetful_factory/factory/adapters/cleanup_receipts.py` —
  `src/forgetful_factory/factory/adapters/cleanup_receipts.py`:1
- c0076: `MarkdownAgreement` — `src/forgetful_factory/factory/adapters/markdown_agreement.py`:7
- c0077: `TomlConfigurationStore` —
  `src/forgetful_factory/factory/adapters/toml_configuration.py`:71
- c0078: `src/forgetful_factory/factory/adapters/toml_configuration.py` —
  `src/forgetful_factory/factory/adapters/toml_configuration.py`:1
- c0079: `WorkspaceWatchLease` — `src/forgetful_factory/factory/adapters/watch_lease.py`:10
- c0080: `WatchLog` — `src/forgetful_factory/factory/adapters/watch_log.py`:26
- c0081: `_Handler` — `src/forgetful_factory/factory/adapters/watch_log.py`:14
- c0082: `_PrintableFormatter` — `src/forgetful_factory/factory/adapters/watch_log.py`:21
- c0083: `ObservedTerminal` — `src/forgetful_factory/factory/adapters/watch_status.py`:253
- c0084: `PlainWatchObservation` — `src/forgetful_factory/factory/adapters/watch_status.py`:135
- c0085: `src/forgetful_factory/factory/adapters/watch_status.py` —
  `src/forgetful_factory/factory/adapters/watch_status.py`:1
- c0086: `FactoryConfiguration` — `src/forgetful_factory/factory/model/configuration.py`:16
- c0087: `src/forgetful_factory/factory/model/configuration.py` —
  `src/forgetful_factory/factory/model/configuration.py`:1
- c0088: `RepositoryReference` — `src/forgetful_factory/factory/model/repositories.py`:7
- c0089: `IntakeProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:164
- c0090: `RepositoryProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:160
- c0091: `ScaffoldProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:140
- c0092: `ScaffoldReadProblem` — `src/forgetful_factory/factory/model/watcher_problems.py`:156
- c0093: `UncertainScaffold` — `src/forgetful_factory/factory/model/watcher_problems.py`:168
- c0094: `WatcherAlerts` — `src/forgetful_factory/factory/model/watcher_problems.py`:172
- c0095: `src/forgetful_factory/factory/model/watcher_problems.py` —
  `src/forgetful_factory/factory/model/watcher_problems.py`:1
- c0096: `AgreementStore` — `src/forgetful_factory/factory/ports.py`:65
- c0097: `CleanupPlan` — `src/forgetful_factory/factory/ports.py`:39
- c0098: `CleanupReceipts` — `src/forgetful_factory/factory/ports.py`:53
- c0099: `CleanupSet` — `src/forgetful_factory/factory/ports.py`:21
- c0100: `ConfigurationStore` — `src/forgetful_factory/factory/ports.py`:10
- c0101: `FinishedCleanup` — `src/forgetful_factory/factory/ports.py`:48
- c0102: `ToolInstaller` — `src/forgetful_factory/factory/ports.py`:81
- c0103: `WatchLease` — `src/forgetful_factory/factory/ports.py`:16
- c0104: `ChatRelay` — `src/forgetful_factory/factory/services/chat_relay.py`:29
- c0105: `_SharedTerminal` — `src/forgetful_factory/factory/services/chat_relay.py`:161
- c0106: `src/forgetful_factory/factory/services/chat_relay.py` —
  `src/forgetful_factory/factory/services/chat_relay.py`:1
- c0107: `CleanupCompleted` — `src/forgetful_factory/factory/services/cleanup_completed.py`:39
- c0108: `CompletedWork` — `src/forgetful_factory/factory/services/cleanup_completed.py`:24
- c0109: `src/forgetful_factory/factory/services/cleanup_completed.py` —
  `src/forgetful_factory/factory/services/cleanup_completed.py`:1
- c0110: `CleanupMarkerError` — `src/forgetful_factory/factory/services/cleanup_marker.py`:11
- c0111: `src/forgetful_factory/factory/services/cleanup_marker.py` —
  `src/forgetful_factory/factory/services/cleanup_marker.py`:1
- c0112: `src/forgetful_factory/factory/services/definition_of_done.py` —
  `src/forgetful_factory/factory/services/definition_of_done.py`:1
- c0113: `FactoryRecords` — `src/forgetful_factory/factory/services/factory_records.py`:17
- c0114: `InitialiseFactory` — `src/forgetful_factory/factory/services/initialise_factory.py`:37
- c0115: `src/forgetful_factory/factory/services/initialise_factory.py` —
  `src/forgetful_factory/factory/services/initialise_factory.py`:1
- c0116: `ScaffoldIssue` — `src/forgetful_factory/factory/services/scaffold_issue.py`:38
- c0117: `src/forgetful_factory/factory/services/scaffold_issue.py` —
  `src/forgetful_factory/factory/services/scaffold_issue.py`:1
- c0118: `StartForeman` — `src/forgetful_factory/factory/services/start_foreman.py`:14
- c0119: `BlockedWork` — `src/forgetful_factory/factory/services/watch_factory.py`:29
- c0120: `WatchFactory` — `src/forgetful_factory/factory/services/watch_factory.py`:63
- c0121: `_WatchState` — `src/forgetful_factory/factory/services/watch_factory.py`:40
- c0122: `_WorkAction` — `src/forgetful_factory/factory/services/watch_factory.py`:56
- c0123: `WatchStatus` — `src/forgetful_factory/factory/services/watch_status.py`:10
- c0124: `GitHubForge` — `src/forgetful_factory/forge/adapters/github.py`:8
- c0125: `RepositoryRef` — `src/forgetful_factory/forge/model.py`:6
- c0126: `Forge` — `src/forgetful_factory/forge/ports.py`:6
- c0127: `src/forgetful_factory/planning/adapters/forgetful/authentication.py` —
  `src/forgetful_factory/planning/adapters/forgetful/authentication.py`:1
- c0128: `AgentForgetfulConnection` —
  `src/forgetful_factory/planning/adapters/forgetful/connection.py`:59
- c0129: `src/forgetful_factory/planning/adapters/forgetful/connection.py` —
  `src/forgetful_factory/planning/adapters/forgetful/connection.py`:1
- c0130: `ForgetfulInstall` — `src/forgetful_factory/planning/adapters/forgetful/install.py`:26
- c0131: `ForgetfulPlanStore` — `src/forgetful_factory/planning/adapters/forgetful/plan_store.py`:13
- c0132: `src/forgetful_factory/planning/adapters/forgetful/plan_store.py` —
  `src/forgetful_factory/planning/adapters/forgetful/plan_store.py`:1
- c0133: `ForgetfulSetup` — `src/forgetful_factory/planning/adapters/forgetful/setup.py`:9
- c0134: `ForgetfulConnection` — `src/forgetful_factory/planning/model.py`:13
- c0135: `src/forgetful_factory/planning/model.py` — `src/forgetful_factory/planning/model.py`:1
- c0136: `PlanStore` — `src/forgetful_factory/planning/ports.py`:11
- c0137: `PlanningReadError` — `src/forgetful_factory/planning/ports.py`:7
- c0138: `PlanningSetup` — `src/forgetful_factory/planning/ports.py`:38
- c0139: `ForgetfulFactoryMod` —
  `src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js`:1352
- c0140: `src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js` —
  `src/forgetful_factory/resources/herdr/mod/forgetful-factory/main.js`:1
- c0141: `HerdrHost` — `src/forgetful_factory/runtime/adapters/herdr.py`:22
- c0142: `HerdrInstall` — `src/forgetful_factory/runtime/adapters/herdr.py`:69
- c0143: `src/forgetful_factory/runtime/adapters/herdr.py` —
  `src/forgetful_factory/runtime/adapters/herdr.py`:1
- c0144: `TmuxHost` — `src/forgetful_factory/runtime/adapters/tmux.py`:28
- c0145: `TmuxInstall` — `src/forgetful_factory/runtime/adapters/tmux.py`:54
- c0146: `src/forgetful_factory/runtime/adapters/tmux.py` —
  `src/forgetful_factory/runtime/adapters/tmux.py`:1
- c0147: `RuntimeSettings` — `src/forgetful_factory/runtime/model.py`:11
- c0148: `src/forgetful_factory/runtime/model.py` — `src/forgetful_factory/runtime/model.py`:1
- c0149: `SessionHost` — `src/forgetful_factory/runtime/ports.py`:4
- c0150: `CommandFailed` — `src/forgetful_factory/shared/command.py`:7
- c0151: `src/forgetful_factory/shared/command.py` — `src/forgetful_factory/shared/command.py`:1
- c0152: `src/forgetful_factory/shared/env_file.py` — `src/forgetful_factory/shared/env_file.py`:1
- c0153: `FactoryError` — `src/forgetful_factory/shared/errors.py`:1
- c0154: `src/forgetful_factory/shared/executables.py` —
  `src/forgetful_factory/shared/executables.py`:1
- c0155: `src/forgetful_factory/shared/installation.py` —
  `src/forgetful_factory/shared/installation.py`:1
- c0156: `src/forgetful_factory/shared/printable.py` — `src/forgetful_factory/shared/printable.py`:1
- c0157: `src/forgetful_factory/shared/resource_files.py` —
  `src/forgetful_factory/shared/resource_files.py`:1
- c0158: `src/forgetful_factory/shared/resources.py` — `src/forgetful_factory/shared/resources.py`:1
- c0159: `src/forgetful_factory/shared/sensitive_command.py` —
  `src/forgetful_factory/shared/sensitive_command.py`:1
- c0160: `src/forgetful_factory/shared/validation.py` —
  `src/forgetful_factory/shared/validation.py`:1
- c0161: `WatchStop` — `src/forgetful_factory/shared/watch_stop.py`:8
- c0162: `src/forgetful_factory/shared/watch_stop.py` —
  `src/forgetful_factory/shared/watch_stop.py`:1
- c0163: `GitHubTicketing` — `src/forgetful_factory/ticketing/adapters/github.py`:49
- c0164: `src/forgetful_factory/ticketing/adapters/github.py` —
  `src/forgetful_factory/ticketing/adapters/github.py`:1
- c0165: `Label` — `src/forgetful_factory/ticketing/model.py`:33
- c0166: `SourceReadError` — `src/forgetful_factory/ticketing/model.py`:11
- c0167: `Ticket` — `src/forgetful_factory/ticketing/model.py`:38
- c0168: `TicketSource` — `src/forgetful_factory/ticketing/model.py`:22
- c0169: `Ticketing` — `src/forgetful_factory/ticketing/ports.py`:6
- c0170: `GitRepositories` — `src/forgetful_factory/workspace/adapters/git/repositories.py`:15
- c0171: `src/forgetful_factory/workspace/adapters/git/repositories.py` —
  `src/forgetful_factory/workspace/adapters/git/repositories.py`:1
- c0172: `GitWorktrees` — `src/forgetful_factory/workspace/adapters/git/worktrees.py`:33
- c0173: `src/forgetful_factory/workspace/adapters/git/worktrees.py` —
  `src/forgetful_factory/workspace/adapters/git/worktrees.py`:1
- c0174: `LocalRepositories` — `src/forgetful_factory/workspace/ports.py`:8
- c0175: `WorktreeProblem` — `src/forgetful_factory/workspace/ports.py`:18
- c0176: `WorktreeReadError` — `src/forgetful_factory/workspace/ports.py`:14
- c0177: `Worktrees` — `src/forgetful_factory/workspace/ports.py`:27

## Relationships

- c0000 ..> c0000: `fetchPlanTasksHttp() calls fetchHttpJson()`
- c0000 ..> c0000: `fetchPlansHttp() calls fetchHttpJson()`
- c0000 ..> c0000: `fetchViaCli() calls resolveClaimSessions()`
- c0000 ..> c0000: `fetchViaCli() calls resolveExecutable()`
- c0000 ..> c0000: `fetchViaCli() calls runForgetfulCli()`
- c0000 ..> c0000: `fetchViaCli() calls saveCachedBoard()`
- c0000 ..> c0000: `fetchViaHttp() calls fetchPlanTasksHttp()`
- c0000 ..> c0000: `fetchViaHttp() calls fetchPlansHttp()`
- c0000 ..> c0000: `fetchViaHttp() calls resolveClaimSessions()`
- c0000 ..> c0000: `fetchViaHttp() calls saveCachedBoard()`
- c0000 ..> c0000: `init() calls onTick()`
- c0000 ..> c0000: `init() calls refresh()`
- c0000 ..> c0000: `loadSinglePlanTasks() calls fetchPlanTasksHttp()`
- c0000 ..> c0000: `loadSinglePlanTasks() calls resolveClaimSessions()`
- c0000 ..> c0000: `loadSinglePlanTasks() calls resolveExecutable()`
- c0000 ..> c0000: `loadSinglePlanTasks() calls runForgetfulCli()`
- c0000 ..> c0000: `loadSinglePlanTasks() calls saveCachedBoard()`
- c0000 ..> c0000: `loadWorkspaceState() calls fetchViaCli()`
- c0000 ..> c0000: `loadWorkspaceState() calls fetchViaHttp()`
- c0000 ..> c0000: `onTick() calls refresh()`
- c0000 ..> c0000: `refresh() calls activeWorkspace()`
- c0000 ..> c0000: `refresh() calls loadCachedBoard()`
- c0000 ..> c0000: `refresh() calls loadWorkspaceState()`
- c0000 ..> c0000: `render() calls activeWorkspace()`
- c0000 ..> c0000: `render() calls isWide()`
- c0000 ..> c0000: `render() calls refresh()`
- c0000 ..> c0000: `render() calls renderErrorStrip()`
- c0000 ..> c0000: `render() calls renderHeader()`
- c0000 ..> c0000: `render() calls renderWorkspaceBody()`
- c0000 ..> c0000: `render() calls renderWorkspaceTabs()`
- c0000 ..> c0000: `render() calls sessionsForWorkspace()`
- c0000 ..> c0000: `renderAgentRow() calls renderAgentStatus()`
- c0000 ..> c0000: `renderAgentStatus() calls renderSpinner()`
- c0000 ..> c0000: `renderClosedPlanRow() calls selectPlan()`
- c0000 ..> c0000: `renderErrorStrip() calls refresh()`
- c0000 ..> c0000: `renderHeader() calls refresh()`
- c0000 ..> c0000: `renderHeader() calls renderHeaderIconButton()`
- c0000 ..> c0000: `renderHeader() calls renderSpinner()`
- c0000 ..> c0000: `renderLoadedBoard() calls logicalWidth()`
- c0000 ..> c0000: `renderLoadedBoard() calls renderPlanDetail()`
- c0000 ..> c0000: `renderLoadedBoard() calls renderPlanListItems()`
- c0000 ..> c0000: `renderLoadedBoard() calls renderSectionHeading()`
- c0000 ..> c0000: `renderLoadedBoard() calls renderWorkspaceStrip()`
- c0000 ..> c0000: `renderLoadingSkeleton() calls renderSpinner()`
- c0000 ..> c0000: `renderOpenPlanRow() calls renderBadge()`
- c0000 ..> c0000: `renderOpenPlanRow() calls renderPlanListGlyphs()`
- c0000 ..> c0000: `renderOpenPlanRow() calls renderSegmentBar()`
- c0000 ..> c0000: `renderOpenPlanRow() calls selectPlan()`
- c0000 ..> c0000: `renderPlanDetail() calls renderAgentRow()`
- c0000 ..> c0000: `renderPlanDetail() calls renderBadge()`
- c0000 ..> c0000: `renderPlanDetail() calls renderSectionHeading()`
- c0000 ..> c0000: `renderPlanDetail() calls renderSegmentBar()`
- c0000 ..> c0000: `renderPlanDetail() calls renderSpinner()`
- c0000 ..> c0000: `renderPlanDetail() calls renderTaskRow()`
- c0000 ..> c0000: `renderPlanDetail() calls toggleExpanded()`
- c0000 ..> c0000: `renderPlanListGlyphs() calls renderAgentStatus()`
- c0000 ..> c0000: `renderPlanListItems() calls renderClosedPlanRow()`
- c0000 ..> c0000: `renderPlanListItems() calls renderOpenPlanRow()`
- c0000 ..> c0000: `renderPlanListItems() calls renderPlanDetail()`
- c0000 ..> c0000: `renderTaskGlyph() calls renderSpinner()`
- c0000 ..> c0000: `renderTaskRow() calls renderTaskGlyph()`
- c0000 ..> c0000: `renderWorkspaceBody() calls renderEmptyWorkspace()`
- c0000 ..> c0000: `renderWorkspaceBody() calls renderLoadedBoard()`
- c0000 ..> c0000: `renderWorkspaceBody() calls renderLoadingSkeleton()`
- c0000 ..> c0000: `renderWorkspaceBody() calls renderWorkspaceStrip()`
- c0000 ..> c0000: `renderWorkspaceStrip() calls renderAgentRow()`
- c0000 ..> c0000: `renderWorkspaceStrip() calls renderSectionHeading()`
- c0000 ..> c0000: `renderWorkspaceTabs() calls refresh()`
- c0000 ..> c0000: `resolveClaimSessions() calls sessionsForWorkspace()`
- c0000 ..> c0000: `selectPlan() calls loadSinglePlanTasks()`
- c0000 ..> c0001: `fetchHttpJson() calls isLoopbackHost()`
- c0000 ..> c0001: `fetchPlanTasksHttp() calls restBase()`
- c0000 ..> c0001: `fetchPlansHttp() calls restBase()`
- c0000 ..> c0001: `fetchViaCli() calls runPool()`
- c0000 ..> c0001: `init() calls readStorageJson()`
- c0000 ..> c0001: `loadCachedBoard() calls readStorageJson()`
- c0000 ..> c0001: `loadSinglePlanTasks() calls pickTransport()`
- c0000 ..> c0001: `loadSinglePlanTasks() calls workspaceKey()`
- c0000 ..> c0001: `loadWorkspaceState() calls parseForgetfulToml()`
- c0000 ..> c0001: `loadWorkspaceState() calls pickTransport()`
- c0000 ..> c0001: `loadWorkspaceState() calls targetSignature()`
- c0000 ..> c0001: `loadWorkspaceState() calls trimTrailingSlashes()`
- c0000 ..> c0001: `onTick() calls tickAction()`
- c0000 ..> c0001: `refresh() calls discoverWorkspaces()`
- c0000 ..> c0001: `refresh() calls workspaceKey()`
- c0000 ..> c0001: `render() calls buildBoard()`
- c0000 ..> c0001: `render() calls discoverWorkspaces()`
- c0000 ..> c0001: `render() calls workspaceKey()`
- c0000 ..> c0001: `renderAgentRow() calls agentNameColor()`
- c0000 ..> c0001: `renderAgentRow() calls openTerminal()`
- c0000 ..> c0001: `renderAgentRow() calls programIcon()`
- c0000 ..> c0001: `renderAgentRow() calls stopMouseDown()`
- c0000 ..> c0001: `renderAgentStatus() calls alertStatusColor()`
- c0000 ..> c0001: `renderClosedPlanRow() calls stopMouseDown()`
- c0000 ..> c0001: `renderErrorStrip() calls stopMouseDown()`
- c0000 ..> c0001: `renderHeader() calls dockModRight()`
- c0000 ..> c0001: `renderHeader() calls floatModWindow()`
- c0000 ..> c0001: `renderHeader() calls formatFilterLabel()`
- c0000 ..> c0001: `renderHeader() calls formatFreshness()`
- c0000 ..> c0001: `renderHeader() calls openModInTab()`
- c0000 ..> c0001: `renderHeader() calls stopMouseDown()`
- c0000 ..> c0001: `renderHeader() calls writeStorageJson()`
- c0000 ..> c0001: `renderHeaderIconButton() calls stopMouseDown()`
- c0000 ..> c0001: `renderLoadedBoard() calls clamp()`
- c0000 ..> c0001: `renderLoadedBoard() calls stopMouseDown()`
- c0000 ..> c0001: `renderOpenPlanRow() calls planRowBorderColor()`
- c0000 ..> c0001: `renderOpenPlanRow() calls planStatusColor()`
- c0000 ..> c0001: `renderOpenPlanRow() calls stopMouseDown()`
- c0000 ..> c0001: `renderPlanDetail() calls planStatusColor()`
- c0000 ..> c0001: `renderPlanDetail() calls stopMouseDown()`
- c0000 ..> c0001: `renderSegmentBar() calls segmentColor()`
- c0000 ..> c0001: `renderTaskRow() calls openTerminal()`
- c0000 ..> c0001: `renderTaskRow() calls programIcon()`
- c0000 ..> c0001: `renderTaskRow() calls stopMouseDown()`
- c0000 ..> c0001: `renderTaskRow() calls taskTitleColor()`
- c0000 ..> c0001: `renderWorkspaceBody() calls buildBoard()`
- c0000 ..> c0001: `renderWorkspaceBody() calls stopMouseDown()`
- c0000 ..> c0001: `renderWorkspaceStrip() calls stopMouseDown()`
- c0000 ..> c0001: `renderWorkspaceTabs() calls stopMouseDown()`
- c0000 ..> c0001: `resolveClaimSessions() calls isUuid()`
- c0000 ..> c0001: `resolveClaimSessions() calls parseSession()`
- c0000 ..> c0001: `resolveClaimSessions() calls runPool()`
- c0000 ..> c0001: `resolveClaimSessions() calls sessionPath()`
- c0000 ..> c0001: `resolveExecutable() calls resolveExecutablePath()`
- c0000 ..> c0001: `resolveExecutable() calls trimTrailingSlashes()`
- c0000 ..> c0001: `runForgetfulCli() calls buildForgetfulCommand()`
- c0000 ..> c0001: `runForgetfulCli() calls parseForgetfulJson()`
- c0000 ..> c0001: `saveCachedBoard() calls writeStorageJson()`
- c0000 ..> c0001: `selectPlan() calls writeStorageJson()`
- c0001 ..> c0001: `accumulateTask() calls isUuid()`
- c0001 ..> c0001: `appendFleetNode() calls inferRole()`
- c0001 ..> c0001: `appendFleetNode() calls nextTreeLead()`
- c0001 ..> c0001: `appendFleetNode() calls readTermReport()`
- c0001 ..> c0001: `appendFleetNode() calls readTermStatus()`
- c0001 ..> c0001: `applyClaimLinks() calls collectPlanTaskClaims()`
- c0001 ..> c0001: `applyClaimLinks() calls selectSinglePlanClaim()`
- c0001 ..> c0001: `applyTaskHints() calls isNotDoneTaskState()`
- c0001 ..> c0001: `buildBoard() calls buildPlanAgentTree()`
- c0001 ..> c0001: `buildBoard() calls buildSegments()`
- c0001 ..> c0001: `buildBoard() calls correlate()`
- c0001 ..> c0001: `buildBoard() calls isOpenPlan()`
- c0001 ..> c0001: `buildBoard() calls isUuid()`
- c0001 ..> c0001: `buildBoard() calls pickDefaultOpenPlanId()`
- c0001 ..> c0001: `buildBoard() calls shortExternalRef()`
- c0001 ..> c0001: `buildBoard() calls sortPlans()`
- c0001 ..> c0001: `buildBoard() calls summarizeTasks()`
- c0001 ..> c0001: `buildForgetfulCommand() calls trimTrailingSlashes()`
- c0001 ..> c0001: `buildForgetfulCommand() calls validateForgetfulExecutable()`
- c0001 ..> c0001: `buildForgetfulCommand() calls validateSafeString()`
- c0001 ..> c0001: `buildForgetfulCommand() calls validateServerUrl()`
- c0001 ..> c0001: `buildForgetfulConfig() calls validateForgetfulExecutable()`
- c0001 ..> c0001: `buildForgetfulConfig() calls validateSafeString()`
- c0001 ..> c0001: `buildForgetfulConfig() calls validateServerUrl()`
- c0001 ..> c0001: `buildSortedFleet() calls appendFleetNode()`
- c0001 ..> c0001: `buildSortedFleet() calls resolveLiveParentAddress()`
- c0001 ..> c0001: `collectPlanTaskClaims() calls readAssignedAgent()`
- c0001 ..> c0001: `collectPlanTaskClaims() calls recordTaskClaim()`
- c0001 ..> c0001: `collectPlanTaskClaims() calls resolveSessionMember()`
- c0001 ..> c0001: `correlate() calls applyClaimLinks()`
- c0001 ..> c0001: `correlate() calls applyNameGuesses()`
- c0001 ..> c0001: `correlate() calls applyTaskHints()`
- c0001 ..> c0001: `correlate() calls applyWorktreeLinks()`
- c0001 ..> c0001: `correlate() calls indexOpenPlans()`
- c0001 ..> c0001: `correlate() calls propagateDownward()`
- c0001 ..> c0001: `correlate() calls propagateUpward()`
- c0001 ..> c0001: `discoverWorkspaces() calls buildSortedFleet()`
- c0001 ..> c0001: `discoverWorkspaces() calls groupTerminalsByWorkspace()`
- c0001 ..> c0001: `discoverWorkspaces() calls normalizeTrustedWorkspaces()`
- c0001 ..> c0001: `dockModRight() calls findSplitTargetPane()`
- c0001 ..> c0001: `dockModRight() calls resolveActiveTabId()`
- c0001 ..> c0001: `extractForgetfulSection() calls parseTomlHeader()`
- c0001 ..> c0001: `extractForgetfulSection() calls parseTomlValue()`
- c0001 ..> c0001: `extractForgetfulSection() calls stripTomlComment()`
- c0001 ..> c0001: `floatModWindow() calls resolveActiveTabId()`
- c0001 ..> c0001: `groupTerminalsByWorkspace() calls inferMachine()`
- c0001 ..> c0001: `groupTerminalsByWorkspace() calls resolveWorkspaceForTerm()`
- c0001 ..> c0001: `groupTerminalsByWorkspace() calls trimTrailingSlashes()`
- c0001 ..> c0001: `indexOpenPlans() calls recordPlanIndexEntry()`
- c0001 ..> c0001: `inferRole() calls inferRoleFromArgv()`
- c0001 ..> c0001: `normalizeTrustedWorkspaces() calls trimTrailingSlashes()`
- c0001 ..> c0001: `parseForgetfulJson() calls tryParseForgetfulObject()`
- c0001 ..> c0001: `parseForgetfulToml() calls buildForgetfulConfig()`
- c0001 ..> c0001: `parseForgetfulToml() calls extractForgetfulSection()`
- c0001 ..> c0001: `pickTransport() calls isLoopbackHost()`
- c0001 ..> c0001: `pickTransport() calls validateServerUrl()`
- c0001 ..> c0001: `recordPlanIndexEntry() calls extractIssueKey()`
- c0001 ..> c0001: `recordPlanIndexEntry() calls isNotDoneTaskState()`
- c0001 ..> c0001: `recordPlanIndexEntry() calls worktreeSlug()`
- c0001 ..> c0001: `recordTaskClaim() calls isLiveTaskState()`
- c0001 ..> c0001: `resolveExecutablePath() calls trimTrailingSlashes()`
- c0001 ..> c0001: `resolveExecutablePath() calls validateForgetfulExecutable()`
- c0001 ..> c0001: `resolveExecutablePath() calls validateSafeString()`
- c0001 ..> c0001: `resolveLiveParentAddress() calls findNearestLiveAncestor()`
- c0001 ..> c0001: `resolveSessionMember() calls isUuid()`
- c0001 ..> c0001: `restBase() calls trimTrailingSlashes()`
- c0001 ..> c0001: `restBase() calls validateServerUrl()`
- c0001 ..> c0001: `sessionPath() calls isUuid()`
- c0001 ..> c0001: `sessionPath() calls trimTrailingSlashes()`
- c0001 ..> c0001: `sortWorkspaceTerms() calls inferRole()`
- c0001 ..> c0001: `stripTomlComment() calls stepTomlQuote()`
- c0001 ..> c0001: `summarizeTasks() calls accumulateTask()`
- c0001 ..> c0001: `targetSignature() calls restBase()`
- c0001 ..> c0001: `validateForgetfulExecutable() calls validateSafeString()`
- c0001 ..> c0001: `validateServerUrl() calls isLoopbackHost()`
- c0001 ..> c0001: `validateServerUrl() calls validateSafeString()`
- c0001 ..> c0001: `workspaceKey() calls trimTrailingSlashes()`
- c0001 ..> c0140: `appendFleetNode() calls appendFleetNode()`
- c0002 ..> c0002: `send() calls _request()`
- c0002 ..> c0002: `start() calls _request()`
- c0002 ..> c0014: `close() calls close()`
- c0002 ..> c0048: `type in wait`
- c0002 ..> c0153: `_request() constructs FactoryError`
- c0002 ..> c0153: `wait() constructs FactoryError`
- c0002 ..> c0162: `_request() calls check_watch_stop()`
- c0002 ..> c0162: `wait() calls check_watch_stop()`
- c0003 ..> c0002: `write() calls close()`
- c0003 ..> c0076: `write() calls write()`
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
- c0006 ..> c0020: `send_line() calls send_text()`
- c0006 ..> c0131: `control() calls create_task()`
- c0006 ..> c0131: `interact() calls create_task()`
- c0006 ..> c0131: `main() calls create_task()`
- c0006 ..> c0131: `replace_failed_exit_task() calls create_task()`
- c0006 ..> c0131: `supervise_session() calls create_task()`
- c0007 ..> c0003: `factory_launcher() calls write()`
- c0007 ..> c0007: `factory_launcher() calls runtime_directory()`
- c0007 ..> c0078: `factory_launcher() calls quote()`
- c0007 ..> c0153: `factory_launcher() constructs FactoryError`
- c0007 ..> c0153: `runtime_directory() constructs FactoryError`
- c0007 ..> c0157: `runtime_directory() calls check_real_path()`
- c0008 ..> c0037: `main() calls list_models()`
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
- c0009 ..> c0046: `__init__() constructs AgentShellLifecycleDeadlines`
- c0009 ..> c0046: `_start_controller() constructs AgentShellLifecycleDeadlines`
- c0009 ..> c0078: `_apply_controller_problem() calls quote()`
- c0009 ..> c0131: `_start_controller() calls create_task()`
- c0009 ..> c0131: `start_watcher() calls create_task()`
- c0009 ..> c0153: `_apply_controller_problem() constructs FactoryError`
- c0009 ..> c0153: `_await_readiness() constructs FactoryError`
- c0009 ..> c0153: `_complete_handover() constructs FactoryError`
- c0009 ..> c0153: `_finish_observation() constructs FactoryError`
- c0009 ..> c0153: `_reject_controller_event() constructs FactoryError`
- c0009 ..> c0153: `_relay_request() constructs FactoryError`
- c0009 ..> c0153: `control() constructs FactoryError`
- c0009 ..> c0153: `observe() constructs FactoryError`
- c0009 ..> c0153: `reap_watcher() constructs FactoryError`
- c0009 ..> c0153: `start_watcher() constructs FactoryError`
- c0009 ..> c0157: `save() calls replace_generated_json()`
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
- c0010 ..> c0078: `_acquire_owner_lock() calls quote()`
- c0010 ..> c0131: `main() calls create_task()`
- c0010 ..> c0153: `_acquire_owner_lock() constructs FactoryError`
- c0010 ..> c0153: `_prepare_owner_startup() constructs FactoryError`
- c0010 ..> c0153: `_watcher_request() constructs FactoryError`
- c0011 ..> c0012: `report() calls report_owner_status()`
- c0011 ..> c0012: `saved() calls read_state()`
- c0011 ..> c0012: `start() calls start_owner()`
- c0011 ..> c0012: `status() calls request()`
- c0011 ..> c0046: `__init__() constructs AgentShellLifecycleDeadlines`
- c0011 ..> c0046: `type in __init__`
- c0011 ..> c0149: `type in __init__`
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
- c0012 ..> c0046: `start_owner() constructs AgentShellLifecycleDeadlines`
- c0012 ..> c0046: `type in start_owner`
- c0012 ..> c0050: `report_owner_status() calls unknown_status()`
- c0012 ..> c0055: `request() calls connect()`
- c0012 ..> c0078: `report_owner_status() calls quote()`
- c0012 ..> c0078: `request() calls quote()`
- c0012 ..> c0141: `start_owner() calls spec()`
- c0012 ..> c0149: `type in start_owner`
- c0012 ..> c0153: `_reply() constructs FactoryError`
- c0012 ..> c0153: `read_state() constructs FactoryError`
- c0012 ..> c0153: `request() constructs FactoryError`
- c0012 ..> c0153: `start_owner() constructs FactoryError`
- c0012 ..> c0157: `read_state() calls read_generated_json()`
- c0013 ..> c0013: `install() calls _inputs()`
- c0013 ..> c0013: `ready() calls _inputs()`
- c0013 ..> c0013: `unready() calls ready()`
- c0013 ..> c0153: `install() constructs FactoryError`
- c0013 ..> c0155: `install() calls check_uv()`
- c0013 ..> c0155: `install() calls no_installer()`
- c0013 ..> c0155: `install() calls run_install()`
- c0013 ..> c0155: `install() calls sync_fingerprint()`
- c0013 ..> c0155: `ready() calls runtime_ready()`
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
- c0014 ..> c0046: `__init__() constructs AgentShellLifecycleDeadlines`
- c0014 ..> c0046: `type in __init__`
- c0014 --> c0048: `field received`
- c0014 ..> c0048: `_take() constructs ForemanReply`
- c0014 ..> c0048: `type in wait`
- c0014 ..> c0057: `startup_hint() calls how_to_reach()`
- c0014 ..> c0062: `type in __init__`
- c0014 ..> c0076: `_receive() calls read()`
- c0014 ..> c0141: `start() calls spec()`
- c0014 ..> c0149: `type in __init__`
- c0014 ..> c0153: `_expect() constructs FactoryError`
- c0014 ..> c0153: `_read() constructs FactoryError`
- c0014 ..> c0153: `_receive() constructs FactoryError`
- c0014 ..> c0153: `_take() constructs FactoryError`
- c0014 ..> c0153: `_write() constructs FactoryError`
- c0014 ..> c0153: `close() constructs FactoryError`
- c0014 ..> c0153: `start() constructs FactoryError`
- c0014 ..> c0162: `_read() calls check_watch_stop()`
- c0014 ..> c0162: `_write() calls check_watch_stop()`
- c0014 ..> c0162: `wait() calls check_watch_stop()`
- c0015 ..> c0002: `pin_worker() calls close()`
- c0017 ..> c0002: `_iter_lines_reversed_bounded() calls close()`
- c0017 ..> c0002: `_read_appended_bytes() calls close()`
- c0017 ..> c0002: `_read_private_json_nofollow() calls close()`
- c0017 ..> c0002: `write_private_json_atomic() calls close()`
- c0017 ..> c0003: `write_private_json_atomic() calls write()`
- c0017 ..> c0016: `type in _advance_escape_state`
- c0017 ..> c0016: `type in _apply_plain_char`
- c0017 ..> c0016: `type in _validate_child_signal`
- c0017 ..> c0016: `type in check_compact_output`
- c0017 ..> c0016: `type in consume_stdin_for_compact`
- c0017 ..> c0016: `type in finish_compacting`
- c0017 ..> c0016: `type in maybe_trigger_child_compact`
- c0017 ..> c0016: `type in poll_compact_completion`
- c0017 ..> c0016: `type in start_compacting`
- c0017 ..> c0017: `_advance_escape_state() calls _is_escape_complete()`
- c0017 ..> c0017: `_already_requested() calls _read_private_json_nofollow()`
- c0017 ..> c0017: `_publish_compaction_signal() calls write_private_json_atomic()`
- c0017 ..> c0017: `_transcript_from_meta() calls _read_private_json_nofollow()`
- c0017 ..> c0017: `check_compact_output() calls finish_compacting()`
- c0017 ..> c0017: `consume_stdin_for_compact() calls _advance_escape_state()`
- c0017 ..> c0017: `consume_stdin_for_compact() calls _apply_plain_char()`
- c0017 ..> c0017: `maybe_signal_compaction() calls _already_requested()`
- c0017 ..> c0017: `maybe_signal_compaction() calls _parse_positive_int_env()`
- c0017 ..> c0017: `maybe_signal_compaction() calls _publish_compaction_signal()`
- c0017 ..> c0017: `maybe_signal_compaction() calls read_active_context_tokens()`
- c0017 ..> c0017: `maybe_signal_compaction() calls record_stop_transcript()`
- c0017 ..> c0017: `maybe_signal_compaction() calls write_private_json_atomic()`
- c0017 ..> c0017: `maybe_trigger_child_compact() calls _read_private_json_nofollow()`
- c0017 ..> c0017: `maybe_trigger_child_compact() calls _validate_child_signal()`
- c0017 ..> c0017: `maybe_trigger_child_compact() calls start_compacting()`
- c0017 ..> c0017: `poll_compact_completion() calls _bytes_have_checkpoint()`
- c0017 ..> c0017: `poll_compact_completion() calls _read_appended_bytes()`
- c0017 ..> c0017: `poll_compact_completion() calls finish_compacting()`
- c0017 ..> c0017: `read_active_context_tokens() calls _iter_lines_reversed_bounded()`
- c0017 ..> c0017: `read_active_context_tokens() calls _parse_transcript_usage()`
- c0017 ..> c0017: `record_stop_transcript() calls write_private_json_atomic()`
- c0017 ..> c0017: `start_compacting() calls _stat_file_size_nofollow()`
- c0017 ..> c0017: `start_compacting() calls _transcript_from_meta()`
- c0017 ..> c0074: `_read_private_json_nofollow() calls load()`
- c0017 ..> c0076: `_iter_lines_reversed_bounded() calls read()`
- c0017 ..> c0076: `_read_appended_bytes() calls read()`
- c0018 ..> c0019: `__init__() calls required_harness_executables()`
- c0018 ..> c0154: `absent() calls executable_path()`
- c0018 ..> c0155: `install() calls no_installer()`
- c0020 ..> c0002: `_close_connection() calls wait()`
- c0020 ..> c0003: `_send_and_await() calls write()`
- c0020 ..> c0009: `_run_sync() calls run()`
- c0020 ..> c0020: `__aexit__() calls close()`
- c0020 ..> c0020: `_cleanup_failed_run() calls kill_terminal()`
- c0020 ..> c0020: `_cleanup_failed_run() calls remove_terminal()`
- c0020 ..> c0020: `_close_connection() calls close()`
- c0020 ..> c0020: `_connect_command() calls _resolve_executable()`
- c0020 ..> c0020: `_drop_connection() calls _close_connection()`
- c0020 ..> c0020: `_ensure_connection() calls _drop_connection()`
- c0020 ..> c0020: `_ensure_connection() calls _open_connection()`
- c0020 ..> c0020: `_open_connection() calls _connect_command()`
- c0020 ..> c0020: `_open_connection() calls _drain_stderr()`
- c0020 ..> c0020: `_open_subscription() calls _send_and_await()`
- c0020 ..> c0020: `_rpc() calls _drop_connection()`
- c0020 ..> c0020: `_rpc() calls _lock()`
- c0020 ..> c0020: `_rpc() calls _rpc_once()`
- c0020 ..> c0020: `_rpc_once() calls _drop_connection()`
- c0020 ..> c0020: `_rpc_once() calls _ensure_connection()`
- c0020 ..> c0020: `_rpc_once() calls _send_and_await()`
- c0020 ..> c0020: `_send_and_await() calls _decode_json_line()`
- c0020 ..> c0020: `_send_and_await() calls _eof_error()`
- c0020 ..> c0020: `_send_and_await() calls _match_rpc_reply()`
- c0020 ..> c0020: `_validate_captured_target() calls _extract_core_id()`
- c0020 ..> c0020: `_validate_captured_target() calls _resolved_session()`
- c0020 ..> c0020: `capture_target() calls _validate_captured_target()`
- c0020 ..> c0020: `capture_target() calls get_terminal()`
- c0020 ..> c0020: `capture_target() calls server_status()`
- c0020 ..> c0020: `capture_target_sync() calls _run_sync()`
- c0020 ..> c0020: `capture_target_sync() calls capture_target()`
- c0020 ..> c0020: `close() calls _close_connection()`
- c0020 ..> c0020: `get_terminal() calls _rpc()`
- c0020 ..> c0020: `get_terminal_sync() calls _run_sync()`
- c0020 ..> c0020: `get_terminal_sync() calls get_terminal()`
- c0020 ..> c0020: `inspect_terminal() calls _extract_core_id()`
- c0020 ..> c0020: `inspect_terminal() calls _resolved_session()`
- c0020 ..> c0020: `inspect_terminal() calls get_terminal()`
- c0020 ..> c0020: `inspect_terminal() calls server_status()`
- c0020 ..> c0020: `inspect_terminal_sync() calls _run_sync()`
- c0020 ..> c0020: `inspect_terminal_sync() calls inspect_terminal()`
- c0020 ..> c0020: `kill_terminal() calls _rpc()`
- c0020 ..> c0020: `kill_terminal_sync() calls _run_sync()`
- c0020 ..> c0020: `kill_terminal_sync() calls kill_terminal()`
- c0020 ..> c0020: `read_terminal() calls _rpc()`
- c0020 ..> c0020: `read_terminal() calls verify_target()`
- c0020 ..> c0020: `read_terminal_sync() calls _run_sync()`
- c0020 ..> c0020: `read_terminal_sync() calls read_terminal()`
- c0020 ..> c0020: `remove_terminal() calls _rpc()`
- c0020 ..> c0020: `remove_terminal_sync() calls _run_sync()`
- c0020 ..> c0020: `remove_terminal_sync() calls remove_terminal()`
- c0020 ..> c0020: `run_terminal() calls _build_run_params()`
- c0020 ..> c0020: `run_terminal() calls _cleanup_failed_run()`
- c0020 ..> c0020: `run_terminal() calls _extract_core_id()`
- c0020 ..> c0020: `run_terminal() calls _rpc()`
- c0020 ..> c0020: `run_terminal() calls _validate_captured_target()`
- c0020 ..> c0020: `run_terminal() calls get_terminal()`
- c0020 ..> c0020: `run_terminal() calls server_status()`
- c0020 ..> c0020: `run_terminal_sync() calls _run_sync()`
- c0020 ..> c0020: `run_terminal_sync() calls run_terminal()`
- c0020 ..> c0020: `send_keys() calls _rpc()`
- c0020 ..> c0020: `send_keys() calls verify_target()`
- c0020 ..> c0020: `send_keys_sync() calls _run_sync()`
- c0020 ..> c0020: `send_keys_sync() calls send_keys()`
- c0020 ..> c0020: `send_text() calls _rpc()`
- c0020 ..> c0020: `send_text() calls verify_target()`
- c0020 ..> c0020: `send_text_sync() calls _run_sync()`
- c0020 ..> c0020: `send_text_sync() calls send_text()`
- c0020 ..> c0020: `server_status() calls _rpc()`
- c0020 ..> c0020: `server_status_sync() calls _run_sync()`
- c0020 ..> c0020: `subscribe_events() calls _close_connection()`
- c0020 ..> c0020: `subscribe_events() calls _decode_json_line()`
- c0020 ..> c0020: `subscribe_events() calls _eof_error()`
- c0020 ..> c0020: `subscribe_events() calls _open_connection()`
- c0020 ..> c0020: `subscribe_events() calls _open_subscription()`
- c0020 ..> c0020: `subscribe_events() calls _process_notification()`
- c0020 ..> c0020: `subscribe_events() calls _subscribe_params()`
- c0020 ..> c0020: `verify_target() calls _extract_core_id()`
- c0020 ..> c0020: `verify_target() calls _resolved_session()`
- c0020 ..> c0020: `verify_target() calls get_terminal()`
- c0020 ..> c0020: `verify_target() calls server_status()`
- c0020 ..> c0020: `verify_target_sync() calls _run_sync()`
- c0020 ..> c0020: `verify_target_sync() calls verify_target()`
- c0020 ..> c0021: `_build_run_params() constructs HerdrError`
- c0020 ..> c0021: `_decode_json_line() constructs HerdrError`
- c0020 ..> c0021: `_eof_error() constructs HerdrError`
- c0020 ..> c0021: `_match_rpc_reply() constructs HerdrError`
- c0020 ..> c0021: `_open_connection() constructs HerdrError`
- c0020 ..> c0021: `_open_subscription() constructs HerdrError`
- c0020 ..> c0021: `_resolve_executable() constructs HerdrError`
- c0020 ..> c0021: `_send_and_await() constructs HerdrError`
- c0020 ..> c0021: `_validate_captured_target() constructs HerdrError`
- c0020 ..> c0021: `get_terminal() constructs HerdrError`
- c0020 ..> c0021: `read_terminal() constructs HerdrError`
- c0020 ..> c0021: `run_terminal() constructs HerdrError`
- c0020 ..> c0021: `send_keys() constructs HerdrError`
- c0020 ..> c0021: `send_text() constructs HerdrError`
- c0020 ..> c0021: `server_status() constructs HerdrError`
- c0020 ..> c0021: `subscribe_events() constructs HerdrError`
- c0020 ..> c0021: `type in _eof_error`
- c0020 ..> c0021: `verify_target() constructs HerdrError`
- c0020 ..> c0022: `type in _validate_captured_target`
- c0020 ..> c0022: `type in capture_target`
- c0020 ..> c0022: `type in capture_target_sync`
- c0020 ..> c0022: `type in read_terminal`
- c0020 ..> c0022: `type in read_terminal_sync`
- c0020 ..> c0022: `type in run_terminal`
- c0020 ..> c0022: `type in run_terminal_sync`
- c0020 ..> c0022: `type in send_keys`
- c0020 ..> c0022: `type in send_keys_sync`
- c0020 ..> c0022: `type in send_text`
- c0020 ..> c0022: `type in send_text_sync`
- c0020 ..> c0022: `type in verify_target`
- c0020 ..> c0022: `type in verify_target_sync`
- c0020 --> c0023: `field _conn`
- c0020 ..> c0023: `_ensure_connection() calls is_usable()`
- c0020 ..> c0023: `_open_connection() constructs _ConnectProcess`
- c0020 ..> c0023: `type in _close_connection`
- c0020 ..> c0023: `type in _ensure_connection`
- c0020 ..> c0023: `type in _eof_error`
- c0020 ..> c0023: `type in _open_connection`
- c0020 ..> c0023: `type in _open_subscription`
- c0020 ..> c0023: `type in _send_and_await`
- c0020 ..> c0024: `_match_rpc_reply() constructs _RpcReplyError`
- c0020 ..> c0025: `_send_and_await() constructs _UnexpectedEof`
- c0020 ..> c0026: `_build_run_params() calls _require_nonempty_str()`
- c0020 ..> c0026: `_match_rpc_reply() calls _rpc_error_from_payload()`
- c0020 ..> c0026: `_open_subscription() calls _synthetic_finished_events()`
- c0020 ..> c0026: `_process_notification() calls _synthetic_finished_events()`
- c0020 ..> c0026: `_subscribe_params() calls _require_nonempty_str()`
- c0020 ..> c0026: `_validate_captured_target() calls validate_herdr_target()`
- c0020 ..> c0026: `capture_target() calls _require_nonempty_str()`
- c0020 ..> c0026: `get_terminal() calls _require_nonempty_str()`
- c0020 ..> c0026: `inspect_terminal() calls _require_nonempty_str()`
- c0020 ..> c0026: `kill_terminal() calls _require_nonempty_str()`
- c0020 ..> c0026: `remove_terminal() calls _require_nonempty_str()`
- c0020 ..> c0026: `send_text() calls _validate_send_text()`
- c0020 ..> c0131: `_open_connection() calls create_task()`
- c0020 ..> c0154: `_resolve_executable() calls executable_path()`
- c0021 --|> c0153: `inherits`
- c0022 ..> c0026: `__post_init__() calls _require_nonempty_str()`
- c0022 ..> c0026: `__post_init__() calls _require_positive_int()`
- c0024 ..> c0002: `__init__() calls __init__()`
- c0024 ..> c0021: `type in __init__`
- c0024 ..> c0026: `__init__() calls _require_nonempty_str()`
- c0025 ..> c0021: `type in __init__`
- c0026 ..> c0021: `_require_nonempty_str() constructs HerdrError`
- c0026 ..> c0021: `_require_positive_int() constructs HerdrError`
- c0026 ..> c0021: `_rpc_error_from_payload() constructs HerdrError`
- c0026 ..> c0021: `_validate_send_text() constructs HerdrError`
- c0026 ..> c0021: `foreman_labels() constructs HerdrError`
- c0026 ..> c0021: `type in _rpc_error_from_payload`
- c0026 ..> c0021: `validate_herdr_target() constructs HerdrError`
- c0026 ..> c0022: `type in validate_herdr_target`
- c0026 ..> c0022: `validate_herdr_target() constructs HerdrTarget`
- c0026 ..> c0026: `foreman_labels() calls _sanitize_workspace_name()`
- c0027 --> c0047: `field compaction`
- c0028 ..> c0002: `_append_event() calls close()`
- c0028 ..> c0002: `_emit_osc7501() calls close()`
- c0028 ..> c0002: `_lock_session_file() calls close()`
- c0028 ..> c0002: `_open_agy_pty() calls close()`
- c0028 ..> c0002: `_pump_agy_pty() calls wait()`
- c0028 ..> c0002: `_read_private_json() calls close()`
- c0028 ..> c0002: `_run_agy_pty() calls close()`
- c0028 ..> c0002: `_run_subprocess() calls wait()`
- c0028 ..> c0003: `_append_event() calls write()`
- c0028 ..> c0003: `_emit_osc7501() calls flush()`
- c0028 ..> c0003: `_emit_osc7501() calls write()`
- c0028 ..> c0003: `_write_all() calls write()`
- c0028 ..> c0003: `_write_pty_master() calls write()`
- c0028 ..> c0003: `_write_session_record() calls write()`
- c0028 ..> c0003: `herdr_role_launcher() calls write()`
- c0028 ..> c0016: `_run_agy_pty() constructs AgyPtyCompactionState`
- c0028 ..> c0016: `type in _pump_agy_pty`
- c0028 ..> c0016: `type in _pump_agy_pty_step`
- c0028 ..> c0016: `type in _read_pty_master`
- c0028 ..> c0016: `type in _read_pty_stdin`
- c0028 ..> c0017: `_handle_antigravity_hook() calls maybe_signal_compaction()`
- c0028 ..> c0017: `_pump_agy_pty() calls finish_compacting()`
- c0028 ..> c0017: `_pump_agy_pty_step() calls maybe_trigger_child_compact()`
- c0028 ..> c0017: `_pump_agy_pty_step() calls poll_compact_completion()`
- c0028 ..> c0017: `_read_pty_master() calls check_compact_output()`
- c0028 ..> c0017: `_read_pty_stdin() calls consume_stdin_for_compact()`
- c0028 ..> c0017: `_read_pty_stdin() calls start_compacting()`
- c0028 ..> c0017: `_run_agy_pty() calls parse_compact_deadline_env()`
- c0028 ..> c0020: `_inspect_previous_terminal() calls inspect_terminal_sync()`
- c0028 ..> c0020: `_inspect_previous_terminal() calls server_status_sync()`
- c0028 ..> c0020: `_inspect_previous_terminal() constructs HerdrClient`
- c0028 ..> c0020: `_probe_hc_terminal() calls inspect_terminal_sync()`
- c0028 ..> c0020: `_probe_hc_terminal() constructs HerdrClient`
- c0028 ..> c0027: `_load_role_dir() constructs RoleDefinition`
- c0028 ..> c0027: `type in _append_pi_isolation_flags`
- c0028 ..> c0027: `type in _apply_claude_compaction`
- c0028 ..> c0027: `type in _apply_opencode_compaction`
- c0028 ..> c0027: `type in _apply_root_defaults`
- c0028 ..> c0027: `type in _build_antigravity_command`
- c0028 ..> c0027: `type in _build_claude_command`
- c0028 ..> c0027: `type in _build_codex_command`
- c0028 ..> c0027: `type in _build_opencode_command`
- c0028 ..> c0027: `type in _build_pi_command`
- c0028 ..> c0027: `type in _build_post_spawn_ready_callback`
- c0028 ..> c0027: `type in _enforce_pi_consent`
- c0028 ..> c0027: `type in _execute_role_command`
- c0028 ..> c0027: `type in _load_role_dir`
- c0028 ..> c0027: `type in _prepare_locked_session`
- c0028 ..> c0027: `type in _prepare_opencode_config`
- c0028 ..> c0027: `type in _prompt_with_skills`
- c0028 ..> c0027: `type in _resolve_launch_cwd`
- c0028 ..> c0027: `type in _role_guidance_text`
- c0028 ..> c0027: `type in _scoped_environment`
- c0028 ..> c0027: `type in _validate_resumed_session`
- c0028 ..> c0027: `type in _write_antigravity_skills`
- c0028 ..> c0027: `type in _write_initial_session_record`
- c0028 ..> c0028: `_agy_reply_from_transcript() calls _inspect_agy_entry()`
- c0028 ..> c0028: `_apply_claude_compaction() calls _snapshot_env_baseline()`
- c0028 ..> c0028: `_build_antigravity_command() calls _prompt_with_skills()`
- c0028 ..> c0028: `_build_antigravity_command() calls _role_guidance_text()`
- c0028 ..> c0028: `_build_antigravity_command() calls _write_antigravity_skills()`
- c0028 ..> c0028: `_build_claude_command() calls _apply_claude_compaction()`
- c0028 ..> c0028: `_build_claude_command() calls _local_path()`
- c0028 ..> c0028: `_build_claude_command() calls _role_guidance_text()`
- c0028 ..> c0028: `_build_codex_command() calls _role_guidance_text()`
- c0028 ..> c0028: `_build_opencode_command() calls _prepare_opencode_config()`
- c0028 ..> c0028: `_build_opencode_command() calls _snapshot_env_baseline()`
- c0028 ..> c0028: `_build_pi_command() calls _append_pi_isolation_flags()`
- c0028 ..> c0028: `_build_pi_command() calls _local_path()`
- c0028 ..> c0028: `_build_pi_command() calls _pi_extension_source()`
- c0028 ..> c0028: `_check_previous_terminal_liveness() calls _inspect_previous_terminal()`
- c0028 ..> c0028: `_check_previous_terminal_liveness() calls _is_live_matching_terminal()`
- c0028 ..> c0028: `_execute_role_command() calls _build_post_spawn_ready_callback()`
- c0028 ..> c0028: `_execute_role_command() calls _emit_osc7501()`
- c0028 ..> c0028: `_execute_role_command() calls _run_agy_pty()`
- c0028 ..> c0028: `_execute_role_command() calls _run_subprocess()`
- c0028 ..> c0028: `_execute_role_command() calls format_osc7501()`
- c0028 ..> c0028: `_find_named_role_dir() calls discover_roles()`
- c0028 ..> c0028: `_handle_antigravity_hook() calls _agy_reply_from_transcript()`
- c0028 ..> c0028: `_handle_antigravity_hook() calls _append_event()`
- c0028 ..> c0028: `_handle_antigravity_hook() calls _emit_osc7501()`
- c0028 ..> c0028: `_handle_antigravity_hook() calls _extract_agy_tool_name()`
- c0028 ..> c0028: `_handle_antigravity_hook() calls _update_native_session_id()`
- c0028 ..> c0028: `_handle_antigravity_hook() calls format_osc7501()`
- c0028 ..> c0028: `_handle_claude_hook() calls _append_event()`
- c0028 ..> c0028: `_handle_claude_hook() calls _emit_osc7501()`
- c0028 ..> c0028: `_handle_claude_hook() calls _handle_claude_notification()`
- c0028 ..> c0028: `_handle_claude_hook() calls _update_native_session_id()`
- c0028 ..> c0028: `_handle_claude_hook() calls format_osc7501()`
- c0028 ..> c0028: `_handle_claude_notification() calls _emit_osc7501()`
- c0028 ..> c0028: `_handle_claude_notification() calls format_osc7501()`
- c0028 ..> c0028: `_handle_codex_hook() calls _append_event()`
- c0028 ..> c0028: `_handle_codex_hook() calls _emit_osc7501()`
- c0028 ..> c0028: `_handle_codex_hook() calls _update_native_session_id()`
- c0028 ..> c0028: `_handle_codex_hook() calls format_osc7501()`
- c0028 ..> c0028: `_inspect_agy_entry() calls _read_agy_full_line()`
- c0028 ..> c0028: `_load_role_dir() calls _local_path()`
- c0028 ..> c0028: `_load_role_dir() calls _read_agent_json()`
- c0028 ..> c0028: `_load_role_dir() calls _resolve_agent_type()`
- c0028 ..> c0028: `_load_role_dir() calls _resolve_model_and_effort()`
- c0028 ..> c0028: `_load_role_dir() calls _resolve_role_skills()`
- c0028 ..> c0028: `_load_role_dir() calls _role_name_and_description()`
- c0028 ..> c0028: `_load_role_dir() calls _validate_loaded_role()`
- c0028 ..> c0028: `_load_role_dir() calls _validate_resources()`
- c0028 ..> c0028: `_lock_session_file() calls _sessions_directory()`
- c0028 ..> c0028: `_lookup_parent_terminal_policy() calls _probe_hc_terminal()`
- c0028 ..> c0028: `_lookup_parent_terminal_policy() calls _verify_parent_record()`
- c0028 ..> c0028: `_merge_saved_root_env() calls _read_private_json()`
- c0028 ..> c0028: `_merge_saved_root_env() calls _runtime_directory()`
- c0028 ..> c0028: `_open_agy_pty() calls _copy_winsize()`
- c0028 ..> c0028: `_pi_extension_source() calls _js_hook_preamble()`
- c0028 ..> c0028: `_prepare_locked_session() calls _lock_session_file()`
- c0028 ..> c0028: `_prepare_locked_session() calls _read_session_record()`
- c0028 ..> c0028: `_prepare_locked_session() calls _resolve_launch_cwd()`
- c0028 ..> c0028: `_prepare_locked_session() calls _validate_resumed_session()`
- c0028 ..> c0028: `_prepare_locked_session() calls _write_initial_session_record()`
- c0028 ..> c0028: `_prepare_opencode_config() calls _apply_opencode_compaction()`
- c0028 ..> c0028: `_prepare_opencode_config() calls _local_path()`
- c0028 ..> c0028: `_prompt_with_skills() calls _role_guidance_text()`
- c0028 ..> c0028: `_pump_agy_pty() calls _maybe_fire_pty_ready()`
- c0028 ..> c0028: `_pump_agy_pty() calls _pump_agy_pty_step()`
- c0028 ..> c0028: `_pump_agy_pty() calls _should_stop_pty()`
- c0028 ..> c0028: `_pump_agy_pty_step() calls _read_pty_master()`
- c0028 ..> c0028: `_pump_agy_pty_step() calls _read_pty_stdin()`
- c0028 ..> c0028: `_pump_agy_pty_step() calls _write_pty_master()`
- c0028 ..> c0028: `_read_pty_master() calls _write_all()`
- c0028 ..> c0028: `_read_session_record() calls _read_private_json()`
- c0028 ..> c0028: `_read_session_record() calls _session_record_path()`
- c0028 ..> c0028: `_record_terminal_policy() calls _safe_child_record_path()`
- c0028 ..> c0028: `_record_terminal_policy() calls _terminals_directory()`
- c0028 ..> c0028: `_record_terminal_policy() calls _write_session_record()`
- c0028 ..> c0028: `_resolve_current_depth() calls _lookup_parent_terminal_policy()`
- c0028 ..> c0028: `_resolve_current_depth() calls _parse_depth()`
- c0028 ..> c0028: `_resolve_delegation_depth() calls _parse_depth()`
- c0028 ..> c0028: `_resolve_delegation_depth() calls _resolve_current_depth()`
- c0028 ..> c0028: `_resolve_role_skills() calls _local_path()`
- c0028 ..> c0028: `_resolve_role_target() calls _find_named_role_dir()`
- c0028 ..> c0028: `_resolve_role_target() calls _find_path_role()`
- c0028 ..> c0028: `_resolve_role_target() calls _infer_workspace_from_role()`
- c0028 ..> c0028: `_resolve_root_context() calls _extract_hc_parent_id()`
- c0028 ..> c0028: `_resolve_root_context() calls _probe_hc_terminal()`
- c0028 ..> c0028: `_resolve_root_context() calls _read_private_json()`
- c0028 ..> c0028: `_resolve_root_context() calls _runtime_directory()`
- c0028 ..> c0028: `_role_name_and_description() calls _agents_md_description()`
- c0028 ..> c0028: `_run_agy_pty() calls _open_agy_pty()`
- c0028 ..> c0028: `_run_agy_pty() calls _pump_agy_pty()`
- c0028 ..> c0028: `_run_internal_hook() calls _handle_antigravity_hook()`
- c0028 ..> c0028: `_run_internal_hook() calls _handle_claude_hook()`
- c0028 ..> c0028: `_run_internal_hook() calls _handle_codex_hook()`
- c0028 ..> c0028: `_run_internal_hook() calls _parse_hook_payload()`
- c0028 ..> c0028: `_run_internal_hook() calls _resolve_osc_target()`
- c0028 ..> c0028: `_run_subprocess() calls _poll_startup_ready()`
- c0028 ..> c0028: `_save_root_env() calls _runtime_directory()`
- c0028 ..> c0028: `_save_root_env() calls _workspace_secret_names()`
- c0028 ..> c0028: `_save_root_env() calls _write_session_record()`
- c0028 ..> c0028: `_scoped_environment() calls _apply_root_defaults()`
- c0028 ..> c0028: `_scoped_environment() calls _prepend_runtime_bins()`
- c0028 ..> c0028: `_scoped_environment() calls _restore_saved_env()`
- c0028 ..> c0028: `_scoped_environment() calls _strip_hidden_secrets()`
- c0028 ..> c0028: `_scoped_environment() calls herdr_role_launcher()`
- c0028 ..> c0028: `_session_record_path() calls _sessions_directory()`
- c0028 ..> c0028: `_sessions_directory() calls _runtime_directory()`
- c0028 ..> c0028: `_strip_hidden_secrets() calls _workspace_secret_names()`
- c0028 ..> c0028: `_terminals_directory() calls _runtime_directory()`
- c0028 ..> c0028: `_update_native_session_id() calls _read_private_json()`
- c0028 ..> c0028: `_update_native_session_id() calls _write_session_record()`
- c0028 ..> c0028: `_validate_loaded_role() calls _validate_selector()`
- c0028 ..> c0028: `_validate_resumed_session() calls _check_previous_terminal_liveness()`
- c0028 ..> c0028: `_verify_parent_record() calls _probe_hc_terminal()`
- c0028 ..> c0028: `_verify_parent_record() calls _read_private_json()`
- c0028 ..> c0028: `_verify_parent_record() calls _safe_child_record_path()`
- c0028 ..> c0028: `_verify_parent_record() calls _terminals_directory()`
- c0028 ..> c0028: `_write_initial_session_record() calls _attach_hc_metadata()`
- c0028 ..> c0028: `_write_initial_session_record() calls _session_record_path()`
- c0028 ..> c0028: `_write_initial_session_record() calls _write_session_record()`
- c0028 ..> c0028: `discover_roles() calls _load_role_dir()`
- c0028 ..> c0028: `format_osc7501() calls _encode_b64()`
- c0028 ..> c0028: `format_osc7501() calls _normalize_app()`
- c0028 ..> c0028: `herdr_role_launcher() calls _runtime_directory()`
- c0028 ..> c0028: `launch_role() calls _child_reporting_guidance()`
- c0028 ..> c0028: `launch_role() calls _enforce_pi_consent()`
- c0028 ..> c0028: `launch_role() calls _execute_role_command()`
- c0028 ..> c0028: `launch_role() calls _load_role_dir()`
- c0028 ..> c0028: `launch_role() calls _merge_saved_root_env()`
- c0028 ..> c0028: `launch_role() calls _prepare_locked_session()`
- c0028 ..> c0028: `launch_role() calls _record_terminal_policy()`
- c0028 ..> c0028: `launch_role() calls _resolve_delegation_depth()`
- c0028 ..> c0028: `launch_role() calls _resolve_osc_target()`
- c0028 ..> c0028: `launch_role() calls _resolve_role_target()`
- c0028 ..> c0028: `launch_role() calls _resolve_root_context()`
- c0028 ..> c0028: `launch_role() calls _save_root_env()`
- c0028 ..> c0028: `launch_role() calls _scoped_environment()`
- c0028 ..> c0028: `launch_role() calls _validate_selector()`
- c0028 ..> c0028: `main() calls _print_role_list()`
- c0028 ..> c0028: `main() calls _run_internal_hook()`
- c0028 ..> c0028: `main() calls discover_roles()`
- c0028 ..> c0028: `main() calls launch_role()`
- c0028 ..> c0033: `_maybe_fire_pty_ready() calls poll()`
- c0028 ..> c0033: `_poll_startup_ready() calls poll()`
- c0028 ..> c0033: `_should_stop_pty() calls poll()`
- c0028 ..> c0040: `_enforce_pi_consent() calls saved_pi_home()`
- c0028 ..> c0044: `_resolve_role_skills() calls selected_skill_files()`
- c0028 ..> c0047: `_load_role_dir() constructs CompactionSettings`
- c0028 ..> c0050: `_load_role_dir() calls validate_compaction()`
- c0028 ..> c0074: `_read_private_json() calls load()`
- c0028 ..> c0076: `_read_pty_master() calls read()`
- c0028 ..> c0076: `_read_pty_stdin() calls read()`
- c0028 ..> c0076: `_run_internal_hook() calls read()`
- c0028 ..> c0078: `herdr_role_launcher() calls quote()`
- c0028 ..> c0080: `main() calls error()`
- c0028 ..> c0084: `_save_root_env() calls update()`
- c0028 ..> c0084: `_strip_hidden_secrets() calls update()`
- c0028 ..> c0094: `_write_pty_master() calls clear()`
- c0028 ..> c0153: `_agents_md_description() constructs FactoryError`
- c0028 ..> c0153: `_append_pi_isolation_flags() constructs FactoryError`
- c0028 ..> c0153: `_apply_claude_compaction() constructs FactoryError`
- c0028 ..> c0153: `_apply_opencode_compaction() constructs FactoryError`
- c0028 ..> c0153: `_check_previous_terminal_liveness() constructs FactoryError`
- c0028 ..> c0153: `_enforce_pi_consent() constructs FactoryError`
- c0028 ..> c0153: `_find_named_role_dir() constructs FactoryError`
- c0028 ..> c0153: `_load_role_dir() constructs FactoryError`
- c0028 ..> c0153: `_local_path() constructs FactoryError`
- c0028 ..> c0153: `_lock_session_file() constructs FactoryError`
- c0028 ..> c0153: `_normalize_app() constructs FactoryError`
- c0028 ..> c0153: `_open_agy_pty() constructs FactoryError`
- c0028 ..> c0153: `_parse_depth() constructs FactoryError`
- c0028 ..> c0153: `_prepare_opencode_config() constructs FactoryError`
- c0028 ..> c0153: `_read_agent_json() constructs FactoryError`
- c0028 ..> c0153: `_resolve_current_depth() constructs FactoryError`
- c0028 ..> c0153: `_resolve_delegation_depth() constructs FactoryError`
- c0028 ..> c0153: `_resolve_launch_cwd() constructs FactoryError`
- c0028 ..> c0153: `_resolve_role_target() constructs FactoryError`
- c0028 ..> c0153: `_resolve_root_context() constructs FactoryError`
- c0028 ..> c0153: `_run_subprocess() constructs FactoryError`
- c0028 ..> c0153: `_runtime_directory() constructs FactoryError`
- c0028 ..> c0153: `_safe_child_record_path() constructs FactoryError`
- c0028 ..> c0153: `_session_record_path() constructs FactoryError`
- c0028 ..> c0153: `_validate_loaded_role() constructs FactoryError`
- c0028 ..> c0153: `_validate_resources() constructs FactoryError`
- c0028 ..> c0153: `_validate_resumed_session() constructs FactoryError`
- c0028 ..> c0153: `_validate_selector() constructs FactoryError`
- c0028 ..> c0153: `format_osc7501() constructs FactoryError`
- c0028 ..> c0153: `herdr_role_launcher() constructs FactoryError`
- c0028 ..> c0157: `_lock_session_file() calls check_real_path()`
- c0028 ..> c0157: `_read_private_json() calls check_real_path()`
- c0028 ..> c0157: `_runtime_directory() calls check_real_path()`
- c0028 ..> c0157: `_sessions_directory() calls check_real_path()`
- c0028 ..> c0157: `_terminals_directory() calls check_real_path()`
- c0028 ..> c0157: `_write_session_record() calls check_real_path()`
- c0028 ..> c0157: `launch_role() calls check_real_path()`
- c0028 ..> c0160: `_local_path() calls nonblank()`
- c0028 ..> c0160: `_resolve_agent_type() calls nonblank()`
- c0028 ..> c0160: `_resolve_model_and_effort() calls nonblank()`
- c0028 ..> c0160: `_role_name_and_description() calls nonblank()`
- c0028 ..> c0160: `_validate_selector() calls nonblank()`
- c0029 ..> c0002: `_terminate_group() calls close()`
- c0029 ..> c0002: `_terminate_group() calls wait()`
- c0029 ..> c0029: `_extract_claude_models() calls _extract_claude_model_values()`
- c0029 ..> c0029: `_parse_antigravity() calls _split_agy_effort()`
- c0029 ..> c0029: `_parse_claude_code() calls _extract_claude_models()`
- c0029 ..> c0029: `_run_discovery() calls _terminate_group()`
- c0029 ..> c0029: `list_native_models() calls _run_discovery()`
- c0029 ..> c0029: `main() calls list_native_models()`
- c0029 ..> c0153: `_extract_claude_model_values() constructs FactoryError`
- c0029 ..> c0153: `_extract_claude_models() constructs FactoryError`
- c0029 ..> c0153: `_parse_antigravity() constructs FactoryError`
- c0029 ..> c0153: `_parse_claude_code() constructs FactoryError`
- c0029 ..> c0153: `_parse_codex() constructs FactoryError`
- c0029 ..> c0153: `_parse_opencode() constructs FactoryError`
- c0029 ..> c0153: `_parse_pi() constructs FactoryError`
- c0029 ..> c0153: `_run_discovery() constructs FactoryError`
- c0029 ..> c0153: `list_native_models() constructs FactoryError`
- c0029 ..> c0162: `_run_discovery() calls check_watch_stop()`
- c0030 ..> c0012: `report() calls report_owner_status()`
- c0030 ..> c0012: `saved() calls read_state()`
- c0030 ..> c0012: `status() calls request()`
- c0030 ..> c0032: `start() calls start_herdr_owner()`
- c0030 ..> c0046: `type in __init__`
- c0030 ..> c0149: `type in __init__`
- c0031 ..> c0002: `_await_exit_confirmation() calls wait()`
- c0031 ..> c0002: `_cleanup() calls close()`
- c0031 ..> c0002: `_close_clients() calls close()`
- c0031 ..> c0002: `_complete_handover() calls close()`
- c0031 ..> c0002: `_spawn_foreman_target() calls wait()`
- c0031 ..> c0002: `control() calls close()`
- c0031 ..> c0002: `reap_watcher() calls wait()`
- c0031 ..> c0002: `relay() calls close()`
- c0031 ..> c0002: `run() calls close()`
- c0031 ..> c0002: `run() calls wait()`
- c0031 ..> c0002: `start_watcher() calls close()`
- c0031 ..> c0003: `_complete_handover() calls write()`
- c0031 ..> c0003: `control() calls write()`
- c0031 ..> c0003: `relay() calls write()`
- c0031 ..> c0003: `run() calls write()`
- c0031 ..> c0010: `relay() calls _watcher_request()`
- c0031 --> c0020: `field client`
- c0031 --> c0020: `field send_client`
- c0031 ..> c0020: `_check_confirmed_finished() calls get_terminal()`
- c0031 ..> c0020: `_check_confirmed_finished() calls server_status()`
- c0031 ..> c0020: `_confirm_foreman_stopped() calls remove_terminal()`
- c0031 ..> c0020: `_consume_subscribe_stream() calls subscribe_events()`
- c0031 ..> c0020: `_prepare_launch_resources() constructs HerdrClient`
- c0031 ..> c0020: `_recheck_after_stream_drop() calls verify_target()`
- c0031 ..> c0020: `_relay_request() calls send_text()`
- c0031 ..> c0020: `_run_compact_send() calls send_text()`
- c0031 ..> c0020: `_run_compact_send() constructs HerdrClient`
- c0031 ..> c0020: `_spawn_foreman_target() calls run_terminal()`
- c0031 ..> c0020: `_verify_loop() calls verify_target()`
- c0031 ..> c0021: `type in _handle_verify_failure`
- c0031 ..> c0021: `type in _recheck_after_stream_drop`
- c0031 --> c0022: `field target`
- c0031 ..> c0022: `_launch_foreman() calls to_dict()`
- c0031 ..> c0022: `_spawn_foreman_target() calls to_dict()`
- c0031 ..> c0022: `type in _await_exit_confirmation`
- c0031 ..> c0022: `type in _check_confirmed_finished`
- c0031 ..> c0022: `type in _consume_subscribe_stream`
- c0031 ..> c0022: `type in _handle_verify_failure`
- c0031 ..> c0022: `type in _recheck_after_stream_drop`
- c0031 ..> c0022: `type in _spawn_foreman_target`
- c0031 ..> c0022: `type in _start_supervision`
- c0031 ..> c0022: `type in _subscribe_loop`
- c0031 ..> c0022: `type in _verify_loop`
- c0031 ..> c0022: `type in _watch_pidfd`
- c0031 ..> c0026: `_prepare_launch_resources() calls foreman_labels()`
- c0031 ..> c0031: `_await_exit_confirmation() calls _check_confirmed_finished()`
- c0031 ..> c0031: `_await_exit_confirmation() calls _confirm_foreman_stopped()`
- c0031 ..> c0031: `_cleanup() calls _close_clients()`
- c0031 ..> c0031: `_cleanup() calls _remove_control_socket()`
- c0031 ..> c0031: `_cleanup() calls _terminate_owned_foreman()`
- c0031 ..> c0031: `_cleanup() calls save()`
- c0031 ..> c0031: `_cleanup() calls stop_watcher()`
- c0031 ..> c0031: `_confirm_foreman_stopped() calls save()`
- c0031 ..> c0031: `_confirm_foreman_stopped() calls stop_watcher()`
- c0031 ..> c0031: `_consume_subscribe_stream() calls _check_confirmed_finished()`
- c0031 ..> c0031: `_consume_subscribe_stream() calls _confirm_foreman_stopped()`
- c0031 ..> c0031: `_consume_subscribe_stream() calls _recheck_after_stream_drop()`
- c0031 ..> c0031: `_handle_verify_failure() calls _check_confirmed_finished()`
- c0031 ..> c0031: `_handle_verify_failure() calls _confirm_foreman_stopped()`
- c0031 ..> c0031: `_handle_verify_failure() calls _latch_unknown()`
- c0031 ..> c0031: `_latch_unknown() calls save()`
- c0031 ..> c0031: `_latch_unknown() calls stop_watcher()`
- c0031 ..> c0031: `_launch_foreman() calls _consume_owner_events()`
- c0031 ..> c0031: `_launch_foreman() calls _prepare_launch_resources()`
- c0031 ..> c0031: `_launch_foreman() calls _spawn_foreman_target()`
- c0031 ..> c0031: `_launch_foreman() calls _start_supervision()`
- c0031 ..> c0031: `_launch_foreman() calls _wait_for_owner_ready()`
- c0031 ..> c0031: `_launch_foreman() calls save()`
- c0031 ..> c0031: `_poll_owner_ready_event() calls save()`
- c0031 ..> c0031: `_recheck_after_stream_drop() calls _check_confirmed_finished()`
- c0031 ..> c0031: `_recheck_after_stream_drop() calls _confirm_foreman_stopped()`
- c0031 ..> c0031: `_recheck_after_stream_drop() calls _latch_unknown()`
- c0031 ..> c0031: `_relay_request() calls save()`
- c0031 ..> c0031: `_schedule_compact() calls _run_compact_send()`
- c0031 ..> c0031: `_spawn_foreman_target() calls save()`
- c0031 ..> c0031: `_start_supervision() calls _subscribe_loop()`
- c0031 ..> c0031: `_start_supervision() calls _verify_loop()`
- c0031 ..> c0031: `_start_supervision() calls _watch_pidfd()`
- c0031 ..> c0031: `_subscribe_loop() calls _consume_subscribe_stream()`
- c0031 ..> c0031: `_subscribe_loop() calls _recheck_after_stream_drop()`
- c0031 ..> c0031: `_verify_loop() calls _consume_owner_events()`
- c0031 ..> c0031: `_verify_loop() calls _handle_verify_failure()`
- c0031 ..> c0031: `_verify_loop() calls _schedule_compact()`
- c0031 ..> c0031: `_wait_for_owner_ready() calls _poll_owner_ready_event()`
- c0031 ..> c0031: `_watch_pidfd() calls _await_exit_confirmation()`
- c0031 ..> c0031: `_watch_pidfd() calls _latch_unknown()`
- c0031 ..> c0031: `control() calls start_watcher()`
- c0031 ..> c0031: `control() calls stop_watcher()`
- c0031 ..> c0031: `reap_watcher() calls save()`
- c0031 ..> c0031: `relay() calls _relay_request()`
- c0031 ..> c0031: `run() calls _cleanup()`
- c0031 ..> c0031: `run() calls _complete_handover()`
- c0031 ..> c0031: `run() calls _launch_foreman()`
- c0031 ..> c0031: `run() calls save()`
- c0031 ..> c0031: `start_watcher() calls reap_watcher()`
- c0031 ..> c0031: `start_watcher() calls relay()`
- c0031 ..> c0031: `start_watcher() calls stop_watcher()`
- c0031 --> c0033: `field _tailer`
- c0031 ..> c0033: `_consume_owner_events() calls is_drained()`
- c0031 ..> c0033: `_consume_owner_events() calls poll()`
- c0031 ..> c0033: `_consume_owner_events() calls truncate()`
- c0031 ..> c0033: `_poll_owner_ready_event() calls poll()`
- c0031 ..> c0034: `_cleanup() calls remove_events_dir()`
- c0031 ..> c0034: `_close_clients() calls close_pidfd()`
- c0031 ..> c0034: `_launch_foreman() calls pin_herdr_pidfd()`
- c0031 ..> c0034: `_prepare_launch_resources() calls create_events_log()`
- c0031 ..> c0034: `_prepare_launch_resources() calls foreman_argv()`
- c0031 ..> c0034: `_prepare_launch_resources() calls send_rpc_timeout()`
- c0031 ..> c0034: `_relay_request() calls send_rpc_timeout()`
- c0031 ..> c0034: `_terminate_owned_foreman() calls cleanup_owned_target()`
- c0031 ..> c0034: `_terminate_owned_foreman() calls cleanup_terminal()`
- c0031 ..> c0046: `__init__() constructs AgentShellLifecycleDeadlines`
- c0031 ..> c0046: `run() constructs AgentShellLifecycleDeadlines`
- c0031 ..> c0078: `_relay_request() calls quote()`
- c0031 ..> c0131: `_schedule_compact() calls create_task()`
- c0031 ..> c0131: `_spawn_foreman_target() calls create_task()`
- c0031 ..> c0131: `_start_supervision() calls create_task()`
- c0031 ..> c0131: `run() calls create_task()`
- c0031 ..> c0131: `start_watcher() calls create_task()`
- c0031 ..> c0153: `_complete_handover() constructs FactoryError`
- c0031 ..> c0153: `_confirm_foreman_stopped() constructs FactoryError`
- c0031 ..> c0153: `_latch_unknown() constructs FactoryError`
- c0031 ..> c0153: `_prepare_launch_resources() constructs FactoryError`
- c0031 ..> c0153: `_relay_request() constructs FactoryError`
- c0031 ..> c0153: `_spawn_foreman_target() constructs FactoryError`
- c0031 ..> c0153: `_wait_for_owner_ready() constructs FactoryError`
- c0031 ..> c0153: `control() constructs FactoryError`
- c0031 ..> c0153: `reap_watcher() constructs FactoryError`
- c0031 ..> c0153: `run() constructs FactoryError`
- c0031 ..> c0153: `start_watcher() constructs FactoryError`
- c0031 ..> c0157: `save() calls replace_generated_json()`
- c0032 ..> c0002: `_reap_unadopted() calls wait()`
- c0032 ..> c0002: `entrypoint() calls close()`
- c0032 ..> c0002: `start_herdr_owner() calls close()`
- c0032 ..> c0007: `start_herdr_owner() calls runtime_directory()`
- c0032 ..> c0010: `entrypoint() calls _prepare_owner_startup()`
- c0032 ..> c0012: `start_herdr_owner() calls _reply()`
- c0032 ..> c0020: `start_herdr_owner() calls _resolve_executable()`
- c0032 ..> c0020: `start_herdr_owner() constructs HerdrClient`
- c0032 ..> c0031: `entrypoint() calls run()`
- c0032 ..> c0031: `main() calls run()`
- c0032 ..> c0031: `main() constructs HerdrOwnerDaemon`
- c0032 ..> c0032: `entrypoint() calls _report_startup_error()`
- c0032 ..> c0032: `entrypoint() calls main()`
- c0032 ..> c0032: `start_herdr_owner() calls _reap_unadopted()`
- c0032 ..> c0032: `start_herdr_owner() calls subprocess_popen_owner()`
- c0032 ..> c0046: `start_herdr_owner() constructs AgentShellLifecycleDeadlines`
- c0032 ..> c0046: `type in start_herdr_owner`
- c0032 ..> c0131: `main() calls create_task()`
- c0032 ..> c0141: `start_herdr_owner() calls spec()`
- c0032 ..> c0149: `type in start_herdr_owner`
- c0032 ..> c0153: `_reap_unadopted() constructs FactoryError`
- c0032 ..> c0153: `start_herdr_owner() constructs FactoryError`
- c0033 ..> c0002: `close() calls close()`
- c0033 ..> c0076: `poll() calls read()`
- c0034 ..> c0020: `_kill_and_remove_terminal() calls kill_terminal()`
- c0034 ..> c0020: `_kill_and_remove_terminal() calls remove_terminal()`
- c0034 ..> c0020: `cleanup_owned_target() calls get_terminal()`
- c0034 ..> c0020: `cleanup_owned_target() calls server_status()`
- c0034 ..> c0020: `pin_herdr_pidfd() calls verify_target()`
- c0034 ..> c0020: `type in _kill_and_remove_terminal`
- c0034 ..> c0020: `type in cleanup_owned_target`
- c0034 ..> c0020: `type in cleanup_terminal`
- c0034 ..> c0020: `type in pin_herdr_pidfd`
- c0034 ..> c0022: `type in _verify_owned_info`
- c0034 ..> c0022: `type in cleanup_owned_target`
- c0034 ..> c0022: `type in pin_herdr_pidfd`
- c0034 ..> c0028: `create_events_log() calls _runtime_directory()`
- c0034 ..> c0028: `foreman_argv() calls herdr_role_launcher()`
- c0034 ..> c0033: `close_pidfd() calls close()`
- c0034 ..> c0033: `create_events_log() calls close()`
- c0034 ..> c0033: `create_events_log() constructs EventLogTailer`
- c0034 ..> c0033: `drain_and_truncate_log() calls poll()`
- c0034 ..> c0033: `drain_and_truncate_log() calls truncate()`
- c0034 ..> c0033: `remove_events_dir() calls close()`
- c0034 ..> c0033: `type in create_events_log`
- c0034 ..> c0033: `type in drain_and_truncate_log`
- c0034 ..> c0033: `type in remove_events_dir`
- c0034 ..> c0034: `cleanup_owned_target() calls _kill_and_remove_terminal()`
- c0034 ..> c0034: `cleanup_owned_target() calls _verify_owned_info()`
- c0034 ..> c0034: `cleanup_terminal() calls _kill_and_remove_terminal()`
- c0034 ..> c0034: `foreman_argv() calls foreman_role_arg()`
- c0034 ..> c0034: `pin_herdr_pidfd() calls close_pidfd()`
- c0034 ..> c0034: `pin_herdr_pidfd() calls open_pidfd()`
- c0034 ..> c0034: `pin_herdr_pidfd() calls pidfd_exited()`
- c0034 ..> c0153: `_verify_owned_info() constructs FactoryError`
- c0034 ..> c0153: `cleanup_owned_target() constructs FactoryError`
- c0034 ..> c0153: `cleanup_terminal() constructs FactoryError`
- c0034 ..> c0153: `create_events_log() constructs FactoryError`
- c0034 ..> c0153: `pin_herdr_pidfd() constructs FactoryError`
- c0034 ..> c0157: `create_events_log() calls check_real_path()`
- c0035 ..> c0009: `_cleanup_after_failed_start() calls run()`
- c0035 ..> c0009: `_launch_terminal() calls run()`
- c0035 ..> c0009: `close() calls run()`
- c0035 ..> c0020: `_client() constructs HerdrClient`
- c0035 ..> c0020: `_is_confirmed_own_exit() calls get_terminal_sync()`
- c0035 ..> c0020: `_is_confirmed_own_exit() calls server_status_sync()`
- c0035 ..> c0020: `_maybe_send_compact() calls send_text_sync()`
- c0035 ..> c0020: `_maybe_verify_startup() calls verify_target_sync()`
- c0035 ..> c0020: `_verify_target_or_raise() calls verify_target_sync()`
- c0035 ..> c0020: `send() calls send_text_sync()`
- c0035 ..> c0020: `type in _client`
- c0035 ..> c0020: `type in _is_confirmed_own_exit`
- c0035 --> c0022: `field target`
- c0035 ..> c0022: `type in _is_confirmed_own_exit`
- c0035 ..> c0026: `start() calls foreman_labels()`
- c0035 --> c0033: `field _tailer`
- c0035 ..> c0033: `_poll_replies() calls poll()`
- c0035 ..> c0033: `_poll_until_ready() calls poll()`
- c0035 ..> c0033: `wait() calls is_drained()`
- c0035 ..> c0033: `wait() calls truncate()`
- c0035 ..> c0034: `_await_startup_ready() calls pidfd_exited()`
- c0035 ..> c0034: `_cleanup_after_failed_start() calls close_pidfd()`
- c0035 ..> c0034: `_cleanup_after_failed_start() calls remove_events_dir()`
- c0035 ..> c0034: `_launch_terminal() calls foreman_argv()`
- c0035 ..> c0034: `_maybe_send_compact() calls pidfd_exited()`
- c0035 ..> c0034: `_sleep_or_watch_pidfd() calls pidfd_exited()`
- c0035 ..> c0034: `close() calls close_pidfd()`
- c0035 ..> c0034: `close() calls remove_events_dir()`
- c0035 ..> c0034: `send() calls pidfd_exited()`
- c0035 ..> c0034: `send() calls send_rpc_timeout()`
- c0035 ..> c0034: `start() calls create_events_log()`
- c0035 ..> c0034: `wait() calls pidfd_exited()`
- c0035 ..> c0035: `_await_startup_ready() calls _maybe_verify_startup()`
- c0035 ..> c0035: `_await_startup_ready() calls _poll_until_ready()`
- c0035 ..> c0035: `_await_startup_ready() calls _raise_startup_exited()`
- c0035 ..> c0035: `_await_startup_ready() calls _raise_startup_timeout()`
- c0035 ..> c0035: `_await_startup_ready() calls _sleep_or_watch_pidfd()`
- c0035 ..> c0035: `_launch_terminal() calls _warn()`
- c0035 ..> c0035: `_maybe_send_compact() calls _client()`
- c0035 ..> c0035: `_maybe_verify_during_wait() calls _verify_target_or_raise()`
- c0035 ..> c0035: `_maybe_verify_startup() calls _client()`
- c0035 ..> c0035: `_poll_replies() calls _consume_event()`
- c0035 ..> c0035: `_poll_replies() calls _maybe_send_compact()`
- c0035 ..> c0035: `_poll_until_ready() calls _consume_event()`
- c0035 ..> c0035: `_raise_startup_timeout() calls _cleanup_after_failed_start()`
- c0035 ..> c0035: `_verify_target_or_raise() calls _client()`
- c0035 ..> c0035: `_verify_target_or_raise() calls _is_confirmed_own_exit()`
- c0035 ..> c0035: `send() calls _client()`
- c0035 ..> c0035: `start() calls _await_startup_ready()`
- c0035 ..> c0035: `start() calls _cleanup_after_failed_start()`
- c0035 ..> c0035: `start() calls _launch_terminal()`
- c0035 ..> c0035: `wait() calls _maybe_verify_during_wait()`
- c0035 ..> c0035: `wait() calls _poll_replies()`
- c0035 ..> c0035: `wait() calls _sleep_or_watch_pidfd()`
- c0035 ..> c0035: `wait() calls _verify_target_or_raise()`
- c0035 ..> c0046: `__init__() constructs AgentShellLifecycleDeadlines`
- c0035 ..> c0046: `type in __init__`
- c0035 --> c0048: `field _received`
- c0035 ..> c0048: `_consume_event() constructs ForemanReply`
- c0035 ..> c0048: `type in wait`
- c0035 ..> c0057: `_raise_startup_exited() calls how_to_reach()`
- c0035 ..> c0057: `_raise_startup_timeout() calls how_to_reach()`
- c0035 ..> c0057: `send() calls how_to_reach()`
- c0035 ..> c0057: `startup_hint() calls how_to_reach()`
- c0035 ..> c0062: `type in __init__`
- c0035 ..> c0141: `_client() calls spec()`
- c0035 ..> c0141: `start() calls spec()`
- c0035 ..> c0149: `type in __init__`
- c0035 --> c0153: `field _startup_cleanup_error`
- c0035 ..> c0153: `_cleanup_after_failed_start() constructs FactoryError`
- c0035 ..> c0153: `_raise_startup_exited() constructs FactoryError`
- c0035 ..> c0153: `_raise_startup_timeout() constructs FactoryError`
- c0035 ..> c0153: `_verify_target_or_raise() constructs FactoryError`
- c0035 ..> c0153: `close() constructs FactoryError`
- c0035 ..> c0153: `send() constructs FactoryError`
- c0035 ..> c0153: `wait() constructs FactoryError`
- c0035 ..> c0162: `_await_startup_ready() calls check_watch_stop()`
- c0035 ..> c0162: `send() calls check_watch_stop()`
- c0035 ..> c0162: `start() calls check_watch_stop()`
- c0035 ..> c0162: `wait() calls check_watch_stop()`
- c0036 ..> c0036: `_dedupe_harnesses() calls _agent_file_harness()`
- c0036 ..> c0036: `_read_foreman_agent() calls _validate_agent()`
- c0036 ..> c0036: `_read_foreman_agent() calls _validate_resources()`
- c0036 ..> c0036: `_read_foreman_agent() calls read_definition()`
- c0036 ..> c0036: `_resolve_foreman_resources() calls _resolve_resource_path()`
- c0036 ..> c0036: `_resolve_resource_path() calls relative_path()`
- c0036 ..> c0036: `_validate_agent() calls _local_selection()`
- c0036 ..> c0036: `_validate_agent() calls _validate_agent_compaction()`
- c0036 ..> c0036: `_validate_roster() calls _local_selection()`
- c0036 ..> c0036: `_validate_roster() calls relative_path()`
- c0036 ..> c0036: `configured_workspace_harnesses() calls _configured_foreman_ref()`
- c0036 ..> c0036: `configured_workspace_harnesses() calls _dedupe_harnesses()`
- c0036 ..> c0036: `foreman_launch() calls _read_foreman_agent()`
- c0036 ..> c0036: `foreman_launch() calls _resolve_foreman_resources()`
- c0036 ..> c0036: `foreman_launch() calls relative_path()`
- c0036 ..> c0036: `read_definition() calls _validate_agent()`
- c0036 ..> c0036: `read_definition() calls _validate_resources()`
- c0036 ..> c0036: `read_definition() calls _validate_roster()`
- c0036 ..> c0050: `_validate_agent_compaction() calls validate_compaction()`
- c0036 ..> c0153: `_read_foreman_agent() constructs FactoryError`
- c0036 ..> c0153: `_resolve_foreman_resources() constructs FactoryError`
- c0036 ..> c0153: `_resolve_resource_path() constructs FactoryError`
- c0036 ..> c0153: `foreman_launch() constructs FactoryError`
- c0036 ..> c0153: `read_definition() constructs FactoryError`
- c0036 ..> c0160: `_local_selection() calls nonblank()`
- c0036 ..> c0160: `_resolve_resource_path() calls nonblank()`
- c0036 ..> c0160: `_validate_agent() calls nonblank()`
- c0036 ..> c0160: `relative_path() calls nonblank()`
- c0037 ..> c0003: `_protect_runtime() calls write()`
- c0037 ..> c0013: `_ensure_herdr_clis() calls absent()`
- c0037 ..> c0018: `_ensure_herdr_clis() constructs HarnessCliInstall`
- c0037 ..> c0029: `list_models() calls list_native_models()`
- c0037 ..> c0036: `selected_launch() calls foreman_launch()`
- c0037 ..> c0036: `uses_pi_profile() calls configured_workspace_harnesses()`
- c0037 ..> c0037: `_ensure_herdr_clis() calls _selected_role_harnesses()`
- c0037 ..> c0037: `_existing_pi_home() calls shared_profile()`
- c0037 ..> c0037: `_validate_claude_foreman_md() calls _read_guidance()`
- c0037 ..> c0037: `_validate_claude_foreman_plugin() calls _validate_claude_foreman_md()`
- c0037 ..> c0037: `_validate_herdr_foreman_files() calls _validate_claude_foreman_plugin()`
- c0037 ..> c0037: `_validate_herdr_role_catalogs() calls _validate_role_catalog()`
- c0037 ..> c0037: `_validate_role_catalog() calls list_models()`
- c0037 ..> c0037: `choose_shared_profile() calls require_pi_home()`
- c0037 ..> c0037: `choose_shared_profile() calls shared_profile()`
- c0037 ..> c0037: `list_models() calls _existing_pi_home()`
- c0037 ..> c0037: `list_models() calls require_pi_home()`
- c0037 ..> c0037: `list_models() calls shared_profile()`
- c0037 ..> c0037: `optional_shared_profile() calls shared_profile()`
- c0037 ..> c0037: `optional_shared_profile() calls uses_pi_profile()`
- c0037 ..> c0037: `prepare() calls _install_resources()`
- c0037 ..> c0037: `prepare() calls _protect_runtime()`
- c0037 ..> c0037: `prepare() calls save_profile_choice()`
- c0037 ..> c0037: `prepare() calls validate_guidance()`
- c0037 ..> c0037: `prepare_roles() calls _ensure_herdr_clis()`
- c0037 ..> c0037: `prepare_roles() calls _selected_role_harnesses()`
- c0037 ..> c0037: `prepare_roles() calls _validate_herdr_role_catalogs()`
- c0037 ..> c0037: `prepare_roles() calls list_models()`
- c0037 ..> c0037: `prepare_roles() calls prepare()`
- c0037 ..> c0037: `prepare_roles() calls require_pi_home()`
- c0037 ..> c0037: `prepare_roles() calls shared_profile()`
- c0037 ..> c0037: `prepare_roles() calls uses_pi_profile()`
- c0037 ..> c0037: `prepare_roles() calls validate_worker_models()`
- c0037 ..> c0037: `record_completion() calls selected_launch()`
- c0037 ..> c0037: `selected_launch() calls _resolve_required_foreman_skills()`
- c0037 ..> c0037: `selected_launch() calls _validate_herdr_foreman_files()`
- c0037 ..> c0037: `selected_launch() calls validate_setup()`
- c0037 ..> c0037: `uses_shared_profile() calls uses_pi_profile()`
- c0037 ..> c0037: `validate_guidance() calls _read_guidance()`
- c0037 ..> c0037: `validate_setup() calls optional_shared_profile()`
- c0037 ..> c0037: `validate_setup() calls require_pi_home()`
- c0037 ..> c0037: `validate_setup() calls validate_bundled_resources()`
- c0037 ..> c0037: `validate_setup() calls validate_guidance()`
- c0037 ..> c0037: `validate_worker_models() calls list_models()`
- c0037 ..> c0038: `prepare_roles() calls validate_depth()`
- c0037 ..> c0038: `prepare_roles() constructs CoordinatorProfiles`
- c0037 ..> c0038: `validate_setup() calls validate_depth()`
- c0037 ..> c0038: `validate_setup() constructs CoordinatorProfiles`
- c0037 ..> c0040: `shared_profile() calls saved_pi_home()`
- c0037 ..> c0042: `_install_resources() calls bundled_files()`
- c0037 ..> c0044: `selected_launch() calls selected_skill_files()`
- c0037 ..> c0049: `type in _ensure_herdr_clis`
- c0037 ..> c0049: `type in _selected_role_harnesses`
- c0037 ..> c0049: `type in _validate_herdr_role_catalogs`
- c0037 ..> c0049: `type in prepare_roles`
- c0037 ..> c0049: `type in validate_worker_models`
- c0037 ..> c0074: `choose_shared_profile() calls confirm()`
- c0037 ..> c0078: `require_pi_home() calls quote()`
- c0037 ..> c0115: `validate_setup() calls missing_tools()`
- c0037 ..> c0129: `list_models() calls role_environment()`
- c0037 ..> c0134: `type in __init__`
- c0037 ..> c0134: `type in _validate_herdr_role_catalogs`
- c0037 ..> c0134: `type in _validate_role_catalog`
- c0037 ..> c0134: `type in list_models`
- c0037 ..> c0134: `type in prepare_roles`
- c0037 ..> c0134: `type in record_completion`
- c0037 ..> c0134: `type in selected_launch`
- c0037 ..> c0134: `type in validate_setup`
- c0037 ..> c0134: `type in validate_worker_models`
- c0037 ..> c0153: `_ensure_herdr_clis() constructs FactoryError`
- c0037 ..> c0153: `_install_resources() constructs FactoryError`
- c0037 ..> c0153: `_read_guidance() constructs FactoryError`
- c0037 ..> c0153: `_resolve_required_foreman_skills() constructs FactoryError`
- c0037 ..> c0153: `_validate_claude_foreman_md() constructs FactoryError`
- c0037 ..> c0153: `_validate_claude_foreman_plugin() constructs FactoryError`
- c0037 ..> c0153: `_validate_herdr_foreman_files() constructs FactoryError`
- c0037 ..> c0153: `_validate_role_catalog() constructs FactoryError`
- c0037 ..> c0153: `choose_shared_profile() constructs FactoryError`
- c0037 ..> c0153: `list_models() constructs FactoryError`
- c0037 ..> c0153: `prepare_roles() constructs FactoryError`
- c0037 ..> c0153: `prepare_setup_guidance() constructs FactoryError`
- c0037 ..> c0153: `require_pi_home() constructs FactoryError`
- c0037 ..> c0153: `selected_launch() constructs FactoryError`
- c0037 ..> c0153: `validate_bundled_resources() constructs FactoryError`
- c0037 ..> c0153: `validate_completion() constructs FactoryError`
- c0037 ..> c0153: `validate_guidance() constructs FactoryError`
- c0037 ..> c0153: `validate_setup() constructs FactoryError`
- c0037 ..> c0153: `validate_worker_models() constructs FactoryError`
- c0037 ..> c0154: `require_pi_home() calls executable_path()`
- c0037 ..> c0157: `_install_resources() calls write_new()`
- c0037 ..> c0157: `_protect_runtime() calls write_new()`
- c0037 ..> c0157: `_validate_claude_foreman_md() calls check_real_path()`
- c0037 ..> c0157: `_validate_claude_foreman_plugin() calls check_real_path()`
- c0037 ..> c0157: `_validate_herdr_foreman_files() calls check_real_path()`
- c0037 ..> c0157: `_validate_role_catalog() calls check_real_path()`
- c0037 ..> c0157: `begin_setup() calls remove_generated()`
- c0037 ..> c0157: `prepare() calls write_new()`
- c0037 ..> c0157: `prepare_setup_guidance() calls write_new()`
- c0037 ..> c0157: `record_completion() calls replace_generated_json()`
- c0037 ..> c0157: `save_profile_choice() calls write_json()`
- c0037 ..> c0157: `validate_bundled_resources() calls check_real_path()`
- c0037 ..> c0157: `validate_completion() calls read_generated_json()`
- c0037 ..> c0159: `list_models() calls run_owned()`
- c0038 ..> c0037: `prepare() calls prepare()`
- c0038 ..> c0038: `prepare() calls _prepare_foreman_resources()`
- c0038 ..> c0038: `prepare() calls _resolve_owner_and_research_choices()`
- c0038 ..> c0038: `prepare() calls _write_agent()`
- c0038 ..> c0038: `prepare() calls _write_foreman_memory()`
- c0038 ..> c0038: `prepare() calls _write_herdr_skills()`
- c0038 ..> c0038: `prepare() calls _write_role_templates()`
- c0038 ..> c0038: `prepare() calls validate_guidance()`
- c0038 ..> c0039: `_prepare_foreman_resources() calls role_resources()`
- c0038 ..> c0039: `_prepare_foreman_resources() calls selected_resources()`
- c0038 ..> c0039: `_resolve_owner_and_research_choices() calls _inherited_effort()`
- c0038 ..> c0039: `prepare() calls role_resources()`
- c0038 ..> c0045: `__init__() constructs WorkerProfiles`
- c0038 ..> c0153: `_write_foreman_memory() constructs FactoryError`
- c0038 ..> c0153: `_write_role_templates() constructs FactoryError`
- c0038 ..> c0153: `validate_depth() constructs FactoryError`
- c0038 ..> c0153: `validate_guidance() constructs FactoryError`
- c0038 ..> c0157: `_prepare_foreman_resources() calls check_real_path()`
- c0038 ..> c0157: `_prepare_foreman_resources() calls write_json()`
- c0038 ..> c0157: `_prepare_foreman_resources() calls write_new()`
- c0038 ..> c0157: `_write_agent() calls write_definition()`
- c0038 ..> c0157: `_write_foreman_memory() calls read_generated_json()`
- c0038 ..> c0157: `_write_foreman_memory() calls write_json()`
- c0038 ..> c0157: `_write_herdr_skills() calls write_new()`
- c0038 ..> c0157: `_write_role_templates() calls check_skill_file()`
- c0038 ..> c0157: `_write_role_templates() calls write_new()`
- c0038 ..> c0157: `prepare() calls write_new()`
- c0039 ..> c0039: `role_resources() calls selected_resources()`
- c0040 ..> c0153: `saved_pi_home() constructs FactoryError`
- c0040 ..> c0157: `saved_pi_home() calls read_generated_json()`
- c0042 ..> c0003: `apply_update() calls write()`
- c0042 ..> c0041: `plan_update() constructs ResourceUpdate`
- c0042 ..> c0041: `type in _back_up`
- c0042 ..> c0041: `type in apply_update`
- c0042 ..> c0041: `type in plan_update`
- c0042 ..> c0042: `apply_update() calls _back_up()`
- c0042 ..> c0042: `bundled_files() calls _digest()`
- c0042 ..> c0042: `plan_update() calls _digest()`
- c0042 ..> c0042: `plan_update() calls bundled_files()`
- c0042 ..> c0076: `bundled_files() calls read()`
- c0042 ..> c0153: `bundled_files() constructs FactoryError`
- c0042 ..> c0153: `plan_update() constructs FactoryError`
- c0042 ..> c0157: `plan_update() calls check_real_path()`
- c0043 ..> c0040: `unready() calls saved_pi_home()`
- c0043 ..> c0043: `unready() calls ready()`
- c0043 ..> c0154: `absent() calls executable_path()`
- c0043 ..> c0154: `unready() calls executable_path()`
- c0043 ..> c0155: `install() calls install_locks()`
- c0043 ..> c0155: `install() calls no_installer()`
- c0043 ..> c0155: `install() calls require_manager()`
- c0043 ..> c0155: `install() calls run_install()`
- c0043 ..> c0155: `ready() calls install_environment()`
- c0043 ..> c0155: `ready() calls sync_fingerprint()`
- c0043 ..> c0159: `ready() calls run_owned()`
- c0044 ..> c0002: `_add_skill_file() calls close()`
- c0044 ..> c0044: `_walk_skill_directory() calls _add_skill_file()`
- c0044 ..> c0044: `selected_skill_files() calls _add_skill_file()`
- c0044 ..> c0044: `selected_skill_files() calls _walk_skill_directory()`
- c0044 ..> c0153: `_add_skill_file() constructs FactoryError`
- c0044 ..> c0153: `_walk_skill_directory() constructs FactoryError`
- c0044 ..> c0153: `selected_skill_files() constructs FactoryError`
- c0045 ..> c0049: `type in prepare`
- c0045 ..> c0084: `prepare() calls update()`
- c0045 ..> c0157: `prepare() calls check_skill_file()`
- c0045 ..> c0157: `prepare() calls write_definition()`
- c0045 ..> c0157: `prepare() calls write_new()`
- c0046 ..> c0160: `__post_init__() calls positive_duration()`
- c0050 ..> c0047: `type in validate_compaction`
- c0050 ..> c0047: `validate_compaction() constructs CompactionSettings`
- c0050 ..> c0049: `type in _validate_foreman_memory`
- c0050 ..> c0049: `type in _validate_non_pi_owners`
- c0050 ..> c0049: `type in _validate_non_pi_research`
- c0050 ..> c0049: `type in _validate_single_worker`
- c0050 ..> c0049: `type in validate_initial_agents`
- c0050 ..> c0049: `type in validate_workers`
- c0050 ..> c0050: `_validate_non_pi_owners() calls _validate_foreman_memory()`
- c0050 ..> c0050: `_validate_non_pi_owners() calls _validate_native_selector()`
- c0050 ..> c0050: `_validate_non_pi_owners() calls _validate_non_pi_research()`
- c0050 ..> c0050: `_validate_non_pi_owners() calls _validate_role_effort()`
- c0050 ..> c0050: `_validate_non_pi_owners() calls validate_workers()`
- c0050 ..> c0050: `_validate_non_pi_research() calls _validate_native_selector()`
- c0050 ..> c0050: `_validate_non_pi_research() calls _validate_role_effort()`
- c0050 ..> c0050: `_validate_single_worker() calls _validate_native_selector()`
- c0050 ..> c0050: `_validate_single_worker() calls _validate_role_effort()`
- c0050 ..> c0050: `_validate_single_worker() calls validate_role_app()`
- c0050 ..> c0050: `validate_initial_agents() calls _validate_foreman_memory()`
- c0050 ..> c0050: `validate_initial_agents() calls _validate_non_pi_owners()`
- c0050 ..> c0050: `validate_initial_agents() calls validate_role_app()`
- c0050 ..> c0050: `validate_initial_agents() calls validate_workers()`
- c0050 ..> c0050: `validate_workers() calls _validate_single_worker()`
- c0050 ..> c0153: `_validate_foreman_memory() constructs FactoryError`
- c0050 ..> c0153: `_validate_native_selector() constructs FactoryError`
- c0050 ..> c0153: `_validate_non_pi_owners() constructs FactoryError`
- c0050 ..> c0153: `_validate_non_pi_research() constructs FactoryError`
- c0050 ..> c0153: `_validate_role_effort() constructs FactoryError`
- c0050 ..> c0153: `_validate_single_worker() constructs FactoryError`
- c0050 ..> c0153: `skill_paths() constructs FactoryError`
- c0050 ..> c0153: `validate_initial_agents() constructs FactoryError`
- c0050 ..> c0153: `validate_role_app() constructs FactoryError`
- c0050 ..> c0153: `validate_workers() constructs FactoryError`
- c0050 ..> c0160: `_validate_foreman_memory() calls nonblank()`
- c0050 ..> c0160: `_validate_native_selector() calls nonblank()`
- c0050 ..> c0160: `_validate_non_pi_owners() calls nonblank()`
- c0050 ..> c0160: `_validate_non_pi_research() calls nonblank()`
- c0050 ..> c0160: `_validate_single_worker() calls nonblank()`
- c0050 ..> c0160: `skill_paths() calls nonblank()`
- c0050 ..> c0160: `validate_initial_agents() calls nonblank()`
- c0050 ..> c0160: `validate_workers() calls nonblank()`
- c0051 ..> c0049: `type in prepare_roles`
- c0051 ..> c0134: `type in list_models`
- c0051 ..> c0134: `type in prepare_roles`
- c0051 ..> c0134: `type in record_completion`
- c0051 ..> c0134: `type in selected_launch`
- c0052 ..> c0048: `type in wait`
- c0054 ..> c0002: `_end() calls wait()`
- c0054 ..> c0002: `_pump() calls send()`
- c0054 ..> c0054: `_end() calls close()`
- c0054 ..> c0054: `_lost() calls _end()`
- c0054 ..> c0054: `_pump() calls _end()`
- c0054 ..> c0054: `_pump() calls _lost()`
- c0054 ..> c0054: `_pump() calls _read()`
- c0054 ..> c0054: `_send() calls _pump()`
- c0054 ..> c0054: `close() calls _end()`
- c0054 ..> c0054: `close() calls _read()`
- c0054 ..> c0054: `close() calls _send()`
- c0054 ..> c0054: `mark() calls _send()`
- c0054 ..> c0054: `online() calls _send()`
- c0054 ..> c0054: `post() calls _send()`
- c0054 ..> c0054: `receive() calls _pump()`
- c0054 ..> c0054: `start() calls _send()`
- c0054 ..> c0054: `start() calls close()`
- c0054 --> c0058: `field inbox`
- c0054 ..> c0058: `_read() constructs ChatMessage`
- c0054 ..> c0058: `type in receive`
- c0054 ..> c0059: `type in mark`
- c0054 ..> c0060: `type in __init__`
- c0054 ..> c0072: `_end() calls warn()`
- c0054 ..> c0072: `_lost() calls warn()`
- c0054 ..> c0072: `_pump() calls warn()`
- c0054 ..> c0072: `_read() calls warn()`
- c0054 ..> c0072: `start() calls warn()`
- c0054 ..> c0152: `start() calls find_secret()`
- c0055 ..> c0002: `__init__() calls __init__()`
- c0055 ..> c0002: `connect() calls close()`
- c0055 ..> c0002: `connect() calls start()`
- c0055 ..> c0002: `post() calls wait()`
- c0055 ..> c0002: `run() calls close()`
- c0055 ..> c0002: `run() calls wait()`
- c0055 ..> c0002: `send() calls send()`
- c0055 ..> c0003: `tell() calls write()`
- c0055 ..> c0055: `connect() calls problem()`
- c0055 ..> c0055: `connected() calls tell()`
- c0055 ..> c0055: `count_missed() calls addressed()`
- c0055 ..> c0055: `count_missed() calls problem()`
- c0055 ..> c0055: `count_missed() calls send()`
- c0055 ..> c0055: `listen() calls problem()`
- c0055 ..> c0055: `listen() calls stop()`
- c0055 ..> c0055: `post() calls count_missed()`
- c0055 ..> c0055: `post() calls problem()`
- c0055 ..> c0055: `problem() calls tell()`
- c0055 ..> c0055: `received() calls addressed()`
- c0055 ..> c0055: `received() calls tell()`
- c0055 ..> c0055: `run() calls connect()`
- c0055 ..> c0055: `run() calls listen()`
- c0055 ..> c0055: `run() calls post()`
- c0055 ..> c0055: `run() calls stop()`
- c0055 ..> c0056: `connect() calls client_type()`
- c0055 ..> c0056: `connect() calls intents()`
- c0055 ..> c0056: `send() calls split_reply()`
- c0055 ..> c0094: `stop() calls clear()`
- c0055 ..> c0131: `run() calls create_task()`
- c0056 ..> c0002: `serve() calls close()`
- c0056 ..> c0003: `serve() calls write()`
- c0056 ..> c0055: `main() calls run()`
- c0056 ..> c0055: `serve() calls run()`
- c0056 ..> c0055: `serve() constructs Relay`
- c0056 ..> c0056: `main() calls serve()`
- c0057 ..> c0141: `how_to_reach() calls how_to_attach()`
- c0057 ..> c0141: `open() calls enter()`
- c0057 ..> c0149: `type in __init__`
- c0061 ..> c0060: `discord_from_mapping() constructs DiscordSettings`
- c0061 ..> c0060: `type in discord_from_mapping`
- c0061 ..> c0060: `type in secret_names`
- c0061 ..> c0153: `discord_from_mapping() constructs FactoryError`
- c0063 ..> c0058: `type in receive`
- c0063 ..> c0059: `type in mark`
- c0064 ..> c0007: `prepare_foreman_launch() calls factory_launcher()`
- c0064 ..> c0011: `build_owner() constructs AgentShellOwner`
- c0064 ..> c0011: `type in build_owner`
- c0064 ..> c0013: `build_tools() constructs AgentShellRuntimeInstall`
- c0064 ..> c0014: `build_watcher() constructs AgentShellTerminal`
- c0064 ..> c0018: `build_tools() constructs HarnessCliInstall`
- c0064 ..> c0019: `build_tools() calls required_harness_executables()`
- c0064 ..> c0028: `prepare_foreman_launch() calls herdr_role_launcher()`
- c0064 ..> c0030: `build_owner() constructs HerdrForemanOwner`
- c0064 ..> c0030: `type in build_owner`
- c0064 ..> c0035: `build_watcher() constructs HerdrForemanTerminal`
- c0064 ..> c0036: `build_tools() calls configured_workspace_harnesses()`
- c0064 ..> c0037: `build_team() constructs PiAgentTeam`
- c0064 ..> c0037: `build_watcher() calls managed_memory_notice()`
- c0064 ..> c0037: `prepare_foreman_launch() calls optional_shared_profile()`
- c0064 ..> c0037: `prepare_foreman_launch() calls selected_launch()`
- c0064 ..> c0037: `prepare_foreman_launch() calls validate_completion()`
- c0064 ..> c0037: `type in build_team`
- c0064 ..> c0043: `build_tools() constructs PiInstall`
- c0064 ..> c0054: `build_chat() constructs DiscordLink`
- c0064 ..> c0054: `type in build_chat`
- c0064 ..> c0057: `build_channel() constructs TerminalChannel`
- c0064 ..> c0057: `type in build_channel`
- c0064 ..> c0061: `build_team() calls secret_names()`
- c0064 ..> c0061: `prepare_foreman_launch() calls secret_names()`
- c0064 ..> c0064: `build_channel() calls build_host()`
- c0064 ..> c0064: `build_host() calls select_runtime()`
- c0064 ..> c0064: `build_initialiser() calls build_team()`
- c0064 ..> c0064: `build_owner() calls build_host()`
- c0064 ..> c0064: `build_owner() calls select_runtime()`
- c0064 ..> c0064: `build_start_foreman() calls build_channel()`
- c0064 ..> c0064: `build_start_foreman() calls build_owner()`
- c0064 ..> c0064: `build_start_foreman() calls loaded_runtime()`
- c0064 ..> c0064: `build_team() calls build_tools()`
- c0064 ..> c0064: `build_team() calls select_runtime()`
- c0064 ..> c0064: `build_tools() calls select_runtime()`
- c0064 ..> c0064: `build_watch_status() calls build_owner()`
- c0064 ..> c0064: `build_watch_status() calls build_team()`
- c0064 ..> c0064: `build_watch_status() calls loaded_runtime()`
- c0064 ..> c0064: `build_watcher() calls build_channel()`
- c0064 ..> c0064: `build_watcher() calls build_chat()`
- c0064 ..> c0064: `build_watcher() calls build_host()`
- c0064 ..> c0064: `build_watcher() calls prepare_foreman_launch()`
- c0064 ..> c0064: `build_watcher() calls select_runtime()`
- c0064 ..> c0064: `build_watcher() calls select_ticketing()`
- c0064 ..> c0064: `loaded_runtime() calls select_runtime()`
- c0064 ..> c0064: `prepare_foreman_launch() calls build_team()`
- c0064 ..> c0064: `prepare_foreman_launch() calls select_runtime()`
- c0064 ..> c0065: `build_initialiser() constructs DeadlinePolicy`
- c0064 ..> c0065: `build_owner() constructs DeadlinePolicy`
- c0064 ..> c0065: `build_start_foreman() constructs DeadlinePolicy`
- c0064 ..> c0065: `build_watch_status() constructs DeadlinePolicy`
- c0064 ..> c0065: `build_watcher() constructs DeadlinePolicy`
- c0064 ..> c0065: `type in build_initialiser`
- c0064 ..> c0065: `type in build_owner`
- c0064 ..> c0065: `type in build_start_foreman`
- c0064 ..> c0065: `type in build_watch_status`
- c0064 ..> c0065: `type in build_watcher`
- c0064 ..> c0072: `build_watcher() calls warn()`
- c0064 ..> c0074: `build_watcher() constructs FileCleanupReceipts`
- c0064 ..> c0077: `build_initialiser() constructs TomlConfigurationStore`
- c0064 ..> c0077: `build_watch_status() constructs TomlConfigurationStore`
- c0064 ..> c0079: `build_start_foreman() constructs WorkspaceWatchLease`
- c0064 ..> c0083: `build_watcher() constructs ObservedTerminal`
- c0064 ..> c0086: `type in build_chat`
- c0064 ..> c0086: `type in build_watcher`
- c0064 ..> c0086: `type in prepare_foreman_launch`
- c0064 ..> c0086: `type in select_ticketing`
- c0064 ..> c0107: `build_watcher() constructs CleanupCompleted`
- c0064 ..> c0114: `build_initialiser() constructs InitialiseFactory`
- c0064 ..> c0114: `type in build_initialiser`
- c0064 ..> c0115: `build_team() calls missing_tools()`
- c0064 ..> c0116: `build_watcher() constructs ScaffoldIssue`
- c0064 ..> c0118: `build_start_foreman() constructs StartForeman`
- c0064 ..> c0118: `type in build_start_foreman`
- c0064 ..> c0120: `build_watcher() constructs WatchFactory`
- c0064 ..> c0120: `type in build_watcher`
- c0064 ..> c0123: `build_watch_status() constructs WatchStatus`
- c0064 ..> c0123: `type in build_watch_status`
- c0064 ..> c0124: `build_initialiser() constructs GitHubForge`
- c0064 ..> c0124: `build_watcher() constructs GitHubForge`
- c0064 ..> c0129: `prepare_foreman_launch() calls role_environment()`
- c0064 ..> c0130: `build_tools() constructs ForgetfulInstall`
- c0064 ..> c0131: `build_watcher() constructs ForgetfulPlanStore`
- c0064 ..> c0133: `build_initialiser() constructs ForgetfulSetup`
- c0064 ..> c0134: `type in build_tools`
- c0064 ..> c0141: `build_host() constructs HerdrHost`
- c0064 ..> c0147: `type in build_channel`
- c0064 ..> c0147: `type in build_host`
- c0064 ..> c0147: `type in build_initialiser`
- c0064 ..> c0147: `type in build_owner`
- c0064 ..> c0147: `type in build_start_foreman`
- c0064 ..> c0147: `type in build_team`
- c0064 ..> c0147: `type in build_tools`
- c0064 ..> c0147: `type in build_watch_status`
- c0064 ..> c0147: `type in loaded_runtime`
- c0064 ..> c0147: `type in select_runtime`
- c0064 ..> c0148: `loaded_runtime() calls runtime_from_mapping()`
- c0064 ..> c0149: `type in build_host`
- c0064 ..> c0153: `build_watcher() constructs FactoryError`
- c0064 ..> c0153: `loaded_runtime() constructs FactoryError`
- c0064 ..> c0153: `prepare_foreman_launch() constructs FactoryError`
- c0064 ..> c0153: `select_runtime() constructs FactoryError`
- c0064 ..> c0153: `select_ticketing() constructs FactoryError`
- c0064 ..> c0163: `build_initialiser() constructs GitHubTicketing`
- c0064 ..> c0163: `build_watcher() calls check_ready()`
- c0064 ..> c0163: `select_ticketing() calls validate_source()`
- c0064 ..> c0169: `type in select_ticketing`
- c0064 ..> c0170: `build_initialiser() constructs GitRepositories`
- c0064 ..> c0170: `build_watcher() constructs GitRepositories`
- c0064 ..> c0172: `build_watcher() constructs GitWorktrees`
- c0065 --> c0046: `field agentshell`
- c0065 ..> c0160: `__post_init__() calls positive_duration()`
- c0066 ..> c0002: `export_herdr_mod() calls close()`
- c0066 ..> c0003: `_write_atomic() calls flush()`
- c0066 ..> c0003: `_write_atomic() calls write()`
- c0066 ..> c0066: `export_herdr_mod() calls _ensure_safe_target_dir()`
- c0066 ..> c0066: `export_herdr_mod() calls _read_bundled_mod_files()`
- c0066 ..> c0066: `export_herdr_mod() calls _read_existing_file()`
- c0066 ..> c0066: `export_herdr_mod() calls _write_atomic()`
- c0066 ..> c0066: `main() calls _build_parser()`
- c0066 ..> c0066: `main() calls run_herdr_mod_command()`
- c0066 ..> c0066: `run_herdr_mod_command() calls export_herdr_mod()`
- c0066 ..> c0076: `_read_existing_file() calls read()`
- c0066 ..> c0153: `_ensure_safe_target_dir() constructs FactoryError`
- c0066 ..> c0153: `_read_bundled_mod_files() constructs FactoryError`
- c0066 ..> c0153: `_read_existing_file() constructs FactoryError`
- c0066 ..> c0153: `export_herdr_mod() constructs FactoryError`
- c0066 ..> c0156: `main() calls printable()`
- c0066 ..> c0157: `_ensure_safe_target_dir() calls check_real_path()`
- c0066 ..> c0157: `export_herdr_mod() calls check_real_path()`
- c0066 ..> c0158: `_read_bundled_mod_files() calls resource_root()`
- c0067 --> c0086: `field config`
- c0067 --> c0134: `field connection`
- c0068 ..> c0037: `ensure_pi_profile() calls choose_shared_profile()`
- c0068 ..> c0067: `type in ensure_harness`
- c0068 ..> c0067: `type in ensure_pi_prepared`
- c0068 ..> c0068: `ensure_harness() calls ensure_pi_prepared()`
- c0068 ..> c0068: `ensure_harness() calls record()`
- c0068 ..> c0068: `ensure_pi_prepared() calls ensure_pi_profile()`
- c0068 ..> c0069: `ensure_pi_prepared() calls _prepare_foreman()`
- c0068 ..> c0069: `ensure_pi_profile() calls _confirm_pi_home()`
- c0068 ..> c0114: `type in __init__`
- c0069 ..> c0002: `_watch_locked() calls close()`
- c0069 ..> c0002: `_watch_locked() constructs BorrowedForemanTerminal`
- c0069 ..> c0009: `_foreman() calls run()`
- c0069 ..> c0009: `_watch_locked() calls run()`
- c0069 ..> c0011: `_watch_status() calls report()`
- c0069 ..> c0012: `_change_managed_watch() calls request()`
- c0069 ..> c0012: `_finish_existing_setup() calls read_state()`
- c0069 ..> c0012: `_initialise() calls request()`
- c0069 ..> c0012: `_initialise_locked() calls read_state()`
- c0069 ..> c0012: `_launch_setup_foreman() calls start_owner()`
- c0069 ..> c0012: `_offer_factory_launch() calls read_state()`
- c0069 ..> c0012: `_watch_locked() calls read_state()`
- c0069 ..> c0013: `_discover_worker_models() calls absent()`
- c0069 ..> c0018: `_discover_worker_models() constructs HarnessCliInstall`
- c0069 ..> c0032: `_launch_setup_foreman() calls start_herdr_owner()`
- c0069 ..> c0037: `_complete_setup() calls managed_memory_notice()`
- c0069 ..> c0037: `_complete_setup() calls record_completion()`
- c0069 ..> c0037: `_discover_worker_models() calls list_models()`
- c0069 ..> c0037: `_finish_existing_setup() calls choose_shared_profile()`
- c0069 ..> c0037: `_finish_existing_setup() calls save_profile_choice()`
- c0069 ..> c0037: `_finish_existing_setup() calls selected_launch()`
- c0069 ..> c0037: `_finish_existing_setup() calls uses_shared_profile()`
- c0069 ..> c0037: `_launch_setup_foreman() calls prepare_setup_guidance()`
- c0069 ..> c0037: `_select_model() calls list_models()`
- c0069 ..> c0037: `_start_initial_setup() calls begin_setup()`
- c0069 ..> c0037: `_validate_initial_model() calls prepare_roles()`
- c0069 ..> c0049: `_configure_new_factory() constructs InitialAgentChoices`
- c0069 ..> c0049: `type in _choices_harnesses`
- c0069 ..> c0049: `type in _configure_new_factory`
- c0069 ..> c0049: `type in _foreman_memory_choices`
- c0069 ..> c0049: `type in _owner_choices`
- c0069 ..> c0049: `type in _prompt_coordinator_choices`
- c0069 ..> c0049: `type in _prompt_herdr_coordinators`
- c0069 ..> c0049: `type in _prompt_herdr_owner`
- c0069 ..> c0049: `type in _prompt_herdr_research`
- c0069 ..> c0049: `type in _research_choices`
- c0069 ..> c0049: `type in _validate_initial_model`
- c0069 ..> c0049: `type in _worker_choices`
- c0069 ..> c0050: `_start_initial_setup() calls validate_initial_agents()`
- c0069 ..> c0064: `_foreman() calls build_start_foreman()`
- c0069 ..> c0064: `_initialise() calls build_channel()`
- c0069 ..> c0064: `_initialise() calls loaded_runtime()`
- c0069 ..> c0064: `_initialise_locked() calls build_initialiser()`
- c0069 ..> c0064: `_launch_setup_foreman() calls build_host()`
- c0069 ..> c0064: `_launch_setup_foreman() calls prepare_foreman_launch()`
- c0069 ..> c0064: `_watch_locked() calls build_watcher()`
- c0069 ..> c0064: `_watch_status() calls build_watch_status()`
- c0069 ..> c0065: `main() constructs DeadlinePolicy`
- c0069 ..> c0065: `type in _finalize_initial_setup`
- c0069 ..> c0065: `type in _finish_existing_setup`
- c0069 ..> c0065: `type in _foreman`
- c0069 ..> c0065: `type in _initialise`
- c0069 ..> c0065: `type in _initialise_locked`
- c0069 ..> c0065: `type in _start_initial_setup`
- c0069 ..> c0065: `type in _watch`
- c0069 ..> c0065: `type in _watch_locked`
- c0069 ..> c0065: `type in _watch_status`
- c0069 ..> c0065: `type in main`
- c0069 ..> c0066: `main() calls run_herdr_mod_command()`
- c0069 ..> c0067: `_start_initial_setup() constructs _InitialSetupState`
- c0069 ..> c0067: `type in _discover_worker_models`
- c0069 ..> c0067: `type in _validate_initial_model`
- c0069 ..> c0068: `_discover_worker_models() calls ensure_harness()`
- c0069 ..> c0068: `_start_initial_setup() calls ensure_harness()`
- c0069 ..> c0068: `_start_initial_setup() calls ensure_pi_prepared()`
- c0069 ..> c0068: `_start_initial_setup() calls ensure_pi_profile()`
- c0069 ..> c0068: `_start_initial_setup() calls record()`
- c0069 ..> c0068: `_start_initial_setup() constructs _PiSetupTracker`
- c0069 ..> c0069: `_choose_initial_foreman_harness() calls _select_numbered()`
- c0069 ..> c0069: `_complete_setup() calls _managed_rest_mapping_available()`
- c0069 ..> c0069: `_configure_new_factory() calls _confirm_discovered_repositories()`
- c0069 ..> c0069: `_configure_new_factory() calls _foreman_model_cwd()`
- c0069 ..> c0069: `_configure_new_factory() calls _prepare_foreman()`
- c0069 ..> c0069: `_configure_new_factory() calls _select_foreman_effort()`
- c0069 ..> c0069: `_configure_new_factory() calls _select_model()`
- c0069 ..> c0069: `_confirm_discovered_repositories() calls select_repositories()`
- c0069 ..> c0069: `_connection() calls _check_existing_connection()`
- c0069 ..> c0069: `_discover_worker_models() calls _prepare_foreman()`
- c0069 ..> c0069: `_finalize_initial_setup() calls _complete_setup()`
- c0069 ..> c0069: `_finalize_initial_setup() calls _launch_setup_foreman()`
- c0069 ..> c0069: `_finish_existing_setup() calls _complete_setup()`
- c0069 ..> c0069: `_finish_existing_setup() calls _confirm_pi_home()`
- c0069 ..> c0069: `_finish_existing_setup() calls _connection()`
- c0069 ..> c0069: `_finish_existing_setup() calls _launch_setup_foreman()`
- c0069 ..> c0069: `_foreman_memory_choices() calls _prompt_foreman_memory_enabled()`
- c0069 ..> c0069: `_foreman_memory_choices() calls _select_numbered()`
- c0069 ..> c0069: `_foreman_memory_choices() calls _validate_server_memory_target()`
- c0069 ..> c0069: `_initialise() calls _initialise_locked()`
- c0069 ..> c0069: `_initialise() calls _offer_factory_launch()`
- c0069 ..> c0069: `_initialise_locked() calls _finish_existing_setup()`
- c0069 ..> c0069: `_initialise_locked() calls _selected_runtime()`
- c0069 ..> c0069: `_initialise_locked() calls _start_initial_setup()`
- c0069 ..> c0069: `_initialise_locked() calls _validate_setup_owner()`
- c0069 ..> c0069: `_prompt_coordinator_choices() calls _prompt_herdr_coordinators()`
- c0069 ..> c0069: `_prompt_coordinator_choices() calls _select_numbered()`
- c0069 ..> c0069: `_prompt_foreman_memory_enabled() calls _select_numbered()`
- c0069 ..> c0069: `_prompt_herdr_coordinators() calls _prompt_herdr_owner()`
- c0069 ..> c0069: `_prompt_herdr_coordinators() calls _prompt_herdr_research()`
- c0069 ..> c0069: `_prompt_herdr_owner() calls _select_numbered()`
- c0069 ..> c0069: `_prompt_herdr_owner() calls _select_role_effort()`
- c0069 ..> c0069: `_prompt_herdr_research() calls _select_numbered()`
- c0069 ..> c0069: `_prompt_herdr_research() calls _select_role_effort()`
- c0069 ..> c0069: `_prompt_worker() calls _select_numbered()`
- c0069 ..> c0069: `_prompt_workers() calls _prompt_worker()`
- c0069 ..> c0069: `_select_foreman_effort() calls _select_role_effort()`
- c0069 ..> c0069: `_select_model() calls _print_models()`
- c0069 ..> c0069: `_select_model() calls _select_numbered()`
- c0069 ..> c0069: `_select_project() calls _listed_project_id()`
- c0069 ..> c0069: `_select_role_effort() calls _select_numbered()`
- c0069 ..> c0069: `_select_setup_route() calls _select_numbered()`
- c0069 ..> c0069: `_start_initial_setup() calls _choices_harnesses()`
- c0069 ..> c0069: `_start_initial_setup() calls _choose_initial_foreman_harness()`
- c0069 ..> c0069: `_start_initial_setup() calls _configure_new_factory()`
- c0069 ..> c0069: `_start_initial_setup() calls _connection()`
- c0069 ..> c0069: `_start_initial_setup() calls _finalize_initial_setup()`
- c0069 ..> c0069: `_start_initial_setup() calls _foreman_memory_choices()`
- c0069 ..> c0069: `_start_initial_setup() calls _owner_choices()`
- c0069 ..> c0069: `_start_initial_setup() calls _research_choices()`
- c0069 ..> c0069: `_start_initial_setup() calls _validate_runtime_harness_flags()`
- c0069 ..> c0069: `_start_initial_setup() calls _worker_choices()`
- c0069 ..> c0069: `_validate_initial_model() calls _foreman_model_cwd()`
- c0069 ..> c0069: `_validate_initial_model() calls _prepare_foreman()`
- c0069 ..> c0069: `_validate_initial_model() calls _select_model()`
- c0069 ..> c0069: `_validate_initial_model() calls _select_project()`
- c0069 ..> c0069: `_validate_server_memory_target() calls _managed_rest_mapping_available()`
- c0069 ..> c0069: `_watch() calls _change_managed_watch()`
- c0069 ..> c0069: `_watch() calls _watch_locked()`
- c0069 ..> c0069: `_watch() calls _watch_status()`
- c0069 ..> c0069: `_watch_locked() calls _choose_existing()`
- c0069 ..> c0069: `_worker_choices() calls _prompt_coordinator_choices()`
- c0069 ..> c0069: `_worker_choices() calls _prompt_workers()`
- c0069 ..> c0069: `_worker_choices() calls _select_setup_route()`
- c0069 ..> c0069: `_worker_choices() calls _worker_arguments()`
- c0069 ..> c0069: `main() calls _foreman()`
- c0069 ..> c0069: `main() calls _initialise()`
- c0069 ..> c0069: `main() calls _parse_arguments()`
- c0069 ..> c0069: `main() calls _watch()`
- c0069 ..> c0070: `_select_numbered() calls parse_numbered_selection()`
- c0069 ..> c0071: `main() calls update_resources()`
- c0069 ..> c0072: `_watch_locked() calls stopped()`
- c0069 ..> c0072: `_watch_locked() calls warn()`
- c0069 ..> c0072: `_watch_locked() constructs WatchOutput`
- c0069 ..> c0073: `_watch_locked() calls load_configuration()`
- c0069 ..> c0074: `_initialise_locked() calls load()`
- c0069 ..> c0076: `_finalize_initial_setup() constructs MarkdownAgreement`
- c0069 ..> c0076: `_finish_existing_setup() constructs MarkdownAgreement`
- c0069 ..> c0077: `_initialise_locked() constructs TomlConfigurationStore`
- c0069 ..> c0078: `_initialise() calls quote()`
- c0069 ..> c0078: `_launch_setup_foreman() calls quote()`
- c0069 ..> c0078: `_select_model() calls quote()`
- c0069 ..> c0078: `_validate_setup_owner() calls quote()`
- c0069 ..> c0078: `_watch_locked() calls quote()`
- c0069 ..> c0079: `_initialise() calls hold()`
- c0069 ..> c0079: `_initialise() constructs WorkspaceWatchLease`
- c0069 ..> c0079: `_watch() calls hold()`
- c0069 ..> c0079: `_watch() constructs WorkspaceWatchLease`
- c0069 ..> c0084: `_prompt_workers() calls update()`
- c0069 ..> c0085: `_watch_locked() calls observe_plain_watch()`
- c0069 ..> c0086: `type in _complete_setup`
- c0069 ..> c0086: `type in _configure_new_factory`
- c0069 ..> c0086: `type in _finalize_initial_setup`
- c0069 ..> c0086: `type in _finish_existing_setup`
- c0069 ..> c0086: `type in _validate_initial_model`
- c0069 ..> c0087: `_connection() calls validate()`
- c0069 ..> c0112: `_finalize_initial_setup() calls agree_definition_of_done()`
- c0069 ..> c0112: `_finish_existing_setup() calls agree_definition_of_done()`
- c0069 ..> c0114: `_complete_setup() calls check_foreman()`
- c0069 ..> c0114: `_configure_new_factory() calls configure()`
- c0069 ..> c0114: `_confirm_discovered_repositories() calls inspect()`
- c0069 ..> c0114: `_finish_existing_setup() calls initialise()`
- c0069 ..> c0114: `_initialise_locked() calls load_existing()`
- c0069 ..> c0114: `_launch_setup_foreman() calls check_foreman()`
- c0069 ..> c0114: `_prepare_foreman() calls prepare_foreman()`
- c0069 ..> c0114: `_start_initial_setup() calls initialise()`
- c0069 ..> c0114: `select_repositories() calls discover()`
- c0069 ..> c0114: `type in _complete_setup`
- c0069 ..> c0114: `type in _configure_new_factory`
- c0069 ..> c0114: `type in _confirm_discovered_repositories`
- c0069 ..> c0114: `type in _discover_worker_models`
- c0069 ..> c0114: `type in _finalize_initial_setup`
- c0069 ..> c0114: `type in _finish_existing_setup`
- c0069 ..> c0114: `type in _select_project`
- c0069 ..> c0114: `type in _start_initial_setup`
- c0069 ..> c0114: `type in _validate_initial_model`
- c0069 ..> c0114: `type in select_repositories`
- c0069 ..> c0127: `_complete_setup() calls uses_browser_login()`
- c0069 ..> c0128: `_select_project() calls create_project()`
- c0069 ..> c0128: `_select_project() calls projects()`
- c0069 ..> c0134: `_connection() constructs ForgetfulConnection`
- c0069 ..> c0134: `type in _check_existing_connection`
- c0069 ..> c0134: `type in _configure_new_factory`
- c0069 ..> c0134: `type in _connection`
- c0069 ..> c0134: `type in _foreman_memory_choices`
- c0069 ..> c0134: `type in _managed_rest_mapping_available`
- c0069 ..> c0134: `type in _select_project`
- c0069 ..> c0134: `type in _validate_server_memory_target`
- c0069 ..> c0141: `_launch_setup_foreman() calls spec()`
- c0069 ..> c0147: `_selected_runtime() constructs RuntimeSettings`
- c0069 ..> c0147: `type in _configure_new_factory`
- c0069 ..> c0147: `type in _selected_runtime`
- c0069 ..> c0147: `type in _start_initial_setup`
- c0069 ..> c0153: `_change_managed_watch() constructs FactoryError`
- c0069 ..> c0153: `_check_existing_connection() constructs FactoryError`
- c0069 ..> c0153: `_choose_existing() constructs FactoryError`
- c0069 ..> c0153: `_confirm_discovered_repositories() constructs FactoryError`
- c0069 ..> c0153: `_discover_worker_models() constructs FactoryError`
- c0069 ..> c0153: `_finish_existing_setup() constructs FactoryError`
- c0069 ..> c0153: `_foreman_memory_choices() constructs FactoryError`
- c0069 ..> c0153: `_initialise() constructs FactoryError`
- c0069 ..> c0153: `_initialise_locked() constructs FactoryError`
- c0069 ..> c0153: `_install_missing() constructs FactoryError`
- c0069 ..> c0153: `_listed_project_id() constructs FactoryError`
- c0069 ..> c0153: `_prompt_coordinator_choices() constructs FactoryError`
- c0069 ..> c0153: `_prompt_herdr_owner() constructs FactoryError`
- c0069 ..> c0153: `_prompt_herdr_research() constructs FactoryError`
- c0069 ..> c0153: `_prompt_worker() constructs FactoryError`
- c0069 ..> c0153: `_select_model() constructs FactoryError`
- c0069 ..> c0153: `_select_project() constructs FactoryError`
- c0069 ..> c0153: `_select_role_effort() constructs FactoryError`
- c0069 ..> c0153: `_validate_runtime_harness_flags() constructs FactoryError`
- c0069 ..> c0153: `_validate_server_memory_target() constructs FactoryError`
- c0069 ..> c0153: `_validate_setup_owner() constructs FactoryError`
- c0069 ..> c0153: `_watch() constructs FactoryError`
- c0069 ..> c0153: `_watch_locked() constructs FactoryError`
- c0069 ..> c0153: `_worker_choices() constructs FactoryError`
- c0069 ..> c0153: `main() constructs FactoryError`
- c0069 ..> c0153: `select_repositories() constructs FactoryError`
- c0069 ..> c0156: `_print_models() calls printable()`
- c0069 ..> c0156: `_select_numbered() calls printable()`
- c0069 ..> c0156: `_select_project() calls printable()`
- c0069 ..> c0156: `main() calls printable()`
- c0069 ..> c0157: `_discover_worker_models() calls check_real_path()`
- c0069 ..> c0157: `_foreman_model_cwd() calls check_real_path()`
- c0069 ..> c0162: `_watch_locked() calls watch_stop_scope()`
- c0070 ..> c0153: `parse_numbered_selection() constructs FactoryError`
- c0071 ..> c0006: `_refresh_role_runtime() calls ready()`
- c0071 ..> c0012: `update_resources() calls read_state()`
- c0071 ..> c0013: `_refresh_role_runtime() calls install()`
- c0071 ..> c0013: `_refresh_role_runtime() constructs AgentShellRuntimeInstall`
- c0071 ..> c0028: `_refresh_role_runtime() calls herdr_role_launcher()`
- c0071 ..> c0037: `update_resources() calls validate_bundled_resources()`
- c0071 ..> c0042: `update_resources() calls apply_update()`
- c0071 ..> c0042: `update_resources() calls plan_update()`
- c0071 ..> c0064: `update_resources() calls build_team()`
- c0071 ..> c0064: `update_resources() calls loaded_runtime()`
- c0071 ..> c0064: `update_resources() calls select_runtime()`
- c0071 ..> c0065: `type in update_resources`
- c0071 ..> c0071: `update_resources() calls _refresh_role_runtime()`
- c0071 ..> c0071: `update_resources() calls _report()`
- c0071 ..> c0079: `update_resources() calls hold()`
- c0071 ..> c0079: `update_resources() constructs WorkspaceWatchLease`
- c0071 ..> c0153: `_refresh_role_runtime() constructs FactoryError`
- c0071 ..> c0153: `_report() constructs FactoryError`
- c0071 ..> c0153: `update_resources() constructs FactoryError`
- c0072 ..> c0002: `close() calls close()`
- c0072 ..> c0003: `_log() calls write()`
- c0072 ..> c0072: `__init__() calls warn()`
- c0072 ..> c0072: `_log() calls close()`
- c0072 ..> c0072: `_log() calls warn()`
- c0072 ..> c0072: `close() calls warn()`
- c0072 ..> c0072: `complain() calls _log()`
- c0072 ..> c0072: `pi() calls _log()`
- c0072 ..> c0072: `say() calls _log()`
- c0072 ..> c0072: `stopped() calls _log()`
- c0072 ..> c0072: `warn() calls _log()`
- c0072 --> c0080: `field log`
- c0072 ..> c0080: `__init__() constructs WatchLog`
- c0072 ..> c0080: `complain() calls error()`
- c0072 ..> c0080: `pi() calls warning()`
- c0072 ..> c0080: `say() calls info()`
- c0072 ..> c0080: `stopped() calls error()`
- c0072 ..> c0080: `stopped() calls info()`
- c0072 ..> c0080: `type in _log`
- c0072 ..> c0080: `warn() calls warning()`
- c0072 ..> c0156: `complain() calls printable()`
- c0072 ..> c0156: `warn() calls printable()`
- c0073 ..> c0074: `load_configuration() calls load()`
- c0073 ..> c0077: `load_configuration() constructs TomlConfigurationStore`
- c0073 ..> c0086: `type in load_configuration`
- c0073 ..> c0153: `load_configuration() constructs FactoryError`
- c0074 ..> c0002: `_load() calls close()`
- c0074 ..> c0074: `confirm() calls _save()`
- c0074 ..> c0074: `confirm() calls load()`
- c0074 ..> c0074: `confirm_plans() calls _save()`
- c0074 ..> c0074: `confirm_plans() calls load()`
- c0074 ..> c0074: `load() calls _load()`
- c0074 ..> c0075: `_load() calls _rows()`
- c0074 ..> c0075: `_save() calls _sorted()`
- c0074 ..> c0076: `_load() calls read()`
- c0074 ..> c0097: `type in confirm_plans`
- c0074 ..> c0099: `type in confirm`
- c0074 ..> c0101: `_load() constructs FinishedCleanup`
- c0074 ..> c0101: `type in _load`
- c0074 ..> c0101: `type in load`
- c0074 ..> c0153: `_save() constructs FactoryError`
- c0074 ..> c0153: `load() constructs FactoryError`
- c0074 ..> c0157: `_load() calls check_real_path()`
- c0074 ..> c0157: `_save() calls replace_generated_json()`
- c0074 ..> c0162: `_save() calls check_watch_stop()`
- c0074 ..> c0162: `confirm() calls check_watch_stop()`
- c0074 ..> c0162: `confirm_plans() calls check_watch_stop()`
- c0075 ..> c0075: `_rows() calls _identity()`
- c0076 ..> c0157: `found() calls check_skill_file()`
- c0076 ..> c0157: `write() calls write_new()`
- c0077 ..> c0002: `load() calls close()`
- c0077 ..> c0002: `save() calls close()`
- c0077 ..> c0003: `save() calls flush()`
- c0077 ..> c0003: `save() calls write()`
- c0077 ..> c0074: `load() calls load()`
- c0077 ..> c0078: `save() calls _render_toml_lines()`
- c0077 ..> c0086: `type in load`
- c0077 ..> c0086: `type in save`
- c0077 ..> c0087: `load() calls from_mapping()`
- c0077 ..> c0153: `load() constructs FactoryError`
- c0077 ..> c0153: `save() constructs FactoryError`
- c0078 ..> c0078: `_append_optional_sections() calls _append_runtime_section()`
- c0078 ..> c0078: `_append_optional_sections() calls quote()`
- c0078 ..> c0078: `_append_runtime_section() calls quote()`
- c0078 ..> c0078: `_render_toml_lines() calls _append_optional_sections()`
- c0078 ..> c0078: `_render_toml_lines() calls quote()`
- c0078 ..> c0086: `type in _append_optional_sections`
- c0078 ..> c0086: `type in _render_toml_lines`
- c0079 ..> c0002: `_hold_directory() calls close()`
- c0079 ..> c0079: `hold() calls _hold_directory()`
- c0079 ..> c0153: `_hold_directory() constructs FactoryError`
- c0080 ..> c0002: `close() calls close()`
- c0080 ..> c0080: `error() calls _write()`
- c0080 ..> c0080: `info() calls _write()`
- c0080 ..> c0080: `warning() calls _write()`
- c0080 ..> c0081: `__init__() constructs _Handler`
- c0080 ..> c0082: `__init__() constructs _PrintableFormatter`
- c0080 ..> c0085: `__init__() calls private_watch_directory()`
- c0082 ..> c0156: `format() calls printable()`
- c0083 ..> c0002: `close() calls close()`
- c0083 ..> c0002: `send() calls send()`
- c0083 ..> c0002: `start() calls start()`
- c0083 ..> c0002: `startup_hint() calls startup_hint()`
- c0083 ..> c0002: `wait() calls wait()`
- c0083 ..> c0048: `type in wait`
- c0083 ..> c0050: `__init__() calls unknown_status()`
- c0083 ..> c0052: `type in __init__`
- c0083 ..> c0084: `close() calls update()`
- c0083 ..> c0084: `start() calls update()`
- c0083 ..> c0084: `type in __init__`
- c0084 ..> c0055: `__enter__() calls listen()`
- c0084 ..> c0083: `__enter__() calls start()`
- c0084 ..> c0083: `_close_resources() calls close()`
- c0084 ..> c0084: `__enter__() calls _close_resources()`
- c0084 ..> c0084: `__enter__() calls snapshot()`
- c0084 ..> c0084: `__enter__() calls update()`
- c0084 ..> c0084: `__exit__() calls _close_resources()`
- c0084 ..> c0084: `__exit__() calls _publish_history()`
- c0084 ..> c0084: `__exit__() calls snapshot()`
- c0084 ..> c0084: `__exit__() calls update()`
- c0084 ..> c0084: `_serve() calls snapshot()`
- c0084 ..> c0084: `update() calls _publish_history()`
- c0084 ..> c0085: `__enter__() calls _discovery_path()`
- c0084 ..> c0085: `__enter__() calls _endpoint()`
- c0084 ..> c0085: `__enter__() calls private_watch_directory()`
- c0084 ..> c0085: `_publish_history() calls _discovery_path()`
- c0084 ..> c0085: `_publish_history() calls _read_discovery()`
- c0084 ..> c0085: `_serve() calls _frame()`
- c0084 ..> c0085: `_serve() calls _peer()`
- c0084 ..> c0157: `__enter__() calls replace_generated_json()`
- c0084 ..> c0157: `_publish_history() calls replace_generated_json()`
- c0085 ..> c0050: `plain_watch_status() calls unknown_status()`
- c0085 ..> c0055: `plain_watch_status() calls connect()`
- c0085 ..> c0076: `_read_discovery() calls read()`
- c0085 ..> c0084: `observe_plain_watch() calls __enter__()`
- c0085 ..> c0084: `observe_plain_watch() calls __exit__()`
- c0085 ..> c0084: `observe_plain_watch() constructs PlainWatchObservation`
- c0085 ..> c0084: `type in observe_plain_watch`
- c0085 ..> c0085: `_frame() calls _observation_json()`
- c0085 ..> c0085: `_read_discovery() calls _discovery_path()`
- c0085 ..> c0085: `_read_discovery() calls _observation_json()`
- c0085 ..> c0085: `plain_watch_status() calls _endpoint()`
- c0085 ..> c0085: `plain_watch_status() calls _frame()`
- c0085 ..> c0085: `plain_watch_status() calls _peer()`
- c0085 ..> c0085: `plain_watch_status() calls _read_discovery()`
- c0085 ..> c0085: `private_watch_directory() calls _discovery_path()`
- c0085 ..> c0153: `private_watch_directory() constructs FactoryError`
- c0085 ..> c0157: `_read_discovery() calls check_real_path()`
- c0085 ..> c0157: `private_watch_directory() calls check_real_path()`
- c0086 --> c0060: `field discord`
- c0086 --> c0088: `field repository`
- c0086 --> c0134: `field forgetful`
- c0086 --> c0147: `field runtime`
- c0087 ..> c0061: `from_mapping() calls discord_from_mapping()`
- c0087 ..> c0086: `from_mapping() constructs FactoryConfiguration`
- c0087 ..> c0086: `type in from_mapping`
- c0087 ..> c0086: `type in validate`
- c0087 ..> c0087: `from_mapping() calls validate()`
- c0087 ..> c0088: `from_mapping() constructs RepositoryReference`
- c0087 ..> c0134: `validate() calls validate()`
- c0087 ..> c0135: `from_mapping() calls connection_from_mapping()`
- c0087 ..> c0148: `from_mapping() calls runtime_from_mapping()`
- c0087 ..> c0153: `from_mapping() constructs FactoryError`
- c0087 ..> c0153: `validate() constructs FactoryError`
- c0087 ..> c0160: `unique_labels() calls nonblank()`
- c0087 ..> c0160: `validate() calls nonblank()`
- c0087 ..> c0168: `from_mapping() constructs TicketSource`
- c0088 --> c0168: `field work_source`
- c0089 --|> c0091: `inherits`
- c0090 --|> c0091: `inherits`
- c0091 --|> c0153: `inherits`
- c0092 --|> c0091: `inherits`
- c0093 --|> c0091: `inherits`
- c0094 ..> c0002: `__init__() calls __init__()`
- c0094 ..> c0002: `send() calls send()`
- c0094 ..> c0094: `send() calls note()`
- c0094 ..> c0095: `send() calls _cleanup_recovery()`
- c0094 ..> c0095: `send() calls _source_recovery()`
- c0094 ..> c0153: `type in note`
- c0094 ..> c0153: `type in send`
- c0098 ..> c0097: `type in confirm_plans`
- c0098 ..> c0099: `type in confirm`
- c0098 ..> c0101: `type in load`
- c0100 ..> c0086: `type in load`
- c0100 ..> c0086: `type in save`
- c0101 --> c0097: `field plans`
- c0101 --> c0099: `field sets`
- c0104 ..> c0048: `type in _post`
- c0104 ..> c0052: `type in __init__`
- c0104 ..> c0054: `_deliver() calls mark()`
- c0104 ..> c0054: `_exchange() calls receive()`
- c0104 ..> c0054: `_post() calls post()`
- c0104 ..> c0054: `online() calls online()`
- c0104 ..> c0058: `type in _deliver`
- c0104 ..> c0063: `type in __init__`
- c0104 ..> c0104: `_exchange() calls _post()`
- c0104 ..> c0104: `_exchange() calls use_terminal()`
- c0104 ..> c0104: `_run() calls _exchange()`
- c0104 ..> c0104: `_run() calls _fail()`
- c0104 ..> c0104: `use_terminal() calls _fail()`
- c0104 ..> c0104: `use_terminal() calls check()`
- c0104 ..> c0105: `_deliver() calls send()`
- c0104 ..> c0105: `_run() calls wait()`
- c0104 ..> c0105: `online() calls start()`
- c0104 ..> c0105: `stop() calls close()`
- c0104 ..> c0106: `stop() calls stop_reason()`
- c0105 ..> c0002: `close() calls close()`
- c0105 ..> c0002: `start() calls start()`
- c0105 ..> c0002: `startup_hint() calls startup_hint()`
- c0105 ..> c0002: `wait() calls wait()`
- c0105 ..> c0048: `type in wait`
- c0105 ..> c0104: `send() calls use_terminal()`
- c0105 ..> c0104: `type in __init__`
- c0105 ..> c0104: `wait() calls check()`
- c0105 ..> c0104: `wait() calls use_terminal()`
- c0105 ..> c0105: `__init__() constructs _SharedTerminal`
- c0107 ..> c0002: `_candidates() calls send()`
- c0107 ..> c0002: `_dispose() calls send()`
- c0107 ..> c0002: `_finish_plans() calls send()`
- c0107 ..> c0002: `_read_problem() calls send()`
- c0107 ..> c0002: `_repository_identities() calls send()`
- c0107 ..> c0002: `poll() calls send()`
- c0107 ..> c0011: `_dispose() calls report()`
- c0107 ..> c0074: `_dispose() calls confirm()`
- c0107 ..> c0074: `_finish_plans() calls confirm_plans()`
- c0107 ..> c0074: `poll() calls load()`
- c0107 ..> c0084: `_candidate() calls snapshot()`
- c0107 ..> c0084: `_candidate() calls update()`
- c0107 ..> c0084: `_check_namespaces() calls update()`
- c0107 ..> c0084: `_still_completed() calls snapshot()`
- c0107 ..> c0091: `_candidate() constructs ScaffoldProblem`
- c0107 ..> c0091: `_check_namespaces() constructs ScaffoldProblem`
- c0107 ..> c0091: `_dispose() constructs ScaffoldProblem`
- c0107 ..> c0091: `_finish_plans() constructs ScaffoldProblem`
- c0107 ..> c0091: `_is_confirmed() constructs ScaffoldProblem`
- c0107 ..> c0091: `_still_completed() constructs ScaffoldProblem`
- c0107 ..> c0091: `_task_mappings() constructs ScaffoldProblem`
- c0107 ..> c0091: `_validate_claim_mapping() constructs ScaffoldProblem`
- c0107 ..> c0094: `_dispose() calls clear()`
- c0107 ..> c0094: `_finish_plans() calls clear()`
- c0107 ..> c0094: `_repository_identities() calls clear()`
- c0107 ..> c0094: `poll() calls clear()`
- c0107 ..> c0094: `type in _candidates`
- c0107 ..> c0094: `type in _claim_indexes`
- c0107 ..> c0094: `type in _dispose`
- c0107 ..> c0094: `type in _finish_plans`
- c0107 ..> c0094: `type in _read_plans`
- c0107 ..> c0094: `type in _read_problem`
- c0107 ..> c0094: `type in _repository_identities`
- c0107 ..> c0094: `type in poll`
- c0107 --> c0097: `field finished_plans`
- c0107 ..> c0097: `_plan_identity() constructs CleanupPlan`
- c0107 ..> c0097: `type in _plan_identity`
- c0107 ..> c0098: `type in __init__`
- c0107 --> c0099: `field confirmed`
- c0107 ..> c0099: `_is_confirmed() calls overlaps()`
- c0107 ..> c0099: `_mapping_identity() constructs CleanupSet`
- c0107 ..> c0099: `type in _mapping_identity`
- c0107 ..> c0107: `_candidate() calls _keys()`
- c0107 ..> c0107: `_candidates() calls _candidate()`
- c0107 ..> c0107: `_candidates() calls _open()`
- c0107 ..> c0107: `_check_namespaces() calls _keys()`
- c0107 ..> c0107: `_claim_indexes() calls _claims()`
- c0107 ..> c0107: `_claim_indexes() calls _read_problem()`
- c0107 ..> c0107: `_claim_indexes() calls _references()`
- c0107 ..> c0107: `_claims() calls _is_confirmed()`
- c0107 ..> c0107: `_claims() calls _keys()`
- c0107 ..> c0107: `_claims() calls _task_mappings()`
- c0107 ..> c0107: `_dispose() calls _check_namespaces()`
- c0107 ..> c0107: `_dispose() calls _keys()`
- c0107 ..> c0107: `_dispose() calls _mapping_identity()`
- c0107 ..> c0107: `_dispose() calls _overlaps()`
- c0107 ..> c0107: `_dispose() calls _read_problem()`
- c0107 ..> c0107: `_dispose() calls _still_completed()`
- c0107 ..> c0107: `_finish_plans() calls _plan_identity()`
- c0107 ..> c0107: `_is_confirmed() calls _mapping_identity()`
- c0107 ..> c0107: `_open() calls _in_scope()`
- c0107 ..> c0107: `_open() calls _plan_identity()`
- c0107 ..> c0107: `_read_plans() calls _read_problem()`
- c0107 ..> c0107: `_still_completed() calls _in_scope()`
- c0107 ..> c0107: `_task_mappings() calls _validate_claim_mapping()`
- c0107 ..> c0107: `poll() calls _candidates()`
- c0107 ..> c0107: `poll() calls _check_summaries()`
- c0107 ..> c0107: `poll() calls _claim_indexes()`
- c0107 ..> c0107: `poll() calls _dispose()`
- c0107 ..> c0107: `poll() calls _finish_plans()`
- c0107 ..> c0107: `poll() calls _is_confirmed()`
- c0107 ..> c0107: `poll() calls _mapping_identity()`
- c0107 ..> c0107: `poll() calls _open()`
- c0107 ..> c0107: `poll() calls _order()`
- c0107 ..> c0107: `poll() calls _read_plans()`
- c0107 ..> c0107: `poll() calls _references()`
- c0107 ..> c0107: `poll() calls _repository_identities()`
- c0107 ..> c0108: `_candidate() constructs CompletedWork`
- c0107 ..> c0108: `type in _candidate`
- c0107 ..> c0108: `type in _candidates`
- c0107 ..> c0108: `type in _dispose`
- c0107 ..> c0108: `type in _finish_plans`
- c0107 ..> c0108: `type in _order`
- c0107 ..> c0108: `type in _still_completed`
- c0107 ..> c0109: `_candidate() calls _claim_path()`
- c0107 ..> c0109: `_claims() calls _claim_path()`
- c0107 ..> c0109: `_dispose() calls _claim_path()`
- c0107 ..> c0109: `_keys() calls _claim_path()`
- c0107 ..> c0109: `_overlaps() calls _claim_path()`
- c0107 ..> c0109: `_repository_identities() calls _claim_path()`
- c0107 ..> c0113: `_candidate() calls check_source()`
- c0107 ..> c0113: `_candidate() calls context()`
- c0107 ..> c0113: `_candidate() calls mapping_repository()`
- c0107 ..> c0113: `_candidate() calls ownership_records()`
- c0107 ..> c0113: `_dispose() calls check_repository()`
- c0107 ..> c0113: `_dispose() calls mapping_repository()`
- c0107 ..> c0113: `_still_completed() calls context()`
- c0107 ..> c0113: `_still_completed() calls ownership()`
- c0107 ..> c0113: `type in __init__`
- c0107 ..> c0131: `_candidates() calls tasks()`
- c0107 ..> c0131: `_claim_indexes() calls tasks()`
- c0107 ..> c0131: `_in_scope() calls owns()`
- c0107 ..> c0131: `_mapping_identity() calls backend_identity()`
- c0107 ..> c0131: `_plan_identity() calls backend_identity()`
- c0107 ..> c0131: `_read_plans() calls get_plan()`
- c0107 ..> c0131: `_still_completed() calls get_plan()`
- c0107 ..> c0131: `poll() calls plans()`
- c0107 ..> c0137: `_check_summaries() constructs PlanningReadError`
- c0107 ..> c0153: `type in _read_problem`
- c0107 ..> c0163: `_in_scope() calls could_be_key()`
- c0107 ..> c0169: `type in __init__`
- c0107 ..> c0172: `_claims() calls repository_identity()`
- c0107 ..> c0172: `_dispose() calls dispose()`
- c0107 ..> c0172: `_repository_identities() calls repository_identity()`
- c0107 ..> c0172: `poll() calls begin_cleanup_cycle()`
- c0107 ..> c0177: `type in __init__`
- c0111 ..> c0110: `validate_cleanup_marker() constructs CleanupMarkerError`
- c0111 ..> c0124: `validate_cleanup_marker() calls is_change_request()`
- c0111 ..> c0125: `type in validate_cleanup_marker`
- c0111 ..> c0126: `type in validate_cleanup_marker`
- c0112 ..> c0003: `agree_definition_of_done() calls write()`
- c0112 ..> c0072: `_deployment_agreement() calls say()`
- c0112 ..> c0072: `agree_definition_of_done() calls say()`
- c0112 ..> c0076: `agree_definition_of_done() calls found()`
- c0112 ..> c0076: `agree_definition_of_done() calls read()`
- c0112 ..> c0086: `type in agree_definition_of_done`
- c0112 ..> c0096: `type in agree_definition_of_done`
- c0112 ..> c0112: `agree_definition_of_done() calls _deployment_agreement()`
- c0112 ..> c0153: `_deployment_agreement() constructs FactoryError`
- c0112 ..> c0153: `agree_definition_of_done() constructs FactoryError`
- c0113 ..> c0086: `type in __init__`
- c0113 ..> c0088: `type in check_repository`
- c0113 ..> c0088: `type in check_source`
- c0113 ..> c0088: `type in mapping_repository`
- c0113 ..> c0090: `check_repository() constructs RepositoryProblem`
- c0113 ..> c0090: `check_source() constructs RepositoryProblem`
- c0113 ..> c0091: `active() constructs ScaffoldProblem`
- c0113 ..> c0091: `context() constructs ScaffoldProblem`
- c0113 ..> c0091: `mapping_repository() constructs ScaffoldProblem`
- c0113 ..> c0091: `ownership_records() constructs ScaffoldProblem`
- c0113 ..> c0091: `snapshot() constructs ScaffoldProblem`
- c0113 ..> c0113: `check_repository() calls check_source()`
- c0113 ..> c0113: `ownership() calls ownership_records()`
- c0113 ..> c0124: `check_source() calls repository()`
- c0113 ..> c0125: `type in check_source`
- c0113 ..> c0126: `type in __init__`
- c0113 ..> c0131: `ownership() calls tasks()`
- c0113 ..> c0136: `type in __init__`
- c0113 ..> c0163: `context() calls could_be_key()`
- c0113 ..> c0163: `snapshot() calls is_key()`
- c0113 ..> c0167: `snapshot() constructs Ticket`
- c0113 ..> c0167: `type in snapshot`
- c0113 ..> c0168: `snapshot() constructs TicketSource`
- c0113 ..> c0169: `type in __init__`
- c0113 ..> c0170: `check_repository() calls origin()`
- c0113 ..> c0174: `type in __init__`
- c0114 ..> c0009: `initialise() calls save()`
- c0114 ..> c0013: `prepare_foreman() calls install()`
- c0114 ..> c0037: `prepare_foreman() calls prepare()`
- c0114 ..> c0051: `type in __init__`
- c0114 ..> c0074: `load_existing() calls load()`
- c0114 ..> c0074: `prepare_foreman() calls confirm()`
- c0114 ..> c0086: `configure() constructs FactoryConfiguration`
- c0114 ..> c0086: `type in _preflight`
- c0114 ..> c0086: `type in check_foreman`
- c0114 ..> c0086: `type in configure`
- c0114 ..> c0086: `type in initialise`
- c0114 ..> c0086: `type in load_existing`
- c0114 ..> c0087: `_preflight() calls validate()`
- c0114 ..> c0087: `configure() calls unique_labels()`
- c0114 ..> c0087: `load_existing() calls unique_labels()`
- c0114 ..> c0088: `inspect() constructs RepositoryReference`
- c0114 ..> c0088: `type in inspect`
- c0114 ..> c0100: `type in __init__`
- c0114 ..> c0102: `type in __init__`
- c0114 ..> c0104: `check_foreman() calls check()`
- c0114 ..> c0114: `configure() calls inspect()`
- c0114 ..> c0114: `initialise() calls _ensure_label()`
- c0114 ..> c0114: `initialise() calls _preflight()`
- c0114 ..> c0115: `prepare_foreman() calls _reviewed_install()`
- c0114 ..> c0115: `prepare_foreman() calls missing_tools()`
- c0114 ..> c0124: `_preflight() calls repository()`
- c0114 ..> c0124: `inspect() calls repository()`
- c0114 ..> c0126: `type in __init__`
- c0114 ..> c0128: `check_foreman() calls login()`
- c0114 ..> c0134: `type in __init__`
- c0114 ..> c0134: `type in prepare_foreman`
- c0114 ..> c0138: `type in __init__`
- c0114 ..> c0153: `_preflight() constructs FactoryError`
- c0114 ..> c0153: `initialise() constructs FactoryError`
- c0114 ..> c0153: `inspect() constructs FactoryError`
- c0114 ..> c0153: `load_existing() constructs FactoryError`
- c0114 ..> c0153: `prepare_foreman() constructs FactoryError`
- c0114 ..> c0163: `_ensure_label() calls create_label()`
- c0114 ..> c0163: `_preflight() calls check_access()`
- c0114 ..> c0163: `_preflight() calls list_labels()`
- c0114 ..> c0163: `_preflight() calls validate_source()`
- c0114 ..> c0165: `_ensure_label() constructs Label`
- c0114 ..> c0165: `type in _preflight`
- c0114 ..> c0168: `inspect() constructs TicketSource`
- c0114 ..> c0168: `type in _ensure_label`
- c0114 ..> c0168: `type in _preflight`
- c0114 ..> c0169: `type in __init__`
- c0114 ..> c0170: `_preflight() calls origin()`
- c0114 ..> c0170: `discover() calls discover()`
- c0114 ..> c0170: `inspect() calls origin()`
- c0114 ..> c0174: `type in __init__`
- c0115 ..> c0013: `_reviewed_install() calls describe()`
- c0115 ..> c0013: `missing_tools() calls absent()`
- c0115 ..> c0013: `missing_tools() calls unready()`
- c0115 ..> c0102: `type in _reviewed_install`
- c0115 ..> c0102: `type in missing_tools`
- c0116 ..> c0084: `recover() calls snapshot()`
- c0116 ..> c0086: `type in __init__`
- c0116 ..> c0088: `type in _ensure_validated_mapping`
- c0116 ..> c0088: `type in _repository`
- c0116 ..> c0088: `type in check_repository`
- c0116 ..> c0089: `preflight() constructs IntakeProblem`
- c0116 ..> c0091: `_create_plan() constructs ScaffoldProblem`
- c0116 ..> c0091: `_ensure_mapping() constructs ScaffoldProblem`
- c0116 ..> c0091: `_ensure_validated_mapping() constructs ScaffoldProblem`
- c0116 ..> c0091: `_recovery_plan() constructs ScaffoldProblem`
- c0116 ..> c0091: `_setup_ownership() constructs ScaffoldProblem`
- c0116 ..> c0091: `_sole_recovery_owner() constructs ScaffoldProblem`
- c0116 ..> c0091: `_validate_recovery_candidates() constructs ScaffoldProblem`
- c0116 ..> c0091: `lookup() constructs ScaffoldProblem`
- c0116 ..> c0092: `_create_plan() constructs ScaffoldReadProblem`
- c0116 ..> c0092: `_ensure_setup_worktrees() constructs ScaffoldReadProblem`
- c0116 ..> c0092: `lookup() constructs ScaffoldReadProblem`
- c0116 ..> c0092: `prepare() constructs ScaffoldReadProblem`
- c0116 ..> c0092: `recover() constructs ScaffoldReadProblem`
- c0116 ..> c0093: `_create_ownership() constructs UncertainScaffold`
- c0116 ..> c0093: `_create_plan() constructs UncertainScaffold`
- c0116 ..> c0093: `_setup_ownership() constructs UncertainScaffold`
- c0116 ..> c0093: `_sole_recovery_owner() constructs UncertainScaffold`
- c0116 ..> c0093: `prepare() constructs UncertainScaffold`
- c0116 ..> c0104: `check() calls check()`
- c0116 ..> c0111: `_ensure_mapping() calls validate_cleanup_marker()`
- c0116 ..> c0113: `__init__() constructs FactoryRecords`
- c0116 ..> c0113: `_create_ownership() calls ownership()`
- c0116 ..> c0113: `_ensure_mapping() calls check_source()`
- c0116 ..> c0113: `_ensure_worktrees() calls mapping_repository()`
- c0116 ..> c0113: `_prepare_plan() calls active()`
- c0116 ..> c0113: `_prepare_plan() calls context()`
- c0116 ..> c0113: `_setup_ownership() calls ownership()`
- c0116 ..> c0113: `check_repository() calls check_repository()`
- c0116 ..> c0113: `recover() calls active()`
- c0116 ..> c0113: `recover() calls context()`
- c0116 ..> c0113: `recover() calls ownership()`
- c0116 ..> c0114: `preflight() calls inspect()`
- c0116 ..> c0116: `_ensure_setup_worktrees() calls _ensure_worktrees()`
- c0116 ..> c0116: `_ensure_validated_mapping() calls _ensure_mapping()`
- c0116 ..> c0116: `_ensure_worktrees() calls _ensure_validated_mapping()`
- c0116 ..> c0116: `_initial_mappings() calls _repository()`
- c0116 ..> c0116: `_prepare_plan() calls _create_ownership()`
- c0116 ..> c0116: `_prepare_plan() calls _ensure_setup_worktrees()`
- c0116 ..> c0116: `_prepare_plan() calls _setup_ownership()`
- c0116 ..> c0116: `preflight() calls _initial_mappings()`
- c0116 ..> c0116: `preflight() calls _repository()`
- c0116 ..> c0116: `preflight() calls check_repository()`
- c0116 ..> c0116: `prepare() calls _create_plan()`
- c0116 ..> c0116: `prepare() calls _prepare_plan()`
- c0116 ..> c0116: `prepare() calls lookup()`
- c0116 ..> c0116: `prepare() calls preflight()`
- c0116 ..> c0116: `prepare() calls recover()`
- c0116 ..> c0116: `recover() calls _ensure_worktrees()`
- c0116 ..> c0116: `recover() calls _recovery_plan()`
- c0116 ..> c0116: `recover() calls _repository()`
- c0116 ..> c0116: `recover() calls _sole_recovery_owner()`
- c0116 ..> c0116: `recover() calls _validate_recovery_candidates()`
- c0116 ..> c0116: `recover() calls check_repository()`
- c0116 ..> c0116: `unfinished() calls _is_unfinished_factory_plan()`
- c0116 ..> c0117: `_initial_mappings() calls worktree_name()`
- c0116 ..> c0126: `type in __init__`
- c0116 ..> c0131: `_create_ownership() calls create_task()`
- c0116 ..> c0131: `_create_ownership() calls update_plan()`
- c0116 ..> c0131: `_create_plan() calls create_plan()`
- c0116 ..> c0131: `_create_plan() calls get_plan()`
- c0116 ..> c0131: `_create_plan() calls owns()`
- c0116 ..> c0131: `_create_plan() calls plans()`
- c0116 ..> c0131: `_is_unfinished_factory_plan() calls owns()`
- c0116 ..> c0131: `_recovery_plan() calls get_plan()`
- c0116 ..> c0131: `_recovery_plan() calls owns()`
- c0116 ..> c0131: `_recovery_plan() calls plans()`
- c0116 ..> c0131: `lookup() calls plans()`
- c0116 ..> c0131: `unfinished() calls plans()`
- c0116 ..> c0136: `type in __init__`
- c0116 ..> c0153: `_is_unfinished_factory_plan() constructs FactoryError`
- c0116 ..> c0167: `type in _create_plan`
- c0116 ..> c0167: `type in _initial_mappings`
- c0116 ..> c0167: `type in _prepare_plan`
- c0116 ..> c0167: `type in _setup_ownership`
- c0116 ..> c0167: `type in lookup`
- c0116 ..> c0167: `type in preflight`
- c0116 ..> c0167: `type in prepare`
- c0116 ..> c0167: `type in recover`
- c0116 ..> c0168: `type in _repository`
- c0116 ..> c0169: `type in __init__`
- c0116 ..> c0172: `_ensure_mapping() calls ensure()`
- c0116 ..> c0172: `_ensure_mapping() calls verify_removed()`
- c0116 ..> c0172: `_initial_mappings() calls target_branch()`
- c0116 ..> c0174: `type in __init__`
- c0116 ..> c0177: `type in __init__`
- c0117 ..> c0167: `type in worktree_name`
- c0118 ..> c0002: `run() calls start()`
- c0118 ..> c0011: `run() calls saved()`
- c0118 ..> c0011: `run() calls status()`
- c0118 ..> c0037: `run() calls prepare()`
- c0118 ..> c0053: `type in __init__`
- c0118 ..> c0062: `type in __init__`
- c0118 ..> c0079: `run() calls hold()`
- c0118 ..> c0103: `type in __init__`
- c0118 ..> c0153: `run() constructs FactoryError`
- c0119 --> c0167: `field issue`
- c0120 ..> c0002: `_alert_plan() calls send()`
- c0120 ..> c0002: `_check_pending_repositories() calls send()`
- c0120 ..> c0002: `_check_planning_access() calls send()`
- c0120 ..> c0002: `_handle_intake_read_problem() calls send()`
- c0120 ..> c0002: `_handle_intake_repository_problem() calls send()`
- c0120 ..> c0002: `_handle_recovery_read_problem() calls send()`
- c0120 ..> c0002: `_load_inventory() calls send()`
- c0120 ..> c0002: `_process_issue() calls send()`
- c0120 ..> c0002: `_read_issues() calls send()`
- c0120 ..> c0002: `_recover_work() calls send()`
- c0120 ..> c0002: `_submit() calls send()`
- c0120 ..> c0002: `_watch() calls close()`
- c0120 ..> c0002: `_watch() calls start()`
- c0120 ..> c0002: `_watch() calls wait()`
- c0120 ..> c0002: `run() calls startup_hint()`
- c0120 ..> c0011: `_baseline_source() calls report()`
- c0120 ..> c0011: `_check_planning_access() calls report()`
- c0120 ..> c0011: `_read_issues() calls report()`
- c0120 ..> c0011: `_submit() calls report()`
- c0120 ..> c0011: `_watch() calls report()`
- c0120 ..> c0011: `run() calls report()`
- c0120 ..> c0033: `_watch() calls poll()`
- c0120 ..> c0037: `_process_issue() calls prepare()`
- c0120 ..> c0052: `type in __init__`
- c0120 ..> c0054: `_watch() calls online()`
- c0120 ..> c0055: `_watch() calls stop()`
- c0120 ..> c0063: `type in __init__`
- c0120 ..> c0086: `type in _process_sources`
- c0120 ..> c0086: `type in _read_issues`
- c0120 ..> c0086: `type in _read_sources`
- c0120 ..> c0086: `type in _repository_for_source`
- c0120 ..> c0086: `type in _watch`
- c0120 ..> c0086: `type in run`
- c0120 ..> c0088: `type in _handle_intake_repository_problem`
- c0120 ..> c0088: `type in _process_issue`
- c0120 ..> c0088: `type in _process_issues`
- c0120 ..> c0088: `type in _process_source`
- c0120 ..> c0088: `type in _repository_for_source`
- c0120 ..> c0090: `type in _handle_intake_repository_problem`
- c0120 ..> c0090: `type in _handle_recovery_repository_problem`
- c0120 ..> c0091: `_remember_inventory_candidate() constructs ScaffoldProblem`
- c0120 ..> c0091: `type in _alert_plan`
- c0120 ..> c0091: `type in _handle_intake_scaffold_problem`
- c0120 ..> c0092: `type in _handle_intake_read_problem`
- c0120 ..> c0092: `type in _handle_recovery_read_problem`
- c0120 ..> c0094: `_check_pending_repositories() calls clear()`
- c0120 ..> c0094: `_check_planning_access() calls clear()`
- c0120 ..> c0094: `_complete_intake() calls clear()`
- c0120 ..> c0094: `_complete_recovery() calls clear()`
- c0120 ..> c0094: `_load_inventory() calls clear()`
- c0120 ..> c0094: `_process_issue() calls clear()`
- c0120 ..> c0094: `_read_issues() calls clear()`
- c0120 ..> c0094: `_read_issues() calls note()`
- c0120 ..> c0094: `_watch() calls clear()`
- c0120 ..> c0094: `_watch() constructs WatcherAlerts`
- c0120 ..> c0094: `type in _alert_plan`
- c0120 ..> c0094: `type in _check_pending_repositories`
- c0120 ..> c0094: `type in _check_planning_access`
- c0120 ..> c0094: `type in _complete_intake`
- c0120 ..> c0094: `type in _complete_recovery`
- c0120 ..> c0094: `type in _handle_intake_read_problem`
- c0120 ..> c0094: `type in _handle_intake_repository_problem`
- c0120 ..> c0094: `type in _handle_intake_scaffold_problem`
- c0120 ..> c0094: `type in _handle_recovery_read_problem`
- c0120 ..> c0094: `type in _handle_recovery_repository_problem`
- c0120 ..> c0094: `type in _load_inventory`
- c0120 ..> c0094: `type in _process_issue`
- c0120 ..> c0094: `type in _process_issues`
- c0120 ..> c0094: `type in _process_source`
- c0120 ..> c0094: `type in _process_sources`
- c0120 ..> c0094: `type in _read_issues`
- c0120 ..> c0094: `type in _read_sources`
- c0120 ..> c0094: `type in _recover_blocked`
- c0120 ..> c0094: `type in _recover_work`
- c0120 ..> c0094: `type in _remember_inventory_candidate`
- c0120 ..> c0104: `__init__() constructs ChatRelay`
- c0120 ..> c0104: `_check_planning_access() calls check()`
- c0120 ..> c0104: `_watch() calls halt()`
- c0120 ..> c0107: `type in __init__`
- c0120 ..> c0113: `_check_pending_repositories() calls check_repository()`
- c0120 ..> c0116: `_load_inventory() calls unfinished()`
- c0120 ..> c0116: `_process_issue() calls lookup()`
- c0120 ..> c0116: `_process_issue() calls recover()`
- c0120 ..> c0116: `_recover_work() calls recover()`
- c0120 ..> c0116: `type in __init__`
- c0120 ..> c0119: `_complete_intake() constructs BlockedWork`
- c0120 ..> c0119: `_handle_intake_read_problem() constructs BlockedWork`
- c0120 ..> c0119: `_handle_intake_repository_problem() constructs BlockedWork`
- c0120 ..> c0119: `_handle_intake_scaffold_problem() constructs BlockedWork`
- c0120 ..> c0119: `_process_issue() constructs BlockedWork`
- c0120 ..> c0119: `_remember_inventory_candidate() constructs BlockedWork`
- c0120 ..> c0119: `type in _alert_plan`
- c0120 ..> c0119: `type in _complete_intake`
- c0120 ..> c0119: `type in _complete_recovery`
- c0120 ..> c0119: `type in _handle_recovery_read_problem`
- c0120 ..> c0119: `type in _handle_recovery_repository_problem`
- c0120 ..> c0119: `type in _recover_work`
- c0120 ..> c0119: `type in _remember_task_ids`
- c0120 ..> c0120: `_complete_intake() calls _submit()`
- c0120 ..> c0120: `_complete_recovery() calls _submit()`
- c0120 ..> c0120: `_handle_intake_read_problem() calls _sole_task_id()`
- c0120 ..> c0120: `_handle_intake_repository_problem() calls _alert_plan()`
- c0120 ..> c0120: `_handle_intake_scaffold_problem() calls _alert_plan()`
- c0120 ..> c0120: `_handle_recovery_read_problem() calls _remember_task_ids()`
- c0120 ..> c0120: `_handle_recovery_read_problem() calls _sole_task_id()`
- c0120 ..> c0120: `_handle_recovery_repository_problem() calls _alert_plan()`
- c0120 ..> c0120: `_handle_recovery_repository_problem() calls _remember_task_ids()`
- c0120 ..> c0120: `_load_inventory() calls _remember_inventory_candidate()`
- c0120 ..> c0120: `_process_issue() calls _complete_intake()`
- c0120 ..> c0120: `_process_issue() calls _handle_intake_read_problem()`
- c0120 ..> c0120: `_process_issue() calls _handle_intake_repository_problem()`
- c0120 ..> c0120: `_process_issue() calls _handle_intake_scaffold_problem()`
- c0120 ..> c0120: `_process_issues() calls _process_issue()`
- c0120 ..> c0120: `_process_issues() calls _skip_issue()`
- c0120 ..> c0120: `_process_source() calls _include_pending_lookups()`
- c0120 ..> c0120: `_process_source() calls _process_issues()`
- c0120 ..> c0120: `_process_sources() calls _process_source()`
- c0120 ..> c0120: `_process_sources() calls _repository_for_source()`
- c0120 ..> c0120: `_read_sources() calls _baseline_source()`
- c0120 ..> c0120: `_read_sources() calls _read_issues()`
- c0120 ..> c0120: `_recover_blocked() calls _recover_work()`
- c0120 ..> c0120: `_recover_work() calls _alert_plan()`
- c0120 ..> c0120: `_recover_work() calls _complete_recovery()`
- c0120 ..> c0120: `_recover_work() calls _handle_recovery_read_problem()`
- c0120 ..> c0120: `_recover_work() calls _handle_recovery_repository_problem()`
- c0120 ..> c0120: `_recover_work() calls _remember_task_ids()`
- c0120 ..> c0120: `_remember_inventory_candidate() calls _alert_plan()`
- c0120 ..> c0120: `_watch() calls _check_pending_repositories()`
- c0120 ..> c0120: `_watch() calls _check_planning_access()`
- c0120 ..> c0120: `_watch() calls _load_inventory()`
- c0120 ..> c0120: `_watch() calls _process_sources()`
- c0120 ..> c0120: `_watch() calls _read_sources()`
- c0120 ..> c0120: `_watch() calls _recover_blocked()`
- c0120 ..> c0120: `run() calls _watch()`
- c0120 ..> c0121: `_watch() constructs _WatchState`
- c0120 ..> c0121: `type in _baseline_source`
- c0120 ..> c0121: `type in _check_pending_repositories`
- c0120 ..> c0121: `type in _check_planning_access`
- c0120 ..> c0121: `type in _complete_intake`
- c0120 ..> c0121: `type in _complete_recovery`
- c0120 ..> c0121: `type in _handle_intake_read_problem`
- c0120 ..> c0121: `type in _handle_intake_repository_problem`
- c0120 ..> c0121: `type in _handle_intake_scaffold_problem`
- c0120 ..> c0121: `type in _handle_recovery_repository_problem`
- c0120 ..> c0121: `type in _load_inventory`
- c0120 ..> c0121: `type in _process_issue`
- c0120 ..> c0121: `type in _process_issues`
- c0120 ..> c0121: `type in _process_source`
- c0120 ..> c0121: `type in _process_sources`
- c0120 ..> c0121: `type in _read_issues`
- c0120 ..> c0121: `type in _read_sources`
- c0120 ..> c0121: `type in _recover_blocked`
- c0120 ..> c0121: `type in _recover_work`
- c0120 ..> c0121: `type in _remember_inventory_candidate`
- c0120 ..> c0121: `type in _skip_issue`
- c0120 ..> c0122: `type in _process_issue`
- c0120 ..> c0122: `type in _recover_work`
- c0120 ..> c0153: `_read_issues() constructs FactoryError`
- c0120 ..> c0162: `_submit() calls check_watch_stop()`
- c0120 ..> c0162: `_watch() calls check_watch_stop()`
- c0120 ..> c0162: `run() calls check_watch_stop()`
- c0120 ..> c0163: `_read_issues() calls list_open()`
- c0120 ..> c0167: `type in _baseline_source`
- c0120 ..> c0167: `type in _complete_intake`
- c0120 ..> c0167: `type in _complete_recovery`
- c0120 ..> c0167: `type in _handle_intake_read_problem`
- c0120 ..> c0167: `type in _handle_intake_repository_problem`
- c0120 ..> c0167: `type in _handle_intake_scaffold_problem`
- c0120 ..> c0167: `type in _include_pending_lookups`
- c0120 ..> c0167: `type in _process_issue`
- c0120 ..> c0167: `type in _process_issues`
- c0120 ..> c0167: `type in _process_source`
- c0120 ..> c0167: `type in _process_sources`
- c0120 ..> c0167: `type in _read_issues`
- c0120 ..> c0167: `type in _read_sources`
- c0120 ..> c0167: `type in _skip_issue`
- c0120 ..> c0167: `type in _submit`
- c0120 ..> c0168: `_watch() constructs TicketSource`
- c0120 ..> c0168: `type in _baseline_source`
- c0120 ..> c0168: `type in _include_pending_lookups`
- c0120 ..> c0168: `type in _process_source`
- c0120 ..> c0168: `type in _process_sources`
- c0120 ..> c0168: `type in _read_issues`
- c0120 ..> c0168: `type in _read_sources`
- c0120 ..> c0168: `type in _repository_for_source`
- c0120 ..> c0169: `type in __init__`
- c0121 --> c0088: `field pending_repositories`
- c0121 --> c0119: `field blocked`
- c0121 --> c0119: `field known`
- c0121 --> c0167: `field pending_lookup`
- c0121 --> c0168: `field baselined`
- c0121 --> c0168: `field source_failures`
- c0123 ..> c0037: `_setup() calls validate_completion()`
- c0123 ..> c0050: `_without_live_plain() calls unknown_status()`
- c0123 ..> c0051: `type in __init__`
- c0123 ..> c0053: `type in __init__`
- c0123 ..> c0074: `_setup() calls load()`
- c0123 ..> c0100: `type in __init__`
- c0123 ..> c0123: `_without_live_plain() calls report()`
- c0123 ..> c0123: `report() calls _setup()`
- c0123 ..> c0123: `report() calls _without_live_plain()`
- c0124 ..> c0125: `repository() constructs RepositoryRef`
- c0124 ..> c0125: `type in is_change_request`
- c0124 ..> c0125: `type in repository`
- c0124 ..> c0153: `repository() constructs FactoryError`
- c0126 ..> c0125: `type in is_change_request`
- c0126 ..> c0125: `type in repository`
- c0127 ..> c0012: `uses_browser_login() calls request()`
- c0127 ..> c0076: `uses_browser_login() calls read()`
- c0127 ..> c0134: `type in uses_browser_login`
- c0128 ..> c0128: `call() calls command()`
- c0128 ..> c0128: `check() calls call()`
- c0128 ..> c0128: `check() calls command()`
- c0128 ..> c0128: `command() calls _environment()`
- c0128 ..> c0128: `create_project() calls call()`
- c0128 ..> c0128: `login() calls _environment()`
- c0128 ..> c0128: `projects() calls command()`
- c0128 ..> c0129: `_environment() calls role_environment()`
- c0128 ..> c0129: `check() calls _catalog_tools()`
- c0128 ..> c0134: `type in _environment`
- c0128 ..> c0134: `type in call`
- c0128 ..> c0134: `type in check`
- c0128 ..> c0134: `type in command`
- c0128 ..> c0134: `type in create_project`
- c0128 ..> c0134: `type in login`
- c0128 ..> c0134: `type in projects`
- c0128 ..> c0153: `check() constructs FactoryError`
- c0128 ..> c0153: `command() constructs FactoryError`
- c0128 ..> c0153: `create_project() constructs FactoryError`
- c0128 ..> c0153: `login() constructs FactoryError`
- c0128 ..> c0153: `projects() constructs FactoryError`
- c0128 ..> c0159: `command() calls run_owned()`
- c0128 ..> c0159: `login() calls run_owned()`
- c0128 ..> c0162: `command() calls check_watch_stop()`
- c0129 ..> c0084: `role_environment() calls update()`
- c0129 ..> c0134: `type in role_environment`
- c0129 ..> c0154: `role_environment() calls executable_path()`
- c0130 ..> c0130: `absent() calls _required()`
- c0130 ..> c0130: `absent() calls _selected()`
- c0130 ..> c0130: `describe() calls _python()`
- c0130 ..> c0130: `install() calls _python()`
- c0130 ..> c0130: `unready() calls _required()`
- c0130 ..> c0130: `unready() calls _selected()`
- c0130 ..> c0134: `type in __init__`
- c0130 ..> c0153: `_python() constructs FactoryError`
- c0130 ..> c0154: `_selected() calls executable_path()`
- c0130 ..> c0155: `_python() calls check_uv()`
- c0130 ..> c0155: `_python() calls install_environment()`
- c0130 ..> c0155: `install() calls install_locks()`
- c0130 ..> c0155: `install() calls no_installer()`
- c0130 ..> c0155: `install() calls require_manager()`
- c0130 ..> c0155: `install() calls run_install()`
- c0130 ..> c0155: `unready() calls runtime_ready()`
- c0130 ..> c0159: `_python() calls run_owned()`
- c0131 ..> c0104: `check() calls check()`
- c0131 ..> c0128: `__init__() constructs AgentForgetfulConnection`
- c0131 ..> c0128: `_call() calls call()`
- c0131 ..> c0131: `_read() calls _call()`
- c0131 ..> c0131: `_task() calls _read()`
- c0131 ..> c0131: `create_plan() calls _call()`
- c0131 ..> c0131: `create_task() calls _call()`
- c0131 ..> c0131: `get_plan() calls _read()`
- c0131 ..> c0131: `plans() calls _read()`
- c0131 ..> c0131: `plans() calls _rows()`
- c0131 ..> c0131: `tasks() calls _read()`
- c0131 ..> c0131: `tasks() calls _rows()`
- c0131 ..> c0131: `tasks() calls _task()`
- c0131 ..> c0131: `update_plan() calls _call()`
- c0131 ..> c0131: `update_task() calls _call()`
- c0131 ..> c0132: `_rows() calls _positive_id()`
- c0131 ..> c0132: `_task() calls _positive_id()`
- c0131 ..> c0132: `get_plan() calls _positive_id()`
- c0131 ..> c0134: `type in __init__`
- c0131 ..> c0137: `_read() constructs PlanningReadError`
- c0131 ..> c0137: `_rows() constructs PlanningReadError`
- c0131 ..> c0137: `_task() constructs PlanningReadError`
- c0131 ..> c0137: `get_plan() constructs PlanningReadError`
- c0133 ..> c0104: `check() calls check()`
- c0133 ..> c0127: `uses_browser_login() calls uses_browser_login()`
- c0133 ..> c0128: `_native() constructs AgentForgetfulConnection`
- c0133 ..> c0128: `create_project() calls create_project()`
- c0133 ..> c0128: `login() calls login()`
- c0133 ..> c0128: `projects() calls projects()`
- c0133 ..> c0128: `type in _native`
- c0133 ..> c0133: `check() calls _native()`
- c0133 ..> c0133: `create_project() calls _native()`
- c0133 ..> c0133: `login() calls _native()`
- c0133 ..> c0133: `projects() calls _native()`
- c0133 ..> c0134: `type in check`
- c0133 ..> c0134: `type in create_project`
- c0133 ..> c0134: `type in login`
- c0133 ..> c0134: `type in prepare`
- c0133 ..> c0134: `type in projects`
- c0133 ..> c0134: `type in uses_browser_login`
- c0134 ..> c0134: `validate() calls _validate_server()`
- c0134 ..> c0135: `_validate_server() calls loopback_host()`
- c0134 ..> c0153: `_validate_server() constructs FactoryError`
- c0134 ..> c0153: `validate() constructs FactoryError`
- c0134 ..> c0160: `_validate_server() calls nonblank()`
- c0134 ..> c0160: `validate() calls nonblank()`
- c0135 ..> c0134: `connection_from_mapping() calls validate()`
- c0135 ..> c0134: `connection_from_mapping() constructs ForgetfulConnection`
- c0135 ..> c0134: `type in connection_from_mapping`
- c0135 ..> c0153: `connection_from_mapping() constructs FactoryError`
- c0137 --|> c0153: `inherits`
- c0138 ..> c0134: `type in check`
- c0138 ..> c0134: `type in create_project`
- c0138 ..> c0134: `type in login`
- c0138 ..> c0134: `type in prepare`
- c0138 ..> c0134: `type in projects`
- c0138 ..> c0134: `type in uses_browser_login`
- c0139 ..> c0139: `fetchPlanTasksHttp() calls fetchHttpJson()`
- c0139 ..> c0139: `fetchPlansHttp() calls fetchHttpJson()`
- c0139 ..> c0139: `fetchViaCli() calls resolveClaimSessions()`
- c0139 ..> c0139: `fetchViaCli() calls resolveExecutable()`
- c0139 ..> c0139: `fetchViaCli() calls runForgetfulCli()`
- c0139 ..> c0139: `fetchViaCli() calls saveCachedBoard()`
- c0139 ..> c0139: `fetchViaHttp() calls fetchPlanTasksHttp()`
- c0139 ..> c0139: `fetchViaHttp() calls fetchPlansHttp()`
- c0139 ..> c0139: `fetchViaHttp() calls resolveClaimSessions()`
- c0139 ..> c0139: `fetchViaHttp() calls saveCachedBoard()`
- c0139 ..> c0139: `init() calls onTick()`
- c0139 ..> c0139: `init() calls refresh()`
- c0139 ..> c0139: `loadSinglePlanTasks() calls fetchPlanTasksHttp()`
- c0139 ..> c0139: `loadSinglePlanTasks() calls resolveClaimSessions()`
- c0139 ..> c0139: `loadSinglePlanTasks() calls resolveExecutable()`
- c0139 ..> c0139: `loadSinglePlanTasks() calls runForgetfulCli()`
- c0139 ..> c0139: `loadSinglePlanTasks() calls saveCachedBoard()`
- c0139 ..> c0139: `loadWorkspaceState() calls fetchViaCli()`
- c0139 ..> c0139: `loadWorkspaceState() calls fetchViaHttp()`
- c0139 ..> c0139: `onTick() calls refresh()`
- c0139 ..> c0139: `refresh() calls activeWorkspace()`
- c0139 ..> c0139: `refresh() calls loadCachedBoard()`
- c0139 ..> c0139: `refresh() calls loadWorkspaceState()`
- c0139 ..> c0139: `render() calls activeWorkspace()`
- c0139 ..> c0139: `render() calls isWide()`
- c0139 ..> c0139: `render() calls refresh()`
- c0139 ..> c0139: `render() calls renderErrorStrip()`
- c0139 ..> c0139: `render() calls renderHeader()`
- c0139 ..> c0139: `render() calls renderWorkspaceBody()`
- c0139 ..> c0139: `render() calls renderWorkspaceTabs()`
- c0139 ..> c0139: `render() calls sessionsForWorkspace()`
- c0139 ..> c0139: `renderAgentRow() calls renderAgentStatus()`
- c0139 ..> c0139: `renderAgentStatus() calls renderSpinner()`
- c0139 ..> c0139: `renderClosedPlanRow() calls selectPlan()`
- c0139 ..> c0139: `renderErrorStrip() calls refresh()`
- c0139 ..> c0139: `renderHeader() calls refresh()`
- c0139 ..> c0139: `renderHeader() calls renderHeaderIconButton()`
- c0139 ..> c0139: `renderHeader() calls renderSpinner()`
- c0139 ..> c0139: `renderLoadedBoard() calls logicalWidth()`
- c0139 ..> c0139: `renderLoadedBoard() calls renderPlanDetail()`
- c0139 ..> c0139: `renderLoadedBoard() calls renderPlanListItems()`
- c0139 ..> c0139: `renderLoadedBoard() calls renderSectionHeading()`
- c0139 ..> c0139: `renderLoadedBoard() calls renderWorkspaceStrip()`
- c0139 ..> c0139: `renderLoadingSkeleton() calls renderSpinner()`
- c0139 ..> c0139: `renderOpenPlanRow() calls renderBadge()`
- c0139 ..> c0139: `renderOpenPlanRow() calls renderPlanListGlyphs()`
- c0139 ..> c0139: `renderOpenPlanRow() calls renderSegmentBar()`
- c0139 ..> c0139: `renderOpenPlanRow() calls selectPlan()`
- c0139 ..> c0139: `renderPlanDetail() calls renderAgentRow()`
- c0139 ..> c0139: `renderPlanDetail() calls renderBadge()`
- c0139 ..> c0139: `renderPlanDetail() calls renderSectionHeading()`
- c0139 ..> c0139: `renderPlanDetail() calls renderSegmentBar()`
- c0139 ..> c0139: `renderPlanDetail() calls renderSpinner()`
- c0139 ..> c0139: `renderPlanDetail() calls renderTaskRow()`
- c0139 ..> c0139: `renderPlanDetail() calls toggleExpanded()`
- c0139 ..> c0139: `renderPlanListGlyphs() calls renderAgentStatus()`
- c0139 ..> c0139: `renderPlanListItems() calls renderClosedPlanRow()`
- c0139 ..> c0139: `renderPlanListItems() calls renderOpenPlanRow()`
- c0139 ..> c0139: `renderPlanListItems() calls renderPlanDetail()`
- c0139 ..> c0139: `renderTaskGlyph() calls renderSpinner()`
- c0139 ..> c0139: `renderTaskRow() calls renderTaskGlyph()`
- c0139 ..> c0139: `renderWorkspaceBody() calls renderEmptyWorkspace()`
- c0139 ..> c0139: `renderWorkspaceBody() calls renderLoadedBoard()`
- c0139 ..> c0139: `renderWorkspaceBody() calls renderLoadingSkeleton()`
- c0139 ..> c0139: `renderWorkspaceBody() calls renderWorkspaceStrip()`
- c0139 ..> c0139: `renderWorkspaceStrip() calls renderAgentRow()`
- c0139 ..> c0139: `renderWorkspaceStrip() calls renderSectionHeading()`
- c0139 ..> c0139: `renderWorkspaceTabs() calls refresh()`
- c0139 ..> c0139: `resolveClaimSessions() calls sessionsForWorkspace()`
- c0139 ..> c0139: `selectPlan() calls loadSinglePlanTasks()`
- c0139 ..> c0140: `fetchHttpJson() calls isLoopbackHost()`
- c0139 ..> c0140: `fetchPlanTasksHttp() calls restBase()`
- c0139 ..> c0140: `fetchPlansHttp() calls restBase()`
- c0139 ..> c0140: `fetchViaCli() calls runPool()`
- c0139 ..> c0140: `init() calls readStorageJson()`
- c0139 ..> c0140: `loadCachedBoard() calls readStorageJson()`
- c0139 ..> c0140: `loadSinglePlanTasks() calls pickTransport()`
- c0139 ..> c0140: `loadSinglePlanTasks() calls workspaceKey()`
- c0139 ..> c0140: `loadWorkspaceState() calls parseForgetfulToml()`
- c0139 ..> c0140: `loadWorkspaceState() calls pickTransport()`
- c0139 ..> c0140: `loadWorkspaceState() calls targetSignature()`
- c0139 ..> c0140: `loadWorkspaceState() calls trimTrailingSlashes()`
- c0139 ..> c0140: `onTick() calls tickAction()`
- c0139 ..> c0140: `refresh() calls discoverWorkspaces()`
- c0139 ..> c0140: `refresh() calls workspaceKey()`
- c0139 ..> c0140: `render() calls buildBoard()`
- c0139 ..> c0140: `render() calls discoverWorkspaces()`
- c0139 ..> c0140: `render() calls workspaceKey()`
- c0139 ..> c0140: `renderAgentRow() calls agentNameColor()`
- c0139 ..> c0140: `renderAgentRow() calls openTerminal()`
- c0139 ..> c0140: `renderAgentRow() calls programIcon()`
- c0139 ..> c0140: `renderAgentRow() calls stopMouseDown()`
- c0139 ..> c0140: `renderAgentStatus() calls alertStatusColor()`
- c0139 ..> c0140: `renderClosedPlanRow() calls stopMouseDown()`
- c0139 ..> c0140: `renderErrorStrip() calls stopMouseDown()`
- c0139 ..> c0140: `renderHeader() calls dockModRight()`
- c0139 ..> c0140: `renderHeader() calls floatModWindow()`
- c0139 ..> c0140: `renderHeader() calls formatFilterLabel()`
- c0139 ..> c0140: `renderHeader() calls formatFreshness()`
- c0139 ..> c0140: `renderHeader() calls openModInTab()`
- c0139 ..> c0140: `renderHeader() calls stopMouseDown()`
- c0139 ..> c0140: `renderHeader() calls writeStorageJson()`
- c0139 ..> c0140: `renderHeaderIconButton() calls stopMouseDown()`
- c0139 ..> c0140: `renderLoadedBoard() calls clamp()`
- c0139 ..> c0140: `renderLoadedBoard() calls stopMouseDown()`
- c0139 ..> c0140: `renderOpenPlanRow() calls planRowBorderColor()`
- c0139 ..> c0140: `renderOpenPlanRow() calls planStatusColor()`
- c0139 ..> c0140: `renderOpenPlanRow() calls stopMouseDown()`
- c0139 ..> c0140: `renderPlanDetail() calls planStatusColor()`
- c0139 ..> c0140: `renderPlanDetail() calls stopMouseDown()`
- c0139 ..> c0140: `renderSegmentBar() calls segmentColor()`
- c0139 ..> c0140: `renderTaskRow() calls openTerminal()`
- c0139 ..> c0140: `renderTaskRow() calls programIcon()`
- c0139 ..> c0140: `renderTaskRow() calls stopMouseDown()`
- c0139 ..> c0140: `renderTaskRow() calls taskTitleColor()`
- c0139 ..> c0140: `renderWorkspaceBody() calls buildBoard()`
- c0139 ..> c0140: `renderWorkspaceBody() calls stopMouseDown()`
- c0139 ..> c0140: `renderWorkspaceStrip() calls stopMouseDown()`
- c0139 ..> c0140: `renderWorkspaceTabs() calls stopMouseDown()`
- c0139 ..> c0140: `resolveClaimSessions() calls isUuid()`
- c0139 ..> c0140: `resolveClaimSessions() calls parseSession()`
- c0139 ..> c0140: `resolveClaimSessions() calls runPool()`
- c0139 ..> c0140: `resolveClaimSessions() calls sessionPath()`
- c0139 ..> c0140: `resolveExecutable() calls resolveExecutablePath()`
- c0139 ..> c0140: `resolveExecutable() calls trimTrailingSlashes()`
- c0139 ..> c0140: `runForgetfulCli() calls buildForgetfulCommand()`
- c0139 ..> c0140: `runForgetfulCli() calls parseForgetfulJson()`
- c0139 ..> c0140: `saveCachedBoard() calls writeStorageJson()`
- c0139 ..> c0140: `selectPlan() calls writeStorageJson()`
- c0140 ..> c0001: `appendFleetNode() calls appendFleetNode()`
- c0140 ..> c0140: `accumulateTask() calls isUuid()`
- c0140 ..> c0140: `appendFleetNode() calls inferRole()`
- c0140 ..> c0140: `appendFleetNode() calls nextTreeLead()`
- c0140 ..> c0140: `appendFleetNode() calls readTermReport()`
- c0140 ..> c0140: `appendFleetNode() calls readTermStatus()`
- c0140 ..> c0140: `applyClaimLinks() calls collectPlanTaskClaims()`
- c0140 ..> c0140: `applyClaimLinks() calls selectSinglePlanClaim()`
- c0140 ..> c0140: `applyTaskHints() calls isNotDoneTaskState()`
- c0140 ..> c0140: `buildBoard() calls buildPlanAgentTree()`
- c0140 ..> c0140: `buildBoard() calls buildSegments()`
- c0140 ..> c0140: `buildBoard() calls correlate()`
- c0140 ..> c0140: `buildBoard() calls isOpenPlan()`
- c0140 ..> c0140: `buildBoard() calls isUuid()`
- c0140 ..> c0140: `buildBoard() calls pickDefaultOpenPlanId()`
- c0140 ..> c0140: `buildBoard() calls shortExternalRef()`
- c0140 ..> c0140: `buildBoard() calls sortPlans()`
- c0140 ..> c0140: `buildBoard() calls summarizeTasks()`
- c0140 ..> c0140: `buildForgetfulCommand() calls trimTrailingSlashes()`
- c0140 ..> c0140: `buildForgetfulCommand() calls validateForgetfulExecutable()`
- c0140 ..> c0140: `buildForgetfulCommand() calls validateSafeString()`
- c0140 ..> c0140: `buildForgetfulCommand() calls validateServerUrl()`
- c0140 ..> c0140: `buildForgetfulConfig() calls validateForgetfulExecutable()`
- c0140 ..> c0140: `buildForgetfulConfig() calls validateSafeString()`
- c0140 ..> c0140: `buildForgetfulConfig() calls validateServerUrl()`
- c0140 ..> c0140: `buildSortedFleet() calls appendFleetNode()`
- c0140 ..> c0140: `buildSortedFleet() calls resolveLiveParentAddress()`
- c0140 ..> c0140: `collectPlanTaskClaims() calls readAssignedAgent()`
- c0140 ..> c0140: `collectPlanTaskClaims() calls recordTaskClaim()`
- c0140 ..> c0140: `collectPlanTaskClaims() calls resolveSessionMember()`
- c0140 ..> c0140: `correlate() calls applyClaimLinks()`
- c0140 ..> c0140: `correlate() calls applyNameGuesses()`
- c0140 ..> c0140: `correlate() calls applyTaskHints()`
- c0140 ..> c0140: `correlate() calls applyWorktreeLinks()`
- c0140 ..> c0140: `correlate() calls indexOpenPlans()`
- c0140 ..> c0140: `correlate() calls propagateDownward()`
- c0140 ..> c0140: `correlate() calls propagateUpward()`
- c0140 ..> c0140: `discoverWorkspaces() calls buildSortedFleet()`
- c0140 ..> c0140: `discoverWorkspaces() calls groupTerminalsByWorkspace()`
- c0140 ..> c0140: `discoverWorkspaces() calls normalizeTrustedWorkspaces()`
- c0140 ..> c0140: `dockModRight() calls findSplitTargetPane()`
- c0140 ..> c0140: `dockModRight() calls resolveActiveTabId()`
- c0140 ..> c0140: `extractForgetfulSection() calls parseTomlHeader()`
- c0140 ..> c0140: `extractForgetfulSection() calls parseTomlValue()`
- c0140 ..> c0140: `extractForgetfulSection() calls stripTomlComment()`
- c0140 ..> c0140: `floatModWindow() calls resolveActiveTabId()`
- c0140 ..> c0140: `groupTerminalsByWorkspace() calls inferMachine()`
- c0140 ..> c0140: `groupTerminalsByWorkspace() calls resolveWorkspaceForTerm()`
- c0140 ..> c0140: `groupTerminalsByWorkspace() calls trimTrailingSlashes()`
- c0140 ..> c0140: `indexOpenPlans() calls recordPlanIndexEntry()`
- c0140 ..> c0140: `inferRole() calls inferRoleFromArgv()`
- c0140 ..> c0140: `normalizeTrustedWorkspaces() calls trimTrailingSlashes()`
- c0140 ..> c0140: `parseForgetfulJson() calls tryParseForgetfulObject()`
- c0140 ..> c0140: `parseForgetfulToml() calls buildForgetfulConfig()`
- c0140 ..> c0140: `parseForgetfulToml() calls extractForgetfulSection()`
- c0140 ..> c0140: `pickTransport() calls isLoopbackHost()`
- c0140 ..> c0140: `pickTransport() calls validateServerUrl()`
- c0140 ..> c0140: `recordPlanIndexEntry() calls extractIssueKey()`
- c0140 ..> c0140: `recordPlanIndexEntry() calls isNotDoneTaskState()`
- c0140 ..> c0140: `recordPlanIndexEntry() calls worktreeSlug()`
- c0140 ..> c0140: `recordTaskClaim() calls isLiveTaskState()`
- c0140 ..> c0140: `resolveExecutablePath() calls trimTrailingSlashes()`
- c0140 ..> c0140: `resolveExecutablePath() calls validateForgetfulExecutable()`
- c0140 ..> c0140: `resolveExecutablePath() calls validateSafeString()`
- c0140 ..> c0140: `resolveLiveParentAddress() calls findNearestLiveAncestor()`
- c0140 ..> c0140: `resolveSessionMember() calls isUuid()`
- c0140 ..> c0140: `restBase() calls trimTrailingSlashes()`
- c0140 ..> c0140: `restBase() calls validateServerUrl()`
- c0140 ..> c0140: `sessionPath() calls isUuid()`
- c0140 ..> c0140: `sessionPath() calls trimTrailingSlashes()`
- c0140 ..> c0140: `sortWorkspaceTerms() calls inferRole()`
- c0140 ..> c0140: `stripTomlComment() calls stepTomlQuote()`
- c0140 ..> c0140: `summarizeTasks() calls accumulateTask()`
- c0140 ..> c0140: `targetSignature() calls restBase()`
- c0140 ..> c0140: `validateForgetfulExecutable() calls validateSafeString()`
- c0140 ..> c0140: `validateServerUrl() calls isLoopbackHost()`
- c0140 ..> c0140: `validateServerUrl() calls validateSafeString()`
- c0140 ..> c0140: `workspaceKey() calls trimTrailingSlashes()`
- c0141 ..> c0009: `enter() calls run()`
- c0141 ..> c0143: `enter() calls _attach_command()`
- c0141 ..> c0143: `how_to_attach() calls _attach_command()`
- c0141 ..> c0147: `type in __init__`
- c0141 ..> c0153: `enter() constructs FactoryError`
- c0142 ..> c0154: `absent() calls executable_path()`
- c0142 ..> c0155: `install() calls no_installer()`
- c0143 ..> c0078: `_attach_command() calls quote()`
- c0144 ..> c0009: `enter() calls run()`
- c0144 ..> c0153: `enter() constructs FactoryError`
- c0145 ..> c0146: `describe() calls ubuntu_tmux()`
- c0145 ..> c0146: `install() calls ubuntu_tmux()`
- c0145 ..> c0153: `install() constructs FactoryError`
- c0145 ..> c0154: `absent() calls executable_path()`
- c0145 ..> c0155: `install() calls no_installer()`
- c0145 ..> c0155: `install() calls run_install()`
- c0147 ..> c0153: `validate() constructs FactoryError`
- c0147 ..> c0160: `validate() calls nonblank()`
- c0148 ..> c0147: `runtime_from_mapping() calls validate()`
- c0148 ..> c0147: `runtime_from_mapping() constructs RuntimeSettings`
- c0148 ..> c0147: `type in runtime_from_mapping`
- c0148 ..> c0153: `runtime_from_mapping() constructs FactoryError`
- c0150 ..> c0002: `__init__() calls __init__()`
- c0150 --|> c0153: `inherits`
- c0151 ..> c0009: `run_command() calls run()`
- c0151 ..> c0150: `run_command() constructs CommandFailed`
- c0151 ..> c0153: `run_command() constructs FactoryError`
- c0151 ..> c0162: `run_command() calls check_watch_stop()`
- c0152 ..> c0152: `find_secret() calls read_env_file()`
- c0155 ..> c0076: `install_locks() calls read()`
- c0155 ..> c0153: `check_uv() constructs FactoryError`
- c0155 ..> c0153: `install_locks() constructs FactoryError`
- c0155 ..> c0153: `no_installer() constructs FactoryError`
- c0155 ..> c0153: `require_manager() constructs FactoryError`
- c0155 ..> c0153: `run_install() constructs FactoryError`
- c0155 ..> c0153: `type in no_installer`
- c0155 ..> c0155: `check_uv() calls install_environment()`
- c0155 ..> c0155: `install_locks() calls sync_fingerprint()`
- c0155 ..> c0155: `run_install() calls install_environment()`
- c0155 ..> c0155: `runtime_ready() calls sync_fingerprint()`
- c0155 ..> c0157: `install_locks() calls write_new()`
- c0155 ..> c0159: `check_uv() calls run_owned()`
- c0155 ..> c0159: `run_install() calls run_owned()`
- c0155 ..> c0159: `runtime_ready() calls run_owned()`
- c0157 ..> c0002: `_generated_parent() calls close()`
- c0157 ..> c0002: `check_skill_file() calls close()`
- c0157 ..> c0003: `replace_generated_json() calls flush()`
- c0157 ..> c0003: `replace_generated_json() calls write()`
- c0157 ..> c0003: `write_new() calls write()`
- c0157 ..> c0074: `read_generated_json() calls load()`
- c0157 ..> c0153: `_generated_parent() constructs FactoryError`
- c0157 ..> c0153: `check_real_path() constructs FactoryError`
- c0157 ..> c0153: `check_skill_file() constructs FactoryError`
- c0157 ..> c0153: `read_generated_json() constructs FactoryError`
- c0157 ..> c0153: `write_definition() constructs FactoryError`
- c0157 ..> c0153: `write_new() constructs FactoryError`
- c0157 ..> c0157: `_generated_parent() calls check_real_path()`
- c0157 ..> c0157: `check_skill_file() calls check_real_path()`
- c0157 ..> c0157: `read_generated_json() calls _generated_parent()`
- c0157 ..> c0157: `remove_generated() calls _generated_parent()`
- c0157 ..> c0157: `replace_generated_json() calls _generated_parent()`
- c0157 ..> c0157: `write_definition() calls read_generated_json()`
- c0157 ..> c0157: `write_definition() calls write_json()`
- c0157 ..> c0157: `write_json() calls write_new()`
- c0157 ..> c0157: `write_new() calls check_real_path()`
- c0159 ..> c0002: `_close_capture_streams() calls close()`
- c0159 ..> c0002: `_terminate_owned_process() calls wait()`
- c0159 ..> c0153: `run_owned() constructs FactoryError`
- c0159 ..> c0159: `_terminate_owned_process() calls _close_capture_streams()`
- c0159 ..> c0159: `run_owned() calls _terminate_owned_process()`
- c0159 ..> c0162: `run_owned() calls check_watch_stop()`
- c0160 ..> c0153: `nonblank() constructs FactoryError`
- c0162 ..> c0033: `watch_stop_scope() calls reset()`
- c0162 ..> c0161: `watch_stop_scope() constructs WatchStop`
- c0163 ..> c0151: `_api() calls run_command()`
- c0163 ..> c0151: `check_ready() calls run_command()`
- c0163 ..> c0153: `check_ready() constructs FactoryError`
- c0163 ..> c0153: `create_label() constructs FactoryError`
- c0163 ..> c0153: `validate_source() constructs FactoryError`
- c0163 ..> c0163: `_comments() calls _api()`
- c0163 ..> c0163: `_ticket() calls _comments()`
- c0163 ..> c0163: `_ticket() calls _milestone()`
- c0163 ..> c0163: `check_access() calls _api()`
- c0163 ..> c0163: `create_label() calls _api()`
- c0163 ..> c0163: `list_labels() calls _api()`
- c0163 ..> c0163: `list_open() calls _api()`
- c0163 ..> c0163: `list_open() calls _ticket()`
- c0163 ..> c0163: `list_open() calls _validate_issue()`
- c0163 ..> c0164: `_api() calls _reason()`
- c0163 ..> c0164: `_comments() calls _malformed()`
- c0163 ..> c0164: `_validate_issue() calls _malformed()`
- c0163 ..> c0164: `check_access() calls _malformed()`
- c0163 ..> c0164: `create_label() calls _malformed()`
- c0163 ..> c0164: `list_labels() calls _malformed()`
- c0163 ..> c0164: `list_open() calls _malformed()`
- c0163 ..> c0165: `list_labels() constructs Label`
- c0163 ..> c0165: `type in create_label`
- c0163 ..> c0165: `type in list_labels`
- c0163 ..> c0166: `_api() constructs SourceReadError`
- c0163 ..> c0167: `_ticket() constructs Ticket`
- c0163 ..> c0167: `type in _ticket`
- c0163 ..> c0167: `type in list_open`
- c0163 ..> c0168: `type in _api`
- c0163 ..> c0168: `type in _comments`
- c0163 ..> c0168: `type in _ticket`
- c0163 ..> c0168: `type in _validate_issue`
- c0163 ..> c0168: `type in check_access`
- c0163 ..> c0168: `type in create_label`
- c0163 ..> c0168: `type in list_labels`
- c0163 ..> c0168: `type in list_open`
- c0163 ..> c0168: `type in validate_source`
- c0164 ..> c0166: `_malformed() constructs SourceReadError`
- c0164 ..> c0166: `type in _malformed`
- c0164 ..> c0168: `type in _malformed`
- c0166 ..> c0002: `__init__() calls __init__()`
- c0166 --|> c0153: `inherits`
- c0167 --> c0168: `field source`
- c0169 ..> c0165: `type in create_label`
- c0169 ..> c0165: `type in list_labels`
- c0169 ..> c0167: `type in list_open`
- c0169 ..> c0168: `type in check_access`
- c0169 ..> c0168: `type in create_label`
- c0169 ..> c0168: `type in list_labels`
- c0169 ..> c0168: `type in list_open`
- c0169 ..> c0168: `type in validate_source`
- c0170 ..> c0151: `origin() calls run_command()`
- c0170 ..> c0153: `origin() constructs FactoryError`
- c0170 ..> c0171: `origin() calls _resolve_repository()`
- c0171 ..> c0153: `_resolve_repository() constructs FactoryError`
- c0172 ..> c0003: `ensure() calls write()`
- c0172 ..> c0078: `_network_git() calls quote()`
- c0172 ..> c0094: `begin_cleanup_cycle() calls clear()`
- c0172 ..> c0151: `_dispose() calls run_command()`
- c0172 ..> c0151: `_network_git() calls run_command()`
- c0172 ..> c0151: `_read_git() calls run_command()`
- c0172 ..> c0151: `ensure() calls run_command()`
- c0172 --> c0153: `field cleanup_defaults`
- c0172 ..> c0153: `ensure() constructs FactoryError`
- c0172 ..> c0162: `ensure() calls check_watch_stop()`
- c0172 ..> c0172: `_disposal_state() calls _repository_entries()`
- c0172 ..> c0172: `_disposal_state() calls _validate_disposal_origin()`
- c0172 ..> c0172: `_disposal_state() calls _validate_disposal_path()`
- c0172 ..> c0172: `_disposal_state() calls _validate_disposal_refs()`
- c0172 ..> c0172: `_disposal_state() calls _validate_registered_worktree()`
- c0172 ..> c0172: `_dispose() calls _disposal_state()`
- c0172 ..> c0172: `_dispose() calls _network_git()`
- c0172 ..> c0172: `_dispose() calls _network_read()`
- c0172 ..> c0172: `_dispose() calls _read_git()`
- c0172 ..> c0172: `_dispose() calls _repository_entries()`
- c0172 ..> c0172: `_dispose() calls _verify_local_ref_absent()`
- c0172 ..> c0172: `_inspect() calls _read_git()`
- c0172 ..> c0172: `_inspect() calls _repository_entries()`
- c0172 ..> c0172: `_inspect() calls _validate_registered_worktree()`
- c0172 ..> c0172: `_network_git() calls _read_git()`
- c0172 ..> c0172: `_network_read() calls _network_git()`
- c0172 ..> c0172: `_remote_default() calls _network_read()`
- c0172 ..> c0172: `_repository_entries() calls _read_git()`
- c0172 ..> c0172: `_validate_common_directory() calls _read_git()`
- c0172 ..> c0172: `_validate_disposal_origin() calls _read_git()`
- c0172 ..> c0172: `_validate_disposal_path() calls _read_git()`
- c0172 ..> c0172: `_validate_disposal_refs() calls _read_git()`
- c0172 ..> c0172: `_validate_disposal_refs() calls _remote_default()`
- c0172 ..> c0172: `_validate_registered_worktree() calls _validate_common_directory()`
- c0172 ..> c0172: `_validate_registered_worktree() calls _validate_registration()`
- c0172 ..> c0172: `_validate_registered_worktree() calls _validate_target_identity()`
- c0172 ..> c0172: `_validate_target_identity() calls _read_git()`
- c0172 ..> c0172: `_verify_local_ref_absent() calls _read_git()`
- c0172 ..> c0172: `_verify_removed() calls _repository_entries()`
- c0172 ..> c0172: `dispose() calls _dispose()`
- c0172 ..> c0172: `ensure() calls _inspect()`
- c0172 ..> c0172: `inspect() calls _inspect()`
- c0172 ..> c0172: `repository_identity() calls _read_git()`
- c0172 ..> c0172: `target_branch() calls _read_git()`
- c0172 ..> c0172: `verify_removed() calls _verify_removed()`
- c0172 ..> c0173: `_repository_entries() calls _worktree_entries()`
- c0172 ..> c0175: `_disposal_state() constructs WorktreeProblem`
- c0172 ..> c0175: `_dispose() constructs WorktreeProblem`
- c0172 ..> c0175: `_inspect() constructs WorktreeProblem`
- c0172 ..> c0175: `_network_read() constructs WorktreeProblem`
- c0172 ..> c0175: `_repository_entries() constructs WorktreeProblem`
- c0172 ..> c0175: `_validate_common_directory() constructs WorktreeProblem`
- c0172 ..> c0175: `_validate_disposal_origin() constructs WorktreeProblem`
- c0172 ..> c0175: `_validate_disposal_path() constructs WorktreeProblem`
- c0172 ..> c0175: `_validate_disposal_refs() constructs WorktreeProblem`
- c0172 ..> c0175: `_validate_registration() constructs WorktreeProblem`
- c0172 ..> c0175: `_validate_target_identity() constructs WorktreeProblem`
- c0172 ..> c0175: `_verify_local_ref_absent() constructs WorktreeProblem`
- c0172 ..> c0175: `_verify_removed() constructs WorktreeProblem`
- c0172 ..> c0175: `dispose() constructs WorktreeProblem`
- c0172 ..> c0176: `_read_git() constructs WorktreeReadError`
- c0172 ..> c0176: `ensure() constructs WorktreeReadError`
- c0172 ..> c0176: `inspect() constructs WorktreeReadError`
- c0172 ..> c0176: `repository_identity() constructs WorktreeReadError`
- c0172 ..> c0176: `target_branch() constructs WorktreeReadError`
- c0172 ..> c0176: `verify_removed() constructs WorktreeReadError`
- c0175 ..> c0002: `__init__() calls __init__()`
- c0175 --|> c0153: `inherits`
- c0176 --|> c0153: `inherits`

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
- Type12: `Path | None`
- Type13: `float | None`
- Type14: `tuple[str, tuple[int, int] | None]`
- Type15: `tuple[int, int] | None`
- Type16: `Callable[[str | None, dict], None]`
- Type17: `Callable[[str | None], None]`
- Type18: `Callable[[], None]`
- Type19: `tuple[bytes, int]`
- Type20: `tuple[bool, bool]`
- Type21: `tuple[bool, Path | None]`
- Type22: `Iterable[str | None]`
- Type23: `Path | str | None`
- Type24: `str | Path | None`
- Type25: `Mapping[str, str] | None`
- Type26: `_ConnectProcess | None`
- Type27: `asyncio.Lock | None`
- Type28: `asyncio.AbstractEventLoop | None`
- Type29: `asyncio.StreamReader | None`
- Type30: `dict[str, Any]`
- Type31: `tuple[bool, Any]`
- Type32: `dict[str, Any] | None`
- Type33: `str | Path`
- Type34: `tuple[int, list[dict[str, Any]]]`
- Type35: `tuple[int, set[str], list[dict[str, Any]]]`
- Type36: `AsyncIterator[dict[str, Any]]`
- Type37: `Callable[[], Coroutine[Any, Any, T]]`
- Type38: `dict[str, str | int]`
- Type39: `list[dict[str, Any]]`
- Type40: `tuple[str, ...]`
- Type41: `tuple[Path, ...]`
- Type42: `Mapping[str, str]`
- Type43: `tuple[tuple[str, ...], tuple[Path, ...]]`
- Type44: `tuple[str | None, str | None]`
- Type45: `tuple[str, str]`
- Type46: `tuple[Path | None, Path | None]`
- Type47: `tuple[Path, Path, Path | None]`
- Type48: `tuple[str, dict | None]`
- Type49: `tuple[int, bool] | None`
- Type50: `Callable[[], None] | None`
- Type51: `tuple[subprocess.Popen, int, int, int]`
- Type52: `tuple[int, bool]`
- Type53: `dict[str, object]`
- Type54: `tuple[Path, str]`
- Type55: `tuple[str, dict | None, str | None, str | None, bool]`
- Type56: `tuple[Path, Path, str]`
- Type57: `tuple[bool, str | None]`
- Type58: `list[str] | None`
- Type59: `tuple[int, str, str]`
- Type60: `asyncio.Task[None] | None`
- Type61: `HerdrClient | None`
- Type62: `HerdrTarget | None`
- Type63: `EventLogTailer | None`
- Type64: `HerdrError | None`
- Type65: `tuple[dict[str, str], str, str, list[str]]`
- Type66: `asyncio.Task[bytes] | None`
- Type67: `tuple[int | None, str | None]`
- Type68: `tuple[Path, Path, EventLogTailer]`
- Type69: `FactoryError | None`
- Type70: `Callable[[ForgetfulConnection, str | None], dict[str, str]]`
- Type71: `Callable[[ForgetfulConnection], list[str]]`
- Type72: `dict[tuple[str, Path], list[str]]`
- Type73: `bool | None`
- Type74: `list[str | None]`
- Type75: `Sequence[str | None]`
- Type76: `dict[str, Path]`
- Type77: `tuple[str, str | None, str | None, str, str | None, str | None]`
- Type78: `dict[str, bytes]`
- Type79: `dict[Path, None]`
- Type80: `frozenset[tuple[int, int]]`
- Type81: `Callable[[str], bool]`
- Type82: `Callable[[str], None]`
- Type83: `tuple[str, ...] | list[str]`
- Type84: `socket.socket | None`
- Type85: `DiscordSettings | None`
- Type86: `RuntimeSettings | None`
- Type87: `AgentShellOwner | HerdrForemanOwner`
- Type88: `tuple[str | None, ...]`
- Type89: `tuple[str | None, ...] | Callable[[], tuple[str | None, ...]]`
- Type90: `DiscordLink | None`
- Type91: `bytes | None`
- Type92: `tuple[str | None, ...] | list[str]`
- Type93: `tuple[FactoryConfiguration, InitialAgentChoices]`
- Type94: `list[Path] | None`
- Type95: `ForgetfulConnection | None`
- Type96: `list[str] | tuple[str, ...]`
- Type97: `int | dict`
- Type98: `list[str | None] | None`
- Type99: `int | dict | str`
- Type100: `WatchLog | None`
- Type101: `BaseException | None`
- Type102: `Callable[[WatchLog], None]`
- Type103: `FactoryConfiguration | None`
- Type104: `tuple[int, int]`
- Type105: `Iterator[PlainWatchObservation | None]`
- Type106: `tuple[RepositoryReference, ...]`
- Type107: `tuple[int, ...] | None`
- Type108: `'CleanupSet'`
- Type109: `ChatChannel | None`
- Type110: `dict[int, int]`
- Type111: `tuple | None`
- Type112: `dict[str, set[int]]`
- Type113: `tuple[dict, dict] | None`
- Type114: `dict[int, list[dict]]`
- Type115: `list[dict] | None`
- Type116: `list[CompletedWork] | None`
- Type117: `CleanupState | None`
- Type118: `Callable[[str], str]`
- Type119: `Callable[[ForgetfulConnection], Sequence[ToolInstaller]]`
- Type120: `Callable[[list[str]], None]`
- Type121: `Callable[[str, str], bool]`
- Type122: `dict[str, RepositoryReference]`
- Type123: `dict[TicketSource, tuple[Label, ...]]`
- Type124: `Callable[[], FactoryConfiguration | None]`
- Type125: `tuple[ToolInstaller | None, str | None]`
- Type126: `tuple[list[dict], list[dict]]`
- Type127: `tuple[Ticket, dict] | None`
- Type128: `Ticket | None`
- Type129: `tuple[int, ...]`
- Type130: `Callable[[], Launch]`
- Type131: `Callable[[], bool]`
- Type132: `Callable[[str, BaseException | None], None]`
- Type133: `tuple[set[str], bool]`
- Type134: `dict[TicketSource, tuple[Ticket, ...]]`
- Type135: `tuple[TicketSource, ...]`
- Type136: `tuple[Ticket, ...]`
- Type137: `dict[str, Ticket]`
- Type138: `BlockedWork | None`
- Type139: `tuple[Ticket, ...] | None`
- Type140: `dict[str, BlockedWork]`
- Type141: `dict[TicketSource, int]`
- Type142: `Callable[[], dict | None]`
- Type143: `tuple[Label, ...]`
- Type144: `list[tuple[int, str, str]]`
- Type145: `dict[str, list[str] | FactoryError]`
- Type146: `tuple[Path, list[dict]]`
- Type147: `tuple[Path, Path] | None`
- Type148: `tuple[Path, Path, dict | None]`

## Signature key

- Signature1: `resolveExecutable(workspace: unknown, config: unknown, machine: unknown, wsKey:
  unknown) unknown`
- Signature2: `runForgetfulCli(workspace: unknown, config: unknown, machine: unknown, exe: unknown,
  toolName: unknown, toolArgs: unknown) unknown`
- Signature3: `fetchViaHttp(active: unknown, wsKey: unknown, config: unknown, target: unknown, seq:
  unknown, spawnCx: unknown) unknown`
- Signature4: `fetchViaCli(active: unknown, wsKey: unknown, config: unknown, target: unknown, seq:
  unknown, spawnCx: unknown) unknown`
- Signature5: `loadWorkspaceState(active: unknown, wsKey: unknown, seq: unknown, spawnCx: unknown)
  unknown`
- Signature6: `refresh(cx: unknown, { manual = true, timer = false } = {}: unknown) unknown`
- Signature7: `selectPlan(active: unknown, wsKey: unknown, planModel: unknown, wide: unknown, cx:
  unknown) unknown`
- Signature8: `renderSpinner(t: unknown, id: unknown, size = 12: unknown, color = null: unknown)
  unknown`
- Signature9: `renderAgentStatus(t: unknown, status: unknown, spinnerId: unknown, compact = false:
  unknown) unknown`
- Signature10: `renderSegmentBar(t: unknown, segments: unknown, height = 4: unknown, pulsing =
  false: unknown) unknown`
- Signature11: `renderHeaderIconButton(t: unknown, id: unknown, iconPath: unknown, label: unknown,
  onClick: unknown) unknown`
- Signature12: `renderHeader(t: unknown, active: unknown, boardModel: unknown, overlayId: unknown,
  wide: unknown) unknown`
- Signature13: `renderClosedPlanRow(t: unknown, active: unknown, wsKey: unknown, model: unknown,
  selected: unknown, wide: unknown) unknown`
- Signature14: `renderOpenPlanRow(t: unknown, active: unknown, wsKey: unknown, model: unknown,
  selected: unknown, wide: unknown) unknown`
- Signature15: `renderAgentRow(t: unknown, agent: unknown, paneList: unknown, agentList: unknown,
  showSource: unknown) unknown`
- Signature16: `renderTaskRow(t: unknown, planId: unknown, task: unknown, paneList: unknown,
  agentList: unknown) unknown`
- Signature17: `renderSectionHeading(t: unknown, label: unknown, countText = "": unknown) unknown`
- Signature18: `renderPlanDetail(t: unknown, model: unknown, paneList: unknown, agentList: unknown,
  wide: unknown) unknown`
- Signature19: `renderWorkspaceStrip(t: unknown, stripAgents: unknown, paneList: unknown, agentList:
  unknown) unknown`
- Signature20: `renderPlanListItems(t: unknown, active: unknown, wsKey: unknown, boardModel:
  unknown, paneList: unknown, agentList: unknown, wide: unknown) unknown`
- Signature21: `renderLoadedBoard(t: unknown, active: unknown, wsKey: unknown, boardModel: unknown,
  paneList: unknown, agentList: unknown, wide: unknown) unknown`
- Signature22: `renderWorkspaceBody(t: unknown, active: unknown, wsKey: unknown, boardModel:
  unknown, paneList: unknown, agentList: unknown, wide: unknown) unknown`
- Signature23: `validateSafeString(value: unknown, field: unknown, { allowLeadingDash = false } =
  {}: unknown) unknown`
- Signature24: `pickTransport(config: unknown, machine = null: unknown, forceCli = false: unknown)
  unknown`
- Signature25: `groupTerminalsByWorkspace(live: unknown, allByAddr: unknown, spaceById: unknown,
  allowedWorkspaces: unknown) unknown`
- Signature26: `appendFleetNode(term: unknown, depth: unknown, lines: unknown, childrenOf: unknown,
  seen: unknown, fleet: unknown) unknown`
- Signature27: `resolveLiveParentAddress(term: unknown, liveMembers: unknown, allByAddr: unknown)
  unknown`
- Signature28: `discoverWorkspaces(terminalList = []: unknown, spaceList = []: unknown,
  trustedWorkspaces = null: unknown) unknown`
- Signature29: `resolveExecutablePath(workspace: unknown, configured: unknown, userHome = "":
  unknown) unknown`
- Signature30: `buildForgetfulCommand(workspace: unknown, config: unknown, toolName: unknown,
  toolArgs: unknown, resolvedExe: unknown) unknown`
- Signature31: `recordPlanIndexEntry(plan: unknown, tasks: unknown, slugCounts: unknown, slugPlan:
  unknown, issuePlans: unknown, taskToPlan: unknown) unknown`
- Signature32: `resolveSessionMember(rawAgent: unknown, sessions: unknown, byAddr: unknown, byName:
  unknown, machine: unknown) unknown`
- Signature33: `recordTaskClaim(planId: unknown, task: unknown, member: unknown, taskAgents:
  unknown, claimsByAddr: unknown) unknown`
- Signature34: `collectPlanTaskClaims({ planId, tasks, sessions, byAddr, byName, machine,
  taskAgents, claimsByAddr, }: unknown) unknown`
- Signature35: `applyClaimLinks(openPlans: unknown, tasksByPlan: unknown, sessions: unknown, byAddr:
  unknown, byName: unknown, machine: unknown) unknown`
- Signature36: `applyNameGuesses(nonRoots: unknown, issuePlans: unknown, taskToPlan: unknown, links:
  unknown) unknown`
- Signature37: `applyTaskHints(nonRoots: unknown, tasksByPlan: unknown, links: unknown,
  claimsByAddr: unknown, taskAgents: unknown) unknown`
- Signature38: `correlate({ fleet = [], openPlans = [], tasksByPlan = {}, sessions = new Map(),
  machine = null, } = {}: unknown) unknown`
- Signature39: `buildBoard({ plans = [], tasksByPlan = {}, fleet = [], sessions = new Map(), machine
  = null, showAll = false, requestedOpenPlanId = undefined, wide = true, } = {}: unknown) unknown`
- Signature40: `tickAction(now: unknown, { hidden = false, loading = false, loadStartedAt = 0,
  lastFetchAt = 0, transport = "cli", } = {}: unknown) unknown`
- Signature41: `openTerminal(address: unknown, { paneList = panes(), agentList = agents() } = {}:
  unknown) unknown`
- Signature42: `dockModRight({ overlayId = null, focusInfo = focused(), paneList = panes(),
  spaceList = spaces(), } = {}: unknown) unknown`
- Signature43: `openModInTab({ overlayId = null, paneList = panes(), spaceList = spaces(), } = {}:
  unknown) unknown`
- Signature44: `floatModWindow({ focusInfo = focused(), paneList = panes(), spaceList = spaces(), }
  = {}: unknown) unknown`
- Signature45: `+interact(session: unknown, reader: unknown, reply: unknown, name: unknown,
  deadlines: unknown, persistent: unknown, startup_warning: unknown, replies: unknown) None`
- Signature46: `+send_line(session: unknown, line: unknown, reply: unknown, deadlines: unknown,
  persistent: unknown) bool`
- Signature47: `+open_session(state: unknown, shell: unknown, resources_type: unknown, config:
  unknown, reply: unknown, opened: unknown) None`
- Signature48: `+replace_failed_exit_task(state: unknown, exit_task: unknown, session: unknown,
  config: unknown, reply: unknown, failed: unknown) unknown`
- Signature49: `+supervise_session(state: unknown, reader: unknown, config: unknown, reply: unknown)
  None`
- Signature50: `-_remove_control_socket(server: unknown, endpoint: unknown, socket_identity:
  unknown) None`
- Signature51: `-_cleanup(server: unknown, endpoint: unknown, socket_identity: unknown, observer:
  unknown, disconnected: unknown) None`
- Signature52: `+main(workspace: unknown, python: unknown, directory: unknown, endpoint: unknown,
  handover: unknown) unknown`
- Signature53: `-__init__(workspace: Path, python: str, deadlines: AgentShellLifecycleDeadlines,
  host: SessionHost) unknown`
- Signature54: `+start_owner(workspace: Path, python: str, environment: dict, launch: dict,
  deadlines: AgentShellLifecycleDeadlines, host: SessionHost) dict`
- Signature55: `-__init__(python: str, environment: dict[str, str] | None, resources: dict | None,
  prompt: str | None, cwd: str | None, model: str | None, effort: str | None, deadlines:
  AgentShellLifecycleDeadlines, host: SessionHost, channel: Channel, replies: bool, output:
  Callable[[str], None] | None) unknown`
- Signature56: `+maybe_signal_compaction(payload: dict, conv_id: object, events_file: str | None,
  append_event: Callable[[str | None, dict], None]) None`
- Signature57: `+start_compacting(state: AgyPtyCompactionState, emit_working: Callable[[str | None],
  None], transcript_path: Path | None) None`
- Signature58: `+maybe_trigger_child_compact(pending_to_master: bytearray, state:
  AgyPtyCompactionState, emit_working: Callable[[str | None], None]) None`
- Signature59: `-__init__(workspace: Path | str | None, session: str | None, hc_executable: str |
  Path | None, env: Mapping[str, str] | None, request_timeout: float) None`
- Signature60: `-_build_run_params(argv: Sequence[str], cwd: str | Path, env: dict[str, str] | None,
  name: str | None, labels: dict[str, str] | None, parent: str | None, no_parent: bool, no_notify:
  bool) dict[str, Any]`
- Signature61: `+run_terminal(argv: Sequence[str], cwd: str | Path, env: dict[str, str] | None,
  name: str | None, labels: dict[str, str] | None, parent: str | None, no_parent: bool, no_notify:
  bool) HerdrTarget`
- Signature62: `+send_text(target: HerdrTarget, text: str, force: bool, if_status: str | None, wait:
  bool, wait_timeout: float | None, caller: str | None) dict[str, Any]`
- Signature63: `+run_terminal_sync(argv: Sequence[str], cwd: str | Path, env: dict[str, str] | None,
  name: str | None, labels: dict[str, str] | None, parent: str | None, no_parent: bool, no_notify:
  bool) HerdrTarget`
- Signature64: `+send_text_sync(target: HerdrTarget, text: str, force: bool, if_status: str | None,
  wait: bool, timeout: float | None, caller: str | None) dict[str, Any]`
- Signature65: `-_resolve_agent_type(explicit_harness: object, default_harness: str | None,
  explicit_model: object, default_model: str | None) str | None`
- Signature66: `-_resolve_model_and_effort(raw: dict, same_as_default: bool, default_model: str |
  None, default_effort: str | None) tuple[str | None, str | None]`
- Signature67: `-_load_role_dir(role_dir: Path, environment: Mapping[str, str], require_model: bool,
  agent_json_path: Path | None) RoleDefinition`
- Signature68: `-_probe_hc_terminal(workspace: Path, terminal_id: str, environment: Mapping[str,
  str], session: str | None) dict | None`
- Signature69: `-_inspect_previous_terminal(workspace: Path, prev_tid: str, environment:
  Mapping[str, str], session: str | None) tuple[str, dict | None]`
- Signature70: `-_verify_parent_record(workspace: Path, parent_tid: str, core_id: object,
  environment: Mapping[str, str]) tuple[int, bool] | None`
- Signature71: `-_lookup_parent_terminal_policy(workspace: Path, environment: Mapping[str, str],
  current_snapshot: dict | None, expected_core_id: str | None) tuple[int, bool] | None`
- Signature72: `-_record_terminal_policy(workspace: Path, environment: Mapping[str, str], depth:
  int, can_delegate: bool, role_name: str, session_id: str, hc_snapshot: dict | None) None`
- Signature73: `-_scoped_environment(base_env: Mapping[str, str], workspace: Path, role:
  RoleDefinition, launch_cwd: Path, session_id: str, child_depth: int, is_root: bool, events_file:
  str | None, osc_target: str | None, session_file: str | None) dict[str, str]`
- Signature74: `-_role_guidance_text(role: RoleDefinition, launch_cwd: Path,
  include_local_agents_md: bool, include_append_system: bool, child_reporting: str | None) str`
- Signature75: `-_prompt_with_skills(role: RoleDefinition, launch_cwd: Path, prompt: str | None,
  child_reporting: str | None) str | None`
- Signature76: `-_append_pi_isolation_flags(command: list[str], role: RoleDefinition, launch_cwd:
  Path, env: dict[str, str]) None`
- Signature77: `-_build_pi_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path, env:
  dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None,
  child_reporting: str | None) list[str]`
- Signature78: `-_build_claude_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path, env:
  dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None,
  child_reporting: str | None) list[str]`
- Signature79: `-_build_codex_command(role: RoleDefinition, launch_cwd: Path, _hook_dir: Path, _env:
  dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None,
  child_reporting: str | None) list[str]`
- Signature80: `-_prepare_opencode_config(role: RoleDefinition, launch_cwd: Path, plugin: Path, env:
  dict[str, str], child_reporting_file: Path | None) str`
- Signature81: `-_build_opencode_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path,
  env: dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str |
  None, child_reporting: str | None) list[str]`
- Signature82: `-_build_antigravity_command(role: RoleDefinition, launch_cwd: Path, hook_dir: Path,
  env: dict[str, str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str |
  None, child_reporting: str | None) list[str]`
- Signature83: `-_run_subprocess(command: list[str], cwd: Path, env: dict[str, str], role_name: str,
  on_ready: Callable[[], None] | None) int`
- Signature84: `-_read_pty_master(master: int, stdout_fd: int, state: AgyPtyCompactionState,
  emit_idle: Callable[[], None]) bool`
- Signature85: `-_read_pty_stdin(stdin_fd: int, pending_to_master: bytearray, state:
  AgyPtyCompactionState, emit_working: Callable[[str | None], None]) bool`
- Signature86: `-_maybe_fire_pty_ready(on_ready: Callable[[], None] | None, ready_fired: bool,
  ready_deadline: float, process: subprocess.Popen) bool`
- Signature87: `-_should_stop_pty(process: subprocess.Popen, pending_to_master: bytearray, master:
  int) bool`
- Signature88: `-_pump_agy_pty_step(master: int, stdin_fd: int, stdout_fd: int, pending_to_master:
  bytearray, stdin_open: bool, state: AgyPtyCompactionState, emit_working: Callable[[str | None],
  None], emit_idle: Callable[[], None], wait_step: float) tuple[bool, bool]`
- Signature89: `-_pump_agy_pty(process: subprocess.Popen, master: int, stdin_fd: int, stdout_fd:
  int, state: AgyPtyCompactionState, on_ready: Callable[[], None] | None) tuple[int, bool]`
- Signature90: `-_run_agy_pty(command: list[str], cwd: Path, env: dict[str, str], role_name: str,
  osc_target: str | None, on_ready: Callable[[], None] | None, compact_signal: Path | None,
  compact_meta: Path | None) int`
- Signature91: `-_resolve_current_depth(resolved_ws: Path, effective_env: Mapping[str, str],
  current_tid: str, current_hc_snapshot: dict | None, hc_parent_id: str | None, expected_core: str |
  None) int`
- Signature92: `-_resolve_delegation_depth(resolved_ws: Path, effective_env: Mapping[str, str],
  is_root: bool, current_tid: str, current_hc_snapshot: dict | None, hc_parent_id: str | None,
  expected_core: str | None) int`
- Signature93: `-_check_previous_terminal_liveness(resolved_ws: Path, resume_id: str, saved_session:
  dict, current_tid: str, effective_env: Mapping[str, str]) None`
- Signature94: `-_validate_resumed_session(resolved_ws: Path, resume_id: str | None, saved_session:
  dict | None, role: RoleDefinition, current_tid: str, effective_env: Mapping[str, str]) None`
- Signature95: `-_resolve_launch_cwd(cwd: Path | None, resume_id: str | None, saved_session: dict |
  None, role: RoleDefinition, resolved_ws: Path) Path`
- Signature96: `-_write_initial_session_record(resolved_ws: Path, session_id: str, resume_id: str |
  None, saved_session: dict | None, role: RoleDefinition, launch_cwd: Path, current_tid: str,
  current_hc_snapshot: dict | None) tuple[Path, str]`
- Signature97: `-_build_post_spawn_ready_callback(role: RoleDefinition, events_path: str | None,
  osc_target: str | None, session_id: str, prompt: str | None) Callable[[], None] | None`
- Signature98: `-_execute_role_command(role: RoleDefinition, launch_cwd: Path, child_env: dict[str,
  str], auto_approve: bool, native_session_id: str, is_resume: bool, prompt: str | None,
  events_path: str | None, osc_target: str | None, session_id: str, child_reporting: str | None)
  int`
- Signature99: `-_prepare_locked_session(resolved_ws: Path, session_id: str, resume_id: str | None,
  role: RoleDefinition, cwd: Path | None, current_tid: str, current_hc_snapshot: dict | None,
  effective_env: Mapping[str, str]) tuple[Path, Path, str]`
- Signature100: `+launch_role(role_arg: str, workspace: Path | None, cwd: Path | None, auto_approve:
  bool, events_file: str | None, resume_id: str | None, prompt: str | None, root: bool, environment:
  Mapping[str, str]) int`
- Signature101: `-_handle_claude_hook(payload: dict, events_file: str | None, osc_target: str |
  None, session_file: str | None) None`
- Signature102: `-_handle_codex_hook(payload: dict, events_file: str | None, osc_target: str | None,
  session_file: str | None) None`
- Signature103: `-_handle_antigravity_hook(payload: dict, events_file: str | None, osc_target: str |
  None, session_file: str | None) str`
- Signature104: `-_run_discovery(command: list[str], cwd: Path, environment: Mapping[str, str],
  harness: str, term_grace: float, input_data: str | None, timeout: float) tuple[int, str, str]`
- Signature105: `+list_native_models(harness: str, cwd: Path, environment: Mapping[str, str],
  term_grace: float) list[str]`
- Signature106: `-__init__(workspace: Path, python: str, deadlines: AgentShellLifecycleDeadlines,
  host: SessionHost) None`
- Signature107: `-_spawn_foreman_target(argv: list[str], launch_cwd: str, session_name: str, labels:
  dict[str, str], disconnected: asyncio.Task[bytes]) HerdrTarget`
- Signature108: `-_complete_handover(writer: asyncio.StreamWriter, disconnected:
  asyncio.Task[bytes]) None`
- Signature109: `-_cleanup(server: unknown, endpoint: Path, socket_identity: unknown, disconnected:
  asyncio.Task[bytes] | None) None`
- Signature110: `+start_herdr_owner(workspace: Path, python: str, environment: dict[str, str],
  launch: dict, deadlines: AgentShellLifecycleDeadlines, host: SessionHost) dict`
- Signature111: `+subprocess_popen_owner(workspace: Path, python: str, child_fd: int, log: unknown,
  environment: dict[str, str]) unknown`
- Signature112: `+main(workspace: Path, python: str, directory: Path, endpoint: Path, handover:
  socket.socket) None`
- Signature113: `+foreman_argv(workspace: Path, python: str, environment: Mapping[str, str] | None,
  events_path: Path, cwd: str | None, prompt: str | None) list[str]`
- Signature114: `-__init__(workspace: Path, python: str, environment: dict[str, str] | None, prompt:
  str | None, cwd: str | None, deadlines: AgentShellLifecycleDeadlines, host: SessionHost, channel:
  Channel, replies: bool, output: Callable[[str], None] | None, **_unused_launch: object) None`
- Signature115: `-__init__(workspace: Path, term_grace: float, role_environment:
  Callable[[ForgetfulConnection, str | None], dict[str, str]], missing_tools:
  Callable[[ForgetfulConnection], list[str]], runtime_kind: str) unknown`
- Signature116: `+validate_setup(connection: ForgetfulConnection, include_home_system_prompt: bool,
  include_memory_extension: bool, foreman_agent_file: str | None) None`
- Signature117: `-_validate_role_catalog(connection: ForgetfulConnection, role_name: str, harness:
  str, model: str, label: str) None`
- Signature118: `-_validate_herdr_role_catalogs(choices: InitialAgentChoices, connection:
  ForgetfulConnection) None`
- Signature119: `+prepare_roles(choices: InitialAgentChoices, execution_enabled: bool, repositories:
  Sequence[str], connection: ForgetfulConnection) None`
- Signature120: `+validate_worker_models(choices: InitialAgentChoices, repositories: Sequence[str],
  connection: ForgetfulConnection) None`
- Signature121: `-_resolve_owner_and_research_choices(choices: unknown, foreman_harness: str,
  foreman_effort: str | None) tuple[str, str | None, str | None, str, str | None, str | None]`
- Signature122: `-_write_agent(name: unknown, agent_type: unknown, model: unknown, effort: unknown,
  description: unknown, children: unknown, resources: unknown) unknown`
- Signature123: `-_inherited_effort(harness: str, explicit_effort: str | None, fallback_harness:
  str, fallback_effort: str | None) str | None`
- Signature124: `+plan_update(directory: Path, include_agentshell: bool, include_pi_forgetful: bool)
  ResourceUpdate`
- Signature125: `-_validate_single_worker(configuration: InitialAgentChoices, role: str,
  allow_effortless: bool) None`
- Signature126: `-_validate_non_pi_research(configuration: InitialAgentChoices, owner_harness: str,
  effective_owner_effort: str | None) None`
- Signature127: `+validate_initial_agents(configuration: InitialAgentChoices, allow_non_pi_owners:
  bool) None`
- Signature128: `-__init__(settings: DiscordSettings, env_file: Path, explicit_env_file: bool, warn:
  Callable[[str], None], command: tuple[str, ...] | list[str], environment: Mapping[str, str],
  close_wait: float) unknown`
- Signature129: `+build_owner(workspace: Path, python: str, deadlines: DeadlinePolicy, runtime:
  RuntimeSettings | None) AgentShellOwner | HerdrForemanOwner`
- Signature130: `+build_tools(workspace: Path, connection: ForgetfulConnection, term_grace: float,
  runtime: RuntimeSettings | None, harnesses: tuple[str | None, ...], foreman_agent_file: str |
  None) unknown`
- Signature131: `+build_team(workspace: Path, term_grace: float, runtime: RuntimeSettings | None,
  foreman_agent_file: str | None) PiAgentTeam`
- Signature132: `+build_initialiser(workspace: Path, deadlines: DeadlinePolicy, runtime:
  RuntimeSettings | None, harnesses: tuple[str | None, ...] | Callable[[], tuple[str | None, ...]])
  InitialiseFactory`
- Signature133: `+build_watcher(python: str, config: FactoryConfiguration, workspace: Path,
  terminal: unknown, deadlines: DeadlinePolicy, observation: unknown, warn: Callable[[str], None],
  chat_interval: float, pi_output: Callable[[str], None] | None) WatchFactory`
- Signature134: `+prepare_foreman_launch(config: FactoryConfiguration, workspace: Path, complete:
  unknown, term_grace: float) unknown`
- Signature135: `+build_watch_status(workspace: Path, python: str, deadlines: DeadlinePolicy,
  runtime: RuntimeSettings | None) WatchStatus`
- Signature136: `+build_start_foreman(workspace: Path, python: str, deadlines: DeadlinePolicy,
  runtime: RuntimeSettings | None) StartForeman`
- Signature137: `-__init__(application: InitialiseFactory, args: argparse.Namespace, is_herdr: bool,
  active: list[str | None]) None`
- Signature138: `-_confirm_discovered_repositories(application: InitialiseFactory, workspace: Path)
  list[Path]`
- Signature139: `-_configure_new_factory(application: InitialiseFactory, workspace: Path, args:
  argparse.Namespace, paths: list[Path] | None, connection: ForgetfulConnection, home: str | None,
  runtime: RuntimeSettings | None, foreman_harness: str) tuple[FactoryConfiguration,
  InitialAgentChoices]`
- Signature140: `-_check_existing_connection(args: argparse.Namespace, existing:
  ForgetfulConnection, executable: str | None) None`
- Signature141: `-_connection(args: argparse.Namespace, workspace: Path, existing:
  ForgetfulConnection | None) ForgetfulConnection`
- Signature142: `-_prepare_foreman(application: unknown, connection: unknown, args: unknown,
  prepared: unknown) unknown`
- Signature143: `-_select_model(application: unknown, connection: unknown, home: str | None,
  requested: str | None, owner: str | None, harness: str, cwd: Path | None) str`
- Signature144: `-_select_project(application: InitialiseFactory, connection: ForgetfulConnection,
  workspace: Path) int`
- Signature145: `-_owner_choices(args: argparse.Namespace, choices: InitialAgentChoices)
  InitialAgentChoices`
- Signature146: `-_research_choices(args: argparse.Namespace, config: InitialAgentChoices)
  InitialAgentChoices`
- Signature147: `-_prompt_herdr_owner(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature148: `-_prompt_herdr_research(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature149: `-_prompt_herdr_coordinators(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown) InitialAgentChoices`
- Signature150: `-_prompt_coordinator_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, is_herdr: bool) InitialAgentChoices`
- Signature151: `-_foreman_memory_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, connection: ForgetfulConnection, is_herdr: bool) InitialAgentChoices`
- Signature152: `-_worker_choices(args: argparse.Namespace, config: InitialAgentChoices,
  discover_models: unknown, is_herdr: bool) InitialAgentChoices`
- Signature153: `-_complete_setup(application: InitialiseFactory, config: FactoryConfiguration,
  workspace: Path, login: bool, initial: bool) None`
- Signature154: `-_finish_existing_setup(application: InitialiseFactory, config:
  FactoryConfiguration, args: argparse.Namespace, workspace: Path, deadlines: DeadlinePolicy) int |
  dict`
- Signature155: `-_discover_worker_models(harness: unknown, role: unknown, application:
  InitialiseFactory, args: argparse.Namespace, workspace: Path, state: _InitialSetupState, is_herdr:
  bool, ensure_harness: unknown) unknown`
- Signature156: `-_validate_initial_model(application: InitialiseFactory, args: argparse.Namespace,
  choices: InitialAgentChoices, home: str | None, workspace: Path, state: _InitialSetupState,
  is_herdr: bool) FactoryConfiguration`
- Signature157: `-_finalize_initial_setup(application: InitialiseFactory, args: argparse.Namespace,
  config: FactoryConfiguration, workspace: Path, deadlines: DeadlinePolicy, memory_enabled: bool)
  int | dict`
- Signature158: `-_start_initial_setup(application: InitialiseFactory, args: argparse.Namespace,
  workspace: Path, paths: list[Path] | None, deadlines: DeadlinePolicy, runtime: RuntimeSettings |
  None, harnesses_holder: list[str | None] | None) int | dict`
- Signature159: `-_initialise_locked(args: argparse.Namespace, workspace: Path, deadlines:
  DeadlinePolicy) int | dict | str`
- Signature160: `-_launch_setup_foreman(application: unknown, config: unknown, workspace: unknown,
  args: unknown, deadlines: unknown) unknown`
- Signature161: `-_refresh_role_runtime(workspace: Path, is_herdr: bool, no_install: bool,
  term_grace: float) None`
- Signature162: `+update_resources(args: argparse.Namespace, workspace: Path, deadlines:
  DeadlinePolicy) None`
- Signature163: `-__init__(code: str, diagnostic: str, plan_id: int | None, plan_ids: tuple[int,
  ...] | None, task_ids: tuple[int, ...] | None, candidate_task_ids: tuple[int, ...] | None, paths:
  tuple[str, ...], cause: str | None) unknown`
- Signature164: `+send(subject: str, error: FactoryError, scope: str, code: str, retry: str,
  identities: unknown) None`
- Signature165: `-__init__(records: FactoryRecords, worktrees: Worktrees, receipts: CleanupReceipts,
  ticketing: Ticketing) unknown`
- Signature166: `-_finish_plans(done: list[CompletedWork], references: dict[str, set[int]], alerts:
  WatcherAlerts) bool`
- Signature167: `-_claim_indexes(inventory: list[dict], plans: list[dict], tasks: dict[int,
  list[dict]], identities: dict[str, str], alerts: WatcherAlerts) tuple[dict, dict] | None`
- Signature168: `-_dispose(work: CompletedWork, mapping: dict, claims: dict, references: dict,
  identities: dict[str, str], alerts: WatcherAlerts, report: unknown) bool`
- Signature169: `-_mapping_identity(plan_id: int, reference: str, mapping: dict, workspace: str |
  None) CleanupSet`
- Signature170: `+agree_definition_of_done(agreement: AgreementStore, config: FactoryConfiguration,
  ask: Callable[[str], str], say: Callable[[str], None]) bool`
- Signature171: `-__init__(planning: PlanStore, workspace: Path, config: FactoryConfiguration,
  repositories: LocalRepositories, forge: Forge, ticketing: Ticketing) unknown`
- Signature172: `-__init__(tracking: Ticketing, storage: ConfigurationStore, repositories:
  LocalRepositories, forge: Forge, team: AgentTeam, planning: PlanningSetup, tools:
  Callable[[ForgetfulConnection], Sequence[ToolInstaller]]) unknown`
- Signature173: `+prepare_foreman(connection: ForgetfulConnection, install: Callable[[list[str]],
  None], confirm: Callable[[str, str], bool]) None`
- Signature174: `-__init__(planning: PlanStore, worktrees: Worktrees, workspace: Path, config:
  FactoryConfiguration, repositories: LocalRepositories, forge: Forge, ticketing: Ticketing)
  unknown`
- Signature175: `-_setup_ownership(plan_id: int, issue: Ticket, context: dict, initial_mappings:
  list[dict]) tuple[list[dict], list[dict]]`
- Signature176: `-_create_ownership(plan_id: int, external_ref: str, context: dict, mappings:
  list[dict]) list[dict]`
- Signature177: `-_validate_recovery_candidates(owners: list[dict], current_ids: tuple[int, ...],
  known_ids: tuple[int, ...] | None) None`
- Signature178: `-_ensure_validated_mapping(repository: RepositoryReference, mapping: dict,
  recorded: bool) None`
- Signature179: `-__init__(lease: WatchLease, owner: PersistentForeman, channel: Channel, prepare:
  Callable[[], Launch]) unknown`
- Signature180: `-__init__(tracking: Ticketing, terminal: ForemanTerminal, scaffold: ScaffoldIssue,
  cleanup: CleanupCompleted, chat: ChatChannel | None, chat_interval: float) unknown`
- Signature181: `+run(config: FactoryConfiguration, workspace: Path, interval: float,
  choose_existing: Callable[[], bool], report: Callable[[str], None], report_error: Callable[[str,
  BaseException | None], None]) None`
- Signature182: `-_watch(config: FactoryConfiguration, interval: float, existing: bool, report:
  Callable[[str], None], report_error: Callable[[str, BaseException | None], None]) None`
- Signature183: `-_remember_inventory_candidate(reference: str, plan_ids: list[int], state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature184: `-_recover_work(subject: str, work: BlockedWork, state: _WatchState, alerts:
  WatcherAlerts, report: Callable[[str], None]) _WorkAction`
- Signature185: `-_handle_recovery_repository_problem(work: BlockedWork, error: RepositoryProblem,
  state: _WatchState, alerts: WatcherAlerts) None`
- Signature186: `-_handle_recovery_read_problem(work: BlockedWork, error: ScaffoldReadProblem,
  alerts: WatcherAlerts) None`
- Signature187: `-_complete_recovery(subject: str, work: BlockedWork, result: tuple[Ticket, dict] |
  None, state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) None`
- Signature188: `-_read_sources(sources: tuple[TicketSource, ...], config: FactoryConfiguration,
  existing: bool, state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None])
  dict[TicketSource, tuple[Ticket, ...]]`
- Signature189: `-_process_sources(current: dict[TicketSource, tuple[Ticket, ...]], config:
  FactoryConfiguration, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature190: `-_process_source(source: TicketSource, issues: tuple[Ticket, ...], repository:
  RepositoryReference, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature191: `-_baseline_source(source: TicketSource, issues: tuple[Ticket, ...], state:
  _WatchState, report: Callable[[str], None]) None`
- Signature192: `-_repository_for_source(config: FactoryConfiguration, source: TicketSource)
  RepositoryReference`
- Signature193: `-_include_pending_lookups(source: TicketSource, current: dict[str, Ticket],
  pending_lookup: dict[str, Ticket]) None`
- Signature194: `-_process_issues(issues: tuple[Ticket, ...], eligible: set[str], repository:
  RepositoryReference, state: _WatchState, attempted: set[str], alerts: WatcherAlerts, report:
  Callable[[str], None]) bool`
- Signature195: `-_process_issue(issue: Ticket, eligible: set[str], repository: RepositoryReference,
  state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) _WorkAction`
- Signature196: `-_handle_intake_repository_problem(issue: Ticket, repository: RepositoryReference,
  error: RepositoryProblem, state: _WatchState, alerts: WatcherAlerts) None`
- Signature197: `-_handle_intake_read_problem(issue: Ticket, error: ScaffoldReadProblem, state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature198: `-_handle_intake_scaffold_problem(issue: Ticket, error: ScaffoldProblem, state:
  _WatchState, alerts: WatcherAlerts) None`
- Signature199: `-_complete_intake(issue: Ticket, scaffold: dict | None, work: BlockedWork | None,
  state: _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) None`
- Signature200: `-_submit(issue: Ticket, scaffold: dict | None, seen: dict[str, str], report:
  Callable[[str], None], recovered: bool) None`
- Signature201: `-_read_issues(source: TicketSource, config: FactoryConfiguration, state:
  _WatchState, alerts: WatcherAlerts, report: Callable[[str], None]) tuple[Ticket, ...] | None`
- Signature202: `-__init__(plain: Callable[[], dict | None], owner: PersistentForeman, storage:
  ConfigurationStore, team: AgentTeam) unknown`
- Signature203: `+role_environment(workspace: Path, connection: ForgetfulConnection, pi_home: str |
  None, hidden: Iterable[str]) dict[str, str]`
- Signature204: `-__init__(workspace: Path, connection: ForgetfulConnection, execution_enabled:
  bool, term_grace: float) unknown`
- Signature205: `+run_install(args: list[str], cwd: Path, term_grace: float, interactive: bool,
  extra_env: dict[str, str] | None) str`
- Signature206: `+run_owned(args: list[str], cwd: Path, env: dict[str, str], login: bool, timeout:
  float | None, term_grace: float) str`
- Signature207: `-_validate_registered_worktree(root: Path, target: Path, branch: str, path: str,
  match: dict) None`
- Signature208: `-_disposal_state(repository: str, branch: str, path: str, remote: str,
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
