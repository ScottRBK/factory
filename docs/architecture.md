# Factory architecture

This is the **how**: the system's structure and component relationships.
[FACTORY.md](../FACTORY.md) is Scott's intended **what**; [plan.md](plan.md) covers **when**.
Implementation decisions and their rationale live in the [ADRs below](#decision-records).

## System overview

Factory coordinates GitHub issues, Forgetful plans/tasks and a configurable agent team. Its core
workflow is implemented; [current status](plan.md#current-status) records verified revisions,
installation evidence and remaining validation work.

- Setup selects repositories, a runtime (`tmux` or `herdr`), role harnesses and models (with a
  shared native Pi profile when any role uses Pi), Forgetful access and agent definitions. Each
  agent owns its model, effort, resources and child references in `agent.json`.
- The watcher creates or recovers an issue plan, ownership task and ordinary-issue Git worktree
  before notifying Foreman. Epics leave repository/worktree selection to the feature-owner.
  New plan context contains a bounded recovery placeholder; owner guidance requires reading the
  full issue and comments before enriching the plan. Human requirements belong in goals/tasks.
- Foreman alone dispatches feature-owners. Owners clarify requirements, plan tasks and coordinate
  implementation/review workers. Implementation owns PR creation and exact-commit CI fixes;
  owners verify evidence, arrange independent review and control merge.
- A confirmed `.factory/definition_of_done.md` records workspace completion requirements.
  Foreman verifies acceptance and the agreed checks, including deployment/deployed E2E when
  required, before completing a plan. This is agent-guided verification, not a Python policy
  engine or deployment service.
- The watcher independently discovers completed plans and removes their recorded worktrees and
  local/remote feature refs. Cleanup uses exact ownership/identity checks, fresh selected-plan
  evidence and durable set and plan receipts. Each cycle attempts up to three distinct sets fairly;
  CLI reads stay serial. The completed state authorizes disposal of dirty files and extra commits.
- Plain watch owns and closes its Foreman. A managed watcher borrows the persistent setup or
  standalone Foreman's connection. General attachment to arbitrary terminals remains planned.
- On `tmux`, Foreman's optional extension uses a Forgetful HTTP server for its planning UI and
  opt-in automatic memory, with separate `forgetful.json` and auth; CLI/local SQLite planning uses
  CLI commands. On `herdr`, Foreman and Feature Owner omit `pi-forgetful` and `forgetful.json`,
  using the CLI-backed `forgetful-memory` skill across both local SQLite and remote servers plus
  an opt-in `forgetful-factory herdr-mod --export` UI mod
  ([Herdr memory](adrs/herdr-forgetful-memory.md)).

Planning safety failures pause affected work and alert Foreman. Shared failures can pause intake;
uncertain writes or delivery require reconciliation, not automatic replay or replacement. Lifecycle
status separates live observation from saved state. Readiness does not prove model access, message
receipt, functional health or that an agent followed its instructions.

Starter definitions disable automatic personal/project resource discovery and home `SYSTEM.md`,
but still share native Pi settings and may load other native instructions. This is not a sandbox.
The memory capture/source-URL policy and accepted filesystem path-replacement limitation are
recorded in the [memory ADR](adrs/foreman-memory.md). Historical test counts, reviews and scans
belong to their work records; they are not current architecture guarantees.

The factory uses hexagonal architecture: workflows depend on contracts, while adapters implement
those contracts for external systems. GitHub is the current provider, not the domain model.

| Area | Responsibility |
| --- | --- |
| `cli/` | Parse commands, gather input, display results, compose adapters, hold deadlines. |
| `factory/` | The factory's own work: setup, scaffolding, watching and cleanup through ports. |
| `ticketing/` | Tickets and the `Ticketing` port, with the GitHub Issues adapter. |
| `forge/` | Repositories and change requests: the `Forge` port, with the GitHub adapter. |
| `planning/` | Plans and tasks: `PlanStore` and `PlanningSetup`, with the Forgetful adapters. |
| `workspace/` | Local checkouts and worktrees: `LocalRepositories`, `Worktrees` and Git adapters. |
| `agents/` | The agent team: `AgentTeam`, `ForemanTerminal`, AgentShell, Herdr and Pi adapters. |
| `runtime/` | Where a session runs: the `SessionHost` port with `tmux` and `herdr` adapters. |
| `channels/` | How people reach the Foreman: `Channel` (terminal) and `ChatChannel` (Discord). |
| `shared/` | Plumbing without business rules: errors, watch stop, commands, files, installs. |
| `configuration.py` | Expose validated configuration loading to package consumers. |

`factory/` has the same layers as a context: `model/` (configuration, repository, problems),
`ports.py`, `services/` (workflows) and `adapters/` (TOML config, lease, receipts, watch status).
## Main classes and contracts

```mermaid
classDiagram
    direction TB
    InitialiseFactory --> Ticketing
    InitialiseFactory --> ConfigurationStore
    InitialiseFactory --> LocalRepositories
    InitialiseFactory --> Forge
    InitialiseFactory --> AgentTeam
    InitialiseFactory --> PlanningSetup
    WatchFactory --> Ticketing
    WatchFactory --> ForemanTerminal
    WatchFactory --> ScaffoldIssue
    WatchFactory --> CleanupCompleted
    WatchFactory --> ChatRelay
    ChatRelay --> ChatChannel
    DiscordLink ..|> ChatChannel
    CleanupCompleted --> FactoryRecords
    CleanupCompleted --> Worktrees
    CleanupCompleted --> Ticketing
    ScaffoldIssue --> FactoryRecords
    FactoryRecords --> PlanStore
    ScaffoldIssue --> PlanStore
    ScaffoldIssue --> Worktrees
    ScaffoldIssue --> LocalRepositories
    ScaffoldIssue --> Forge
    ForgetfulPlanStore ..|> PlanStore
    GitWorktrees ..|> Worktrees
    GitHubTicketing ..|> Ticketing
    GitHubForge ..|> Forge
    TomlConfigurationStore ..|> ConfigurationStore
    GitRepositories ..|> LocalRepositories
    AgentShellTerminal ..|> ForemanTerminal
    HerdrForemanTerminal ..|> ForemanTerminal
    BorrowedForemanTerminal ..|> ForemanTerminal
    BorrowedForemanTerminal --> ForemanOwner
    StartForeman --> PersistentForeman
    WatchStatus --> PersistentForeman
    AgentShellOwner ..|> PersistentForeman
    HerdrForemanOwner ..|> PersistentForeman
    TmuxHost ..|> SessionHost
    HerdrHost ..|> SessionHost
    PiAgentTeam ..|> AgentTeam
    ForgetfulSetup ..|> PlanningSetup
    <<interface>> Ticketing
    <<interface>> ConfigurationStore
    <<interface>> LocalRepositories
    <<interface>> Forge
    <<interface>> ForemanTerminal
    <<interface>> SessionHost
    <<interface>> AgentTeam
    <<interface>> PlanningSetup
    <<interface>> PersistentForeman
    <<interface>> ChatChannel
```

`BorrowedForemanTerminal` communicates with the owner process through a private inherited channel;
it does not import or call the owner's class directly.

Solid arrows show workflow dependencies. Dashed arrows show source-verified structural matches to
Python protocols, not declared class inheritance. The diagram is a selective summary, not the full
import or call graph.
## Boundaries and execution

- Imports go down only: `__main__`, then `cli/` and `configuration.py`, then `factory/`, then
  the contexts, then `shared/`. Inside each area: adapters, services, ports, model.
- Factory services use ports, not concrete adapters. Services, ports and models start no
  processes and open no sockets. See [development checks](adrs/development-checks.md).
- CLI bootstrap supplies concrete implementations. The public configuration loader is also a
  composition entry point; adapters do not depend on CLI.
  `main(policy)` passes explicit deadlines to adapters; ordinary `main()` keeps production values.
  Owned owner/controller children receive and validate lifecycle values through their launch JSON.
  There is no user timeout flag, environment override, saved setting or global time scaling.
  See [deadline composition](adrs/development-checks.md#explicit-deadline-composition).
- First initialization gathers runtime, role harnesses/models, shared Pi consent (only when `'pi'`
  is selected on `herdr`, lazily during interactive `init` if deferred), repositories, project and
  labels. Wizard choices are transient: TOML stores factory settings, optional `[runtime]`, and
  one Foreman file pointer; each generated `agent.json` owns its settings and child references
  (no migration on repeated init; matching partial retries succeed, conflicting ones refuse).
  Shared consent, completion, audited resources and confirmed DoD Markdown live directly under
  `.factory`. Starter names are templates, not fixed runtime IDs. Manual setup prints starter skill
  folders, a copyable watch command, and offers terminal watch after lease release (assisted setup
  omits CLI watch). Initial/finalized completion checks Forgetful project/tool access (supporting
  attended native browser sign-in without handling credentials); Forgetful installation selects an
  existing Python 3.12 without downloading Python. `AgentTeam` uses provider-neutral profile
  methods (`choose_shared_profile`, `save_profile_choice`, `shared_profile`, `uses_shared_profile`),
  omitting `PiInstall` and `.factory/pi-profile.json` on zero-Pi `herdr` setups while verifying
  `HarnessCliInstall` PATH binaries.
- Forgetful settings identify the native CLI, project and database/endpoint. Watcher and agents
  share one CLI cwd/configuration scope through `FACTORY_FORGETFUL_DIR` and
  `FACTORY_FORGETFUL_CONFIG_DIR`; XDG is overridden per Forgetful command, not for the whole agent.
  Native browser login/refresh is permitted for an attended watcher. Factory does not handle tokens.
  Init/watch preflight uses two native CLI processes: project and permitted tool catalog.
  Project access also verifies the connection/login. Required tools and parameter support are
  checked from the catalog, not individual tool requests. Execution-enabled factories additionally
  require criterion verification; planning-only access requirements remain unchanged.
- Setup mutation and watcher execution acquire a workspace lease at the CLI boundary before
  configuration reads or mutations. Existing `.factory` directory locks are also honored. Read-only
  owner status, terminal entry and watcher stop use separate control paths, not the watch lease.
  Watch composition checks the GitHub CLI's local help for `--slurp` under the command deadline,
  before connecting either owned or borrowed Foreman delivery. This adapter-owned prerequisite adds
  no domain contract or version pin. Watch checks initial completion, consent, the selected root
  definition/guidance, audited resources and native delegation depth. It does not traverse or
  fingerprint workers. It connects to Foreman, checks Forgetful planning access, reads GitHub,
  restores unfinished plans (with the live copy of an open issue), then takes new issues.
  Access/inventory failures pause planning and alert through the established connection while
  read-only checks retry. Sources alert after `alert_after_failed_polls` failures
  in a row; a private log keeps 3 days of lines ([watch diagnostics](adrs/watch-diagnostics.md)).
  `ScaffoldIssue` coordinates the `Planning` and `Worktrees` ports before terminal submission.
  Known safety failures block their plan; unrelated plans continue. Saved/blocked recovery reads
  known identities without falling back to creation. Unknown operations that may have written latch
  a manual planning pause; supervision remains alive without repeating the operation. Existing
  incomplete plans need user-approved native Foreman completion, never automatic task creation.
  Safe rechecks observe the first valid owner and pin it before later mapping checks. Acknowledged
  identities, submitted revisions, blocked records, pre-write lookups and alert suppression stay
  separate in memory; a later issue edit or read failure must not discard known IDs. A failed pure
  lookup can retry before any write, but finding a saved plan routes to read-only recovery. There
  is no persistent queue or approval ledger; Python does not claim to verify human approval.
  Private stages now separate repository/access checks, inventory, source reads, blocked recovery
  and source intake. One run-scoped record keeps the distinct maps and flags; a local enum
  communicates continue/read-pause/manual-pause outcomes. Submission stays outside
  recoverable-operation exception handlers, so failed delivery still terminates rather than
  entering a retry loop.
- Every cycle, including startup, `CleanupCompleted` reads the complete native plan list, apart
  from issue polling, recovery and intake pauses. Full plans are read only if a listed completed
  plan has no plan record. Only full valid completed plans and mappings authorize disposal. Shared
  `FactoryRecords` checks keep identity validation out of Git adapters and avoid a second copy in
  scaffolding. Path, shared Git-directory and canonical remote-source claims protect other plans
  and targets; unreadable/invalid claims or namespaces block all disposal, not safe intake. Mappings
  need `target_branch` and a path strictly beneath their repository's Factory directory. Native Git
  protects configured main roots, validates origin, registration/common gitdir and protected refs,
  then removes worktree, local branch and remote ref in order. Dirty/ignored content and extra
  commits are disposable until durable per-set confirmation ends authority across restarts.
  A cleanup receipt port persists set and plan identities; up to three distinct sets get turns.
  Discovery shares foreign claims across the batch; disposal rereads selected owner/tasks/plan.
  Defaults cache per root at first use each cycle, shared across sets; CLI reads stay serial.
  The [cleanup ADR](adrs/completed-plan-cleanup.md) covers authority, failures, repairs and bounds;
  the [performance record](plans/cleanup-performance.md) separates local checks from pending trials.
- Startup checks each configured local repository against its saved origin and provider/source
  mapping after Foreman is ready. Known repository problems pause only affected work and retry
  reads. Fresh intake repeats those checks and inspects its derived path/branch before creating
  a plan. A stale pending lookup can discover saved work, but cannot create for an issue absent
  from the current eligible poll. A saved plan always uses read-only recovery instead.
  The existing repository and source-resolver ports supply this check; GitHub parsing stays in its
  provider adapter. `Worktrees.inspect` is separate from creation-capable `ensure`, which still
  rechecks at the write boundary. Candidate ownership IDs remain separate from a confirmed pin;
  approved duplicate reconciliation can leave either valid survivor when no sole owner was pinned.
- For unfinished plans, the Git adapter checks registration, branch/common directory and origin
  without resetting or deleting work. An `epic` label defers worktree selection to the owner.
  Valid owner-recorded cleanup permits an absent merged tree only after read-only origin/path and
  registration checks. Missing unmarked or pending trees still require reconciliation.
- On `tmux`, starter Pi definitions select local skills/extensions (`agentshell.ts`, `hide-tools`,
  and optional `pi-forgetful/factory.ts`) and disable automatic personal/project resource discovery,
  native MCP and home `SYSTEM.md` (`agent.json` policy, not a sandbox). On `herdr`, starter roles
  disable child `roster` lists, omit `agentshell.ts` and `pi-forgetful`, and accept `pi`,
  `claude_code`, `codex`, `opencode` or `antigravity` across Foreman, Feature Owner, Research,
  Implementation and Review. Claude Foreman packages `CLAUDE.md`
  (`@AGENTS.md` + `@APPEND_SYSTEM.md`) and a local `.claude-plugin/plugin.json` bundle; Codex,
  OpenCode and Antigravity load `AGENTS.md`, `APPEND_SYSTEM.md` and skills via
  `.factory/runtime/herdr/launch-role` (`HerdrRoleLauncher`). Any `herdr` role `agent.json` can
  also set optional `compaction: {"max_tokens": <int>}` (rejected on `tmux`), enforced per harness
  across Foreman and child roles (Codex `-c`, Claude Code env, OpenCode `--standalone` +
  `limit.input`, Pi extension `agent_settled` `ctx.compact()`, and Antigravity `Stop` hook +
  best-effort idle `/compact` via Foreman supervisors or `_run_agy_pty` with OSC 7501 idle
  recovery; [per-agent compaction](adrs/agent-compaction.md)).
- Managed memory on `tmux` reads preferences beside `FACTORY_FOREMAN_AGENT_FILE` with fixed-project
  REST URLs and optional `token_env` ([memory ADR](adrs/foreman-memory.md)). On `herdr`, Foreman
  and Feature Owner use the CLI-backed `forgetful-memory` skill with `--local` / `--server` parity.
- Selected Foreman guidance requires audited skills (`foreman`, `factory-maintenance`, plus
  `herdr-delegation` on `herdr`), `AGENTS.md`/`APPEND_SYSTEM.md` on `herdr` (plus `CLAUDE.md` and
  local plugin for `claude_code`), or `agentshell.ts` on `tmux`. On `tmux`, Pi `/reload` refreshes
  child rosters; on `herdr`, new/edited `.factory/agents/<name>/` folders apply immediately on
  the next `hc run`, while root Foreman edits need a user-led restart
  ([onboarding ADR](adrs/agent-onboarding.md)).
- Assisted init and standalone `foreman` start a detached owner (`AgentShellOwner` on `tmux`,
  `HerdrForemanOwner` via `HerdrClient` `hc connect --json` on `herdr`) with lifetime lock, state
  and `pidfd` liveness. Plain `watch` runs `AgentShellTerminal` or `HerdrForemanTerminal` (tailing
  OSC 7501 hooks and `0600` `events.jsonl` for ready/replies, delegating via `hc run`/`hc send`/
  `hc wait`, tracking `FACTORY_AGENT_SESSION_ID` + cold `--resume`, and passing child scope through
  `.factory/runtime/herdr/root-env.json` and `terminals/`). Unknown state never auto-replaces.
- `update` updates `.factory/resources` atomically against `role-resources-history.json` hashes with
  stopped-owner guards, `--force` edited backups, `--dry-run`, and (on `tmux`) AgentShell lock
  reinstall ([update ADR](adrs/role-resource-update.md)).
- Execution-enabled setups dispatch owners to assigned worktrees; owner guidance covers `grill-me`,
  worktree creation, implementation/review dispatch (`auto_approve=true` on Codex bypasses sandbox),
  PR creation, exact-commit CI evidence, and merge approval. Implementation/review remain agent
  instructions, not Python enforcement ([feature delivery](adrs/feature-delivery.md)).
- Readiness proves startup; terminal acknowledgement proves submission, not receipt or inference.
  [GitHub revisions](adrs/issue-watcher.md) cover issue fields and comments; unfinished plans replay
  after restart. This deliberately permits repeat notifications without a custom queue. A cancelled
  job does not prove all detached tool processes stopped; AgentShell issue #28 remains deferred.

The [initialization ADR](adrs/initialization.md) explains provider separation and storage.
The [watcher ADR](adrs/issue-watcher.md) explains notification flow and session ownership.
The [development-checks ADR](adrs/development-checks.md) explains enforced import rules and limits.
## Decision records

- [Normalized agent definitions](adrs/agent-definitions.md): approved single-definition direction,
  cross-repository contract, one-time init and standalone Foreman launch; integration in progress.
- [Foreman memory](adrs/foreman-memory.md): scoped setup, staged fixed-project REST integration,
  separate authentication, resource preservation and outstanding validation/enablement gates.
- [Foreman issue intake](adrs/foreman-issue-intake.md): authoritative watched labels, user consent,
  watch-all behavior and the boundary between eligibility and actual execution.
- [Initialization and provider separation](adrs/initialization.md): package layout, contracts,
  repository discovery, configuration format, preflight, storage safety, and failure handling.
- [Issue polling and Foreman connection](adrs/issue-watcher.md): polling, matching, startup choices,
  notification safety, AgentShell integration, locking, cleanup, and deferred capabilities.
- [Watcher lifecycle observation](adrs/watch-status.md): both launch modes, per-run plain discovery,
  bounded read-only responses, live versus historical evidence and explicitly unchecked health.
- [Watcher problems and Foreman escalation](adrs/watcher-problems.md): scoped pause-and-alert
  behaviour, approved native repair and unchanged delivery/ownership limits; follow-up in progress.
- [Watch diagnostics](adrs/watch-diagnostics.md): 3-day private log, alert threshold, cause words.
- [Domain contexts](plans/domain-contexts.md): approved plan to split the package into contexts
  with their own ports and adapters. All slices (0–6) and the reviews are done.
- [Development checks](adrs/development-checks.md): Ruff, import contracts and their proof tests,
  public testing boundaries, the parallel test runner, CI, and local static analysis.
- [uv dependency management](adrs/uv-dependency-management.md): manifest, dev groups, lockfile,
  reproducible local/CI environments, and the uv tool audit.
- [Agent profiles](adrs/agent-profiles.md): shared Pi consent, role resources, native Forgetful CLI,
  installation, child rosters and shared-credential limits.
- [Role-resource update](adrs/role-resource-update.md): shipped hash history, edited-file refusal
  and `--force` backups, stopped-factory guards, runtime consent and deferred removal.
- [Issue planning and feature ownership](adrs/issue-planning.md): plan identity, partial-create
  recovery, native worktrees, revision notifications and owner continuation.
- [DoD agreement and completion handoff](adrs/completion-agreement.md): plain Markdown setup,
  confirmation/discussion, unchanged one-time init and agent-guided completion.
- [Completed-plan cleanup](adrs/completed-plan-cleanup.md): independent polling, shared identity,
  disposable contents, targeted native Git retry and explicit review before old-plan adoption.
- [Implementation, review and merge](adrs/feature-delivery.md): Slice 6 worker setup, native harness
  limits, exact-commit evidence, owner coordination and historical cleanup; live validation pending.
- [Agent onboarding and maintenance](adrs/agent-onboarding.md): numbered choices, selected Foreman
  maintenance guidance and the boundary between implemented setup and the Foreman-first proposal.
- [Discord channel](adrs/discord-channel.md): a relay child of plain `watch` and a chat thread
  carry Foreman text and allowed @mentions, also during polls; live Discord check pending.
- [Herdr runtime](adrs/herdr-runtime.md): native `hc connect` JSON-RPC 2.0 `SessionHost`,
  `HerdrForemanTerminal`, `HerdrForemanOwner`, `launch-role` delegation, and UI labels (Stage 1).
- [Role harnesses](adrs/herdr-role-harnesses.md): multi-harness Feature Owner & Research,
  `FACTORY_AGENT_SESSION_ID` + cold `--resume`, and CLI PATH checks (Stage 2).
- [Herdr memory](adrs/herdr-forgetful-memory.md): CLI-driven `forgetful-memory` skill with local
  SQLite/server parity and opt-in `herdr-mod --export` dashboard mod (Stage 3).
- [Foreman harnesses](adrs/herdr-foreman-harnesses.md): provider-neutral `AgentTeam`, `pi` arch
  guard, multi-harness Foreman (`pi`, `claude_code`, `codex`, `opencode`, `antigravity`), and
  zero-Pi setup (Stage 4).
- [Per-agent context compaction](adrs/agent-compaction.md): optional `compaction.max_tokens` in
  `.factory/agents/<role>/agent.json` across all five `herdr` harnesses for Foreman and child
  roles, with Antigravity idle `/compact` delivery and OSC 7501 idle recovery.
## Source navigation

Paths below are relative to `src/forgetful_factory/`:

- CLI entry: `cli/main.py` (`main` line 1229, `_finish_existing_setup` line 914);
  `cli/numbered_selection.py`; `cli/deadlines.py`; `cli/herdr_mod.py` (`export_herdr_mod` line 73).
  Bootstrap: `cli/bootstrap.py` (`select_runtime` line 62, `build_tools` line 109, `build_watcher`
  line 200, `prepare_foreman_launch` line 251). Public config: `configuration.py`.
- Workflows: `factory/services/initialise_factory.py` (line 37), `watch_factory.py` (line 63),
  `scaffold_issue.py` (line 38), `start_foreman.py` (line 14), `definition_of_done.py` (9, 57),
  `cleanup_completed.py` (line 39), `factory_records.py` (line 17), `chat_relay.py` (line 29),
  `watch_status.py` (line 10), `cleanup_marker.py` (line 11). Config & storage: `factory/ports.py`,
  `factory/model/configuration.py` (line 16), `factory/adapters/` (`toml_configuration.py`,
  `cleanup_receipts.py`, `markdown_agreement.py`, `watch_lease.py`, `watch_log.py`,
  `watch_status.py`).
- Ticketing & forge: `ticketing/ports.py`, `ticketing/model.py`, `ticketing/adapters/github.py`;
  `forge/ports.py`, `forge/model.py`, `forge/adapters/github.py`.
- Planning & worktrees: `planning/ports.py`, `planning/model.py`, `planning/adapters/forgetful/`
  (`plan_store.py`, `setup.py`, `connection.py`, `install.py`, `authentication.py`);
  `workspace/ports.py`, `workspace/adapters/git/` (`repositories.py`, `worktrees.py`).
- Agents, runtime & channels: `agents/ports.py` (`ForemanTerminal` 9, `PersistentForeman` 22,
  `AgentTeam` 38); `agents/model.py` (`CompactionSettings` 11, `validate_compaction` 17,
  `InitialAgentChoices` 43, `FOREMAN_HARNESSES` 82, `validate_initial_agents` 225).
  Pi/definitions: `agents/adapters/pi/` (`agent_team.py` 53, `agent_definitions.py`
  (`read_definition` 100, `foreman_launch` 157, `configured_workspace_harnesses` 226),
  `coordinator_profiles.py` line 48, `worker_profiles.py`, `role_resources.py`,
  `runtime_install.py`). `tmux`/AgentShell: `agents/adapters/agentshell/` (`controller.py`,
  `owner.py`, `owner_client.py`, `terminal.py`, `borrowed_terminal.py`, `tmux_host.py`).
  `herdr`: `agents/adapters/herdr/` (`client.py` (`HerdrClient` 221), `terminal.py` (line 42),
  `owner.py` (`HerdrForemanOwner` 143, `HerdrOwnerDaemon` 179), `launcher.py` (`launch_role` 2357),
  `agy_compaction.py` (`AgyPtyCompactionState` 39, `maybe_signal_compaction` 229),
  `cli_install.py` (`HarnessCliInstall` 29), `model_catalog.py`, `supervision.py`).
  Runtime & channels: `runtime/ports.py`, `runtime/model.py` (`RuntimeSettings` line 11),
  `runtime/adapters/` (`tmux.py`, `herdr.py` (`HerdrHost` 22, `HerdrInstall` 69));
  `channels/ports.py`, `channels/adapters/` (`terminal.py`, `discord/link.py`, `discord/relay.py`).
- Public-boundary tests: setup/init/DoD (`tests/test_init.py`, `test_init_launch.py`,
  `test_project_onboarding.py`, `test_setup_completion.py`, `test_definition_of_done*.py`);
  watch/planning/cleanup (`tests/test_watch*.py`, `test_planning*.py`, `test_completed_cleanup*.py`,
  `test_cleanup*.py`, `test_watcher*.py`, `test_managed_watcher_alerts.py`, `test_auth_notice.py`);
  roles/updates (`tests/test_agent_definitions.py`, `test_owner_profiles.py`, `test_worker*.py`,
  `test_resource_update.py`, `test_local_skills.py`, `test_foreman_*.py`,
  `test_factory_maintenance.py`); `tmux` lifecycle (`tests/test_normalized_lifecycle.py`,
  `test_assisted_*.py`, `test_native_*.py`); `herdr` runtime/harnesses/memory/zero-Pi
  (`tests/test_runtime_host.py`, `test_herdr_runtime_config.py`, `test_herdr_client.py`,
  `test_herdr_launcher.py`, `test_herdr_foreman_owner.py`, `test_herdr_lifecycle.py`,
  `test_herdr_multi_harness_owners.py`, `test_herdr_forgetful_memory.py`,
  `test_herdr_mod.py`, `test_herdr_zero_pi_lifecycle.py`); contracts & architecture
  (`tests/test_architecture.py`, `tests/test_*_contract.py`, `tests/test_saved_data.py`,
  `tests/test_operator_transcripts.py`).
## Using the detailed map
The generated [Mycelium map](assets/mycelium_class_diagram.md) is supporting detail. Do not load
it in full by default. Mycelium 0.5.0 refreshed the current source map with `--detail full`;
tests are excluded with `--tests exclude --test-path tests` (178 boxes, 7385 test calls removed,
152 type relationships removed). The refresh ran the cached 0.5.0 exporter offline without
installs, and repeat export matches byte-for-byte. Bundled archives are not expanded.

- Find declarations in the source index, reading that index in chunks if needed.
- Search diagram identifiers and read bounded ranges for relevant connections.
- Expand to callers, contracts, implementations, and test sources as the task requires.
- Check filtering notices and warnings. Missing edges do not establish independence.
- Verify important relationships against source; static call matching is heuristic.

The map reports 27 unresolved external-base warnings (`Protocol`, `Exception`, `ValueError`,
`Enum`, `View`, `TimedRotatingFileHandler`, `logging.Formatter`, `SourceFileLoader`). Same-name
call heuristics still link `run` calls (e.g. `HerdrClient._run_sync()`) to `ForemanOwner.run`, and
external `close()` calls (e.g. `export_herdr_mod()`) to `BorrowedForemanTerminal.close`. Use source
and import checks, not those inferred edges, to judge dependencies. Regenerate the detailed map
after code changes and check this overview and ADRs for accuracy. Mermaid was checked as text.
