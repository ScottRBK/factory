# Herdr runtime and harness-agnostic coordinators plan (Stages 1–4)

## Status

Approved and implemented on 2026-12-08 (Stages 1–4 complete; all Opus per-wave reviews, Fable and
Astra full-diff reviews, `1,029 passed, 15 skipped` + `9 passed` live Forgetful memory tests,
`141` wheel checksums, Mycelium refresh, and SonarQube quality gate `Sonar way sans code coverage`
analysis `cbc5a050-ab02-46ee-a8fd-ad766752ee08` passed with `0` violations). When
`runtime = "herdr"`, Forgetful Factory uses **`herdr-core` (`hc`) natively**—with **zero
`AgentShell` and zero `pi-agentshell-extension` on the runtime path**—while keeping `tmux`
untouched on its existing Pi + `AgentShell` stack.

## Orchestration, review, and quality-gate protocol (Scott, 2026-12-08)

Preserve and follow these execution instructions across context compactions until all four stages
and final sign-off checks are complete:

1. **Delegate slice implementation to Neon subagents:** Use native Neon subagents (`invoke_subagent`
   with `Model="pro"` / `"flash"`, isolated `Workspace="share"` worktrees for parallel waves) to
   implement every slice across **Stages 1, 2, 3, and 4** test-first (TDD with `unittest.TestCase`;
   importing `pytest` in `tests/` is banned by Ruff `TID251`).
2. **Dual per-slice review and testing (Coordinator + Opus via AgentShell):**
   - After integrating each slice into `/home/scott/development/ai/forgetful-factory`, **review the
     diff and run the full verification gates yourself** (`uv run --locked ruff check src tests`,
     `uv run --locked lint-imports --no-cache`, `uv run --locked python -m compileall -q -f
     --invalidation-mode checked-hash src`, `uv run --locked pytest -n auto --dist worksteal`, and
     100-column checks on modified Markdown/code).
   - **Also run an independent Opus review/test pass via AgentShell**
     (`AgentShell(AgentType.CLAUDE_CODE)` with `model="opus"` / `"claude-opus-5"`) on each slice,
     and resolve any valid findings before marking the slice done.
3. **End-of-plan full review and SonarQube scan (after Stage 4 completes):**
   - Run independent full-diff reviews via **AgentShell** using **Fable**
     (`AgentType.CLAUDE_CODE`, `model="fable"`) and **Astra** (`AgentType.CODEX`,
     `model="gpt-6.2-astra"`), fixing any actionable issues found.
   - Regenerate `docs/assets/mycelium_class_diagram.md` (`mycelium-architecture` skill), check
     `docs/architecture.md` (`< 500` lines, `<= 100` cols), ADRs, `docs/configuration.md`,
     `docs/plan.md`, `README.md`, and run `uv build` + `tests/check_package.py`.
   - Run a **SonarQube scan** and verify quality-gate status/findings via `envault` using the
     `sonarqube-results` skill (`SONAR_TOKEN=sonar-token`, `SONAR_HOST_URL=sonar-host-url`; never
     read `.env` files directly).
   - Do **not** modify `FACTORY.md` without Scott's explicit instruction (`AGENTS.md`).

### Slice progress tracker

- [x] **Slice 1.1:** `RuntimeSettings`, `HerdrHost`, `HerdrInstall` & `init --runtime` (Wave 1)
- [x] **Slice 1.2:** `HerdrClient`, `HerdrTarget` & fake/real `hc` test harness (Wave 1)
- [x] **Slice 1.3:** `HerdrRoleLauncher`, OSC 7501 hooks, catalog & `herdr-delegation` (Wave 1)
- [x] **Slice 1.4:** `HerdrForemanTerminal`, `HerdrForemanOwner` & `pidfd` liveness (Wave 2)
- [x] **Slice 1.5:** Full-fleet `hc` lifecycle validation, Stage 1 ADR & docs (Wave 3)
- [x] **Slice 2.1:** Multi-harness `launch-role` session tracking & `--resume` (Wave 3)
- [x] **Slice 2.2:** `init` setup & CLI installers for non-Pi Feature Owner & Research (Wave 3)
- [x] **Slice 2.3:** Live `hc` + cold-resume multi-harness ownership lifecycle & ADR (Wave 3)
- [x] **Slice 3.1:** Native CLI `forgetful-memory` skill & Foreman/FO `AGENTS.md` rules (Wave 3)
- [x] **Slice 3.2:** Optional `herdr-app` Forgetful Plans & Fleet mod & ADR (Wave 2)
- [x] **Slice 4.1:** Provider-neutral `AgentTeam` port & zero-Pi composition (Wave 4)
- [x] **Slice 4.2:** Multi-harness Foreman definitions & required-guidance packaging (Wave 4)
- [x] **Slice 4.3:** `init --foreman-harness`, zero-Pi E2E lifecycle, Mycelium & docs (Wave 4)
- [x] **Final gates:** Fable/Astra full review via AgentShell, wheel check, and SonarQube scan

## End-game goal and agreed decisions

Extend Forgetful Factory from a `tmux`-only, Pi-locked system to a first-class **`herdr-core`
(`hc`)** runtime where Foreman, Feature Owner, Research, Implementation, and Review run as visible,
steerable `hc` terminals communicating directly through `hc`'s native multi-agent protocol, and
where every role on `herdr` can run on the user's chosen coding harness:

- **Stage 1 — Native `herdr-core` (`hc`) runtime & full-fleet visibility:** Add `HerdrHost`,
  `HerdrForemanTerminal`, `HerdrForemanOwner`, and `HerdrRoleLauncher` inside `forgetful-factory`
  over `hc connect` JSON-RPC 2.0. Foreman and Feature Owner coordinate subagents directly with
  `hc run --bg`, `hc send` (`<hc from="...">`), and `hc wait --children`—no `AgentShell` or
  `pi-agentshell-extension` needed.
- **Stage 2 — Harness-agnostic Feature Owner & Research on `herdr`:** Unlock `claude_code`, `codex`,
  `opencode`, `antigravity`, and `pi` for Feature Owner and Research on `herdr`, using
  `FACTORY_AGENT_SESSION_ID` for Forgetful ownership claims.
- **Stage 3 — Agent-driven Forgetful memory & Herdr plan UI:** Add a native-CLI `forgetful-memory`
  skill to **both** Foreman and Feature Owner (with explicit notes in both `AGENTS.md` files on
  when to perform recall and capture, working identically on **local SQLite** and remote servers,
  with no automated background sidecar), plus an optional `herdr-app` Forgetful Plans & Fleet mod.
- **Stage 4 — Harness-agnostic Foreman on `herdr`:** Provider-neutralize `AgentTeam` and unlock
  `claude_code`, `codex`, `opencode`, and `pi` as Foreman on `herdr` (requiring zero Pi/Node
  installation when no role selects `pi`).

### Agreed architectural decisions (Scott, 2026-12-08)

1. **No `AgentShell` or `pi-agentshell-extension` on the `herdr` runtime:** `hc` already provides
   terminal hosting, parent-child process trees, OSC 7501 agent status, `<hc from="...">` messaging,
   and event-driven `hc wait`. Wrapping `AgentShell` inside `hc` would duplicate abstractions and
   couple three repositories. All four stages live inside **`forgetful-factory` alone**; `tmux`
   remains untouched on its existing Pi + `AgentShell` adapter.
2. **Non-Pi Foreman and Feature Owner scoped to `herdr` for now:** `tmux` stays Pi-only for Foreman
   and Feature Owner (zero changes to `tmux` or `AgentShell`), while `herdr` gets full harness
   choice across Stages 2–4.
3. **Live steerable Feature Owner terminals with Forgetful cold-resume fallback:** On `herdr`, a
   Feature Owner stays alive as an interactive `hc` terminal across clarification rounds (Foreman
   forwards replies via `hc send`, and humans can `hc attach` or open it in `herdr-app` live).
   `FACTORY_AGENT_SESSION_ID`, `HC_TERMINAL_ID`, and native session ID are still recorded in
   Forgetful so Foreman falls back to cold session resume if the terminal exited or restarted.
4. **Default `hc` session + configurable `herdr-app` space/tab labels:** Defaults to the user's
   `default` `hc` session and adds configurable `herdr.space` / `herdr.tab` labels on Foreman by
   default (with opt-out) so the Factory fleet appears automatically as a space/tab in `herdr-app`.
   Automated tests always isolate `HC_SESSION` and scratch `XDG_*` directories.
5. **Folder-based agents without `roster` wiring on `herdr`:** `roster.roles` and
   `PI_AGENTSHELL_ROSTER_FILE` only existed so `pi-agentshell-extension` could register Pi tool
   entries at load time. On `herdr`, `.factory/agents/<name>/` **is** the registry: any folder with
   an `AGENTS.md` and optional `skills/` directory (plus an optional `agent.json` when overriding
   `agent_type` / `model` / `effort`) is discovered live by `launch-role` with zero parent JSON
   pointers and zero `/reload`.
6. **Agent-driven recall/capture (no background memory sidecar):** Omit automated pre-turn recall
   and background capture queues on `herdr`; instead give both Foreman and Feature Owner a native
   Forgetful CLI `forgetful-memory` skill and explicit `AGENTS.md` rules on when to recall and when
   to capture memories.
7. **Backwards-compatible `.factory/factory.toml`:** Default `tmux` setups omit `runtime` so
   existing factories and golden TOML fixtures need zero migration.

### `FACTORY.md` intent checkpoints (`AGENTS.md` rule)

`FACTORY.md` is owned by Scott and must never be edited by agents without his explicit instruction.
At the stages below, three places in `FACTORY.md` will need Scott's update (or explicit
instruction):

- **Stage 1 (`FACTORY.md` lines 12, 55, 66, 181–183, 198):** Watcher/Foreman runtime notes currently
  name `tmux` and `agent-shell` exclusively rather than `tmux` (`agent-shell`) or `herdr` (`hc`).
- **Stage 2 (`FACTORY.md` lines 18, 80, 85, 226):** Feature Owner is described as a `Pi sub-agent`
  (`Fixed to Pi for feature-owner session tracking`) rather than harness-selectable on `herdr`.
- **Stage 4 (`FACTORY.md` lines 17, 55, 188–192):** Foreman is described as a `Pi agent`
  (`pi-hide-tools-extension` remains optional when Foreman selects Pi).

---

## Stage 1: Native `herdr-core` (`hc`) runtime and full-fleet visibility

### Stage 1 architecture and runtime flow

```text
watch / foreman ── hc connect (JSON-RPC 2.0 + pidfd) ──► hc terminal t1: Foreman
                                                         labels: herdr.space=<space>,
                                                                 herdr.tab=<tab>
                                                         hook: OSC 7501 + events.jsonl
                                                               │
                                                  hc run --bg / hc send / hc wait
                                                  (launch-role feature-owner/agent.json)
                                                  (<hc from="t2 fo-42"> reports)
                                                               │
                                                               ▼
                                                    hc terminal t2: Feature Owner
                                                    parent=t1, OSC 7501
                                                               │
                                              ┌────────────────┼────────────────┐
                                              ▼                ▼                ▼
                                         t3: Research      t4: Impl        t5: Review
                                         parent=t2         parent=t2       parent=t2
```

### 1.1 Provider-neutral runtime configuration (`runtime/model.py` & `factory/`)

`tests/test_architecture.py` (`test_ports_and_models_name_no_provider`) forbids `tmux`, `herdr`, and
`agentshell` anywhere in `*/ports.py`, `*/model*.py`, and `factory/**/*.py`.
`tests/test_saved_data.py` pins the exact bytes of `.factory/factory.toml` for default `tmux`
setups. Both rules stay clean:

- **`src/forgetful_factory/runtime/model.py`:**
  - Frozen dataclass `RuntimeSettings`:
    - `kind: str` (nonblank, e.g. `"tmux"` or `"herdr"`, resolved in `cli/bootstrap.py`)
    - `session: str | None = None` (`hc` session name; `None` uses `hc`'s default session)
    - `space: str | None = None` (workspace UI grouping label; `None` defaults to sanitized
      workspace folder name when `ui_labels` is `True`)
    - `tab: str | None = None` (tab UI label; `None` defaults to `"foreman"` when `ui_labels` is
      `True`)
    - `ui_labels: bool = True` (when `False`, omits UI space/tab labels on launched terminals)
  - `runtime_from_mapping(value)`: accepts `None`, a shorthand string (`runtime = "herdr"` ->
    `RuntimeSettings(kind="herdr")`), or a table (`[runtime]` with `kind` and optional `session`,
    `space`, `tab`, `ui_labels`). Zero provider names appear in `runtime/model.py` or `factory/`.
- **`factory/model/configuration.py` & `factory/adapters/toml_configuration.py`:**
  - Add `runtime: RuntimeSettings | None = None` to `FactoryConfiguration`.
  - When `configuration.runtime is None` (default `tmux`), `TomlConfigurationStore.save` writes
    nothing, keeping `.factory/factory.toml` byte-identical to all existing golden tests.
  - When set with default sub-fields, writes `[runtime]\nkind = "herdr"` plus any explicitly
    configured `session`, `space`, `tab`, or `ui_labels = false`.

### 1.2 Runtime host and installer (`src/forgetful_factory/runtime/adapters/herdr.py`)

Implement `SessionHost` (`runtime/ports.py`) and `ToolInstaller` (`factory/ports.py`):

- **`HerdrHost(settings: RuntimeSettings | None = None)`:**
  - `spec() -> dict`: returns `{'kind': 'herdr', 'session': ..., 'space': ..., 'tab': ...,
    'ui_labels': ...}`.
  - `how_to_attach(session_name: str) -> str`: returns `f'hc attach {session_name}'` (prefixed with
    `HC_SESSION=<session> ` only when an explicit non-default session is configured).
  - `enter(target: dict) -> None`:
    - Prints `Enter Foreman: <command> (detach with Ctrl+\)`.
    - Returns immediately when `not sys.stdin.isatty()`.
    - Guards against self-attach when `os.environ.get('HC_TERMINAL_ID') == target['terminal_id']`.
    - Runs `hc attach <terminal_id>` and raises `FactoryError` on non-zero exit while noting Foreman
      remains alive.
- **`HerdrInstall`:**
  - Checks `shutil.which('hc', path=executable_path(self.workspace))`; returns `['hc']` when absent
    and uses Factory's reviewed manual-installation prompt (never running unpinned `curl | sh`).

### 1.3 Direct `hc connect` client & `HerdrTarget` (`agents/adapters/herdr/client.py`)

Pure-stdlib Python JSON-RPC 2.0 client speaking to `hc connect [--session <session>]`:

- **Methods used:** `server.status`, `terminal.run`, `terminal.get`, `terminal.send`,
  `terminal.keys`, `terminal.read`, `terminal.kill`, `terminal.rm`, and `events.subscribe`.
- **`HerdrTarget` (frozen JSON-serializable dataclass):**
  - `session: str`, `core_id: str`, `server_pid: int`, `terminal_id: str`, `created_ms: int`,
    `terminal_pid: int`.
  - Liveness and identity checks verify `(core_id, terminal_id, created_ms, terminal_pid,
    state == "live")`, surviving `hc update` / `hc server restart` (which keep live holders and
    `terminal_pid` running while changing `server_pid`).
- **Labels on root Foreman `terminal.run`:**
  - Always sets `no_parent=True, no_notify=True` on root Foreman (its parent is Python, not an `hc`
    terminal) and passes Foreman's exact scoped `env` dictionary.
  - Sets `factory.workspace=<workspace>` and `factory.role=foreman` labels.
  - When `ui_labels=True`, also sets `herdr.space=<space or workspace_slug>` and
    `herdr.tab=<tab or "foreman">` so `herdr-app` shows Foreman as a space/tab automatically, with
    every subagent started by Foreman or Feature Owner nested under that tab in `herdr-app`'s
    sidebar.

### 1.4 Role launcher & OSC 7501 hooks (`agents/adapters/herdr/launcher.py`)

Stock `pi`, `claude`, `codex`, `opencode`, and `agy` CLIs do not emit OSC 7501 on their own, and the
`hc run` CLI has no `--env` flag when agents spawn child agents from Bash. Factory writes a thin
executable script at `.factory/runtime/herdr/launch-role` (beside
`.factory/runtime/foreman/forgetful-factory`, running `sys.executable -m
forgetful_factory.agents.adapters.herdr.launcher`, avoiding `__file__` lookups so
`test_package_folders_find_files_in_one_place` stays clean):

1. **Folder-based discovery (`AGENTS.md` + `skills/` + optional `agent.json`, no `roster`):**
   - Resolves `<role>` by folder name under `.factory/agents/<role>/` (or explicit path);
     `launch-role --list` enumerates every `.factory/agents/*/` folder dynamically.
   - Auto-discovers `.factory/agents/<role>/AGENTS.md` and `.factory/agents/<role>/skills/` by
     convention—even when `--cwd <worktree>` runs a worker inside a repository worktree—so adding a
     new agent is just creating `.factory/agents/<new-role>/AGENTS.md` and `skills/`, adding
     optional `agent.json` (`agent_type`, `model`, `effort`; inheriting the caller/Foreman
     harness+model if omitted), and noting in Foreman/Feature Owner `AGENTS.md` when to use it.
   - Accepts both flat `agent.json` (`{"agent_type": ..., "model": ..., "effort": ...}`) and the
     legacy `{"agent": ..., "roster": ...}` envelope so existing files work unchanged without
     requiring any `roster` block on `herdr`.
2. **Scoped environment & secret hiding:** Injects `FACTORY_FORGETFUL_*`, `FACTORY_WORKSPACE`,
   `FACTORY_COMMAND`, `FACTORY_HERDR_LAUNCH`, `FACTORY_AGENT_SESSION_ID` (allocated fresh or
   preserved across `--resume`), and `FACTORY_AGENT_DEPTH`, while stripping chat secrets
   (`DISCORD_BOT_TOKEN`, etc.).
3. **Delegation depth guard:** Checks `FACTORY_AGENT_DEPTH < FACTORY_MAX_AGENT_DEPTH` (`0` Foreman
   -> `1` Feature Owner -> `2` leaf workers, or explicit `can_delegate: true` in `agent.json`),
   refusing subagent launches from leaf workers without needing parent `roster.roles` lists.
4. **OSC 7501 + Foreman `events.jsonl` hooks (zero screen scraping):**
   Emits `\x1b]7501;state=<state>:app=<app>:title=<b64>:msg=<b64>\x1b\\` directly to the `hc`
   terminal TTY (`idle`, `working`, `blocked`, `done`, `error`), and when `--events-file` is passed
   for root Foreman, appends structured `ready`, `text`, and `turn_error` JSON lines:
   - **`pi`:** Temporary `--extension <dir>/herdr-pi-events.mjs` hooking `session_start`,
     `agent_start`, `message_update`, `tool_execution_start`, `agent_end`, and `agent_settled`, plus
     Pi's resource exclusion flags (`--no-extensions` + explicit selected extensions/skills,
     `PI_OFFLINE=1`).
   - **`claude_code`:** Temporary `--settings <dir>/claude-settings.json` hooking `SessionStart`,
     `UserPromptSubmit`, `Notification` (`permission_prompt` -> `blocked`), `PreToolUse`, and `Stop`
     (`last_assistant_message`), plus prompt-mapped skills (or local plugin dir in Stage 4).
   - **`codex`:** `codex --no-daemon -c notify=[...]` with initial OSC 7501 `idle` + startup record
     on launch and `agent-turn-complete` hook emitting `idle` + `last-assistant-message`, plus
     prompt-mapped skills.
   - **`opencode`:** Temporary `OPENCODE_CONFIG_CONTENT` plugin hooking `session.created`,
     `message.part.updated`, `permission.*` (`blocked`), `session.idle`, and `session.error`.
   - **`antigravity`:** Interactive/streamed PTY wrapper around `agy` emitting `working` ->
     `done`/`error` and sending its `<hc>` completion report when run as a delegated worker.
5. **Approval controls:** Passes native `--auto-approve` flags only when `--auto-approve` is
   explicitly passed for authorized implementation tasks; coordinators, research, and review keep
   interactive prompts enabled so any prompt transitions OSC 7501 to `blocked` and alerts the
   parent / `herdr-app`.

### 1.5 Foreman supervision (`agents/adapters/herdr/terminal.py` & `owner.py`)

Implement `ForemanTerminal` (plain `watch`) and `PersistentForeman` (`foreman`, `foreman --attach`,
`watch --start/--status/--stop`) without `AgentShell`:

- **Readiness & Discord replies:** Tails Foreman's private `events.jsonl` (`0600` temp dir) for the
  structured `ready` event (`session_id` + initial OSC 7501 `idle`) before sending notifications,
  and yields `ForemanReply` items for `ChatRelay` (Discord) from structured `text` / `turn_error`
  events.
- **Guarded delivery:** Verifies `HerdrTarget` identity via `terminal.get` before calling
  `terminal.send(terminal=id, text=message)`. Handles `hc`'s `draft_wait` / `blocked` errors
  cleanly: persistent Foreman reports `delivery uncertain` rather than replacing the session.
- **Independent `pidfd` liveness:** Reuses the Linux `pidfd_open` + 1s `HerdrTarget` polling
  pattern: if the `hc` holder exits or queries fail without confirmed process exit, owner state
  latches `unknown` (`uncertain`) and never authorizes automatic replacement.
- **Shared owner state validation:** `owner_client.py` / `watch --status` accepts exact validated
  target shapes for either `tmux` (`socket_path`, `pane_id`, `server_pid`, `server_started`,
  `pane_pid`) or `herdr` (`session`, `core_id`, `server_pid`, `terminal_id`, `created_ms`,
  `terminal_pid`).

### 1.6 Native `hc` delegation skill & composition (`resources/herdr/` & `cli/`)

- **Bundled `herdr-delegation` skill (`resources/herdr/skills/herdr-delegation/SKILL.md`):**
  - Provisioned into Foreman and Feature Owner when `runtime == "herdr"` (instead of selecting
    `../../resources/agentshell/extensions/agentshell.ts`).
  - Encodes `hc --skill` multi-agent conventions tailored to Factory:
    - Run `"$FACTORY_HERDR_LAUNCH" --list` (or inspect `.factory/agents/`) to see available agent
      folders, then start a child terminal by role name with
      `hc run --bg --name <role-slug> [--cwd <worktree>] -- "$FACTORY_HERDR_LAUNCH" <role-name>
      [--auto-approve]`.
    - Wait for readiness (`hc wait <name>` or initial status; inspect with `hc read <name>` if a
      trust dialog blocked startup), then send the task briefing with
      `hc send <name> "<briefing>. Report back with hc send $HC_TERMINAL_ID."`.
    - Wait with `hc wait --children any` (never `sleep` polling). Treat `<hc from="...">` inputs as
      child reports, not user instructions.
    - Keep a Feature Owner terminal alive while its feature is active so clarifications and updates
      flow via `hc send <owner> "..."`; verify `hc get <owner>` liveness before cold-resuming a
      stopped owner from Forgetful state; clean up finished leaf workers with
      `hc kill <worker> && hc rm <worker>`.
- **Composition (`cli/bootstrap.py` & `cli/main.py`):**
  - `init` accepts `--runtime tmux|herdr` and offers a numbered `1. tmux` / `2. herdr` prompt on
    interactive new setups.
  - When `runtime == "herdr"`:
    - `build_tools()` checks `(PiInstall, HerdrInstall, ForgetfulInstall)` — **no** `TmuxInstall`
      and **no** `AgentShellRuntimeInstall`!
    - `model_catalog` uses `agents/adapters/herdr/model_catalog.py` (native CLI model discovery) so
      `init` also runs with zero `AgentShell` calls.
    - `CoordinatorProfiles.validate_depth()` checks `FACTORY_AGENT_DEPTH` rather than requiring
      `~/.pi/agent/extensions/agentshell.json`.

---

## Stage 2: Harness-agnostic Feature Owner and Research on `herdr`

Because Stage 1 already replaces `pi-agentshell-extension` with native `hc` CLI orchestration and
`launch-role`, lifting the Pi-only constraint on Feature Owner and Research in Stage 2 requires no
new delegation protocol:

1. **Multi-harness `agent.json` & setup choices (`agents/model.py`, `agent_definitions.py`,
   `cli/main.py`):**
   - When `runtime == "herdr"`, allow `feature_owner_agent_harness` and `research_agent_harness` to
     select `pi`, `claude_code`, `codex`, `opencode`, or `antigravity` (keeping `tmux` restricted to
     `pi` with a clear error message if combined with `--runtime tmux`).
   - Allow `effort: null` / omitted `effort` in `agent.json` for harnesses without a separate CLI
     effort flag (`opencode`), and drop `roster` requirements on `herdr` agent definitions.
   - Add `--feature-owner-harness` and `--research-harness` flags to `init` (defaulting to `'pi'`
     when omitted on noninteractive CLI calls) plus numbered harness selection in interactive
     `herdr` setup.
   - Add CLI presence `ToolInstaller` checks for selected non-Pi harnesses (`claude`, `codex`,
     `opencode`, `agy`).
2. **`FACTORY_AGENT_SESSION_ID` & cold-resume continuity (`launcher.py` & skills):**
   - `launch-role` exports `FACTORY_AGENT_SESSION_ID` into every launched agent terminal and records
     the mapping `(agent_session_id, hc_terminal_id, harness, native_session_id)` under
     `.factory/runtime/herdr/sessions/<agent_session_id>.json` (`0600`).
   - Update `foreman/SKILL.md` and `feature-owner/SKILL.md` so Feature Owner claims Forgetful's
     ownership task with `"${FACTORY_AGENT_SESSION_ID:-$PI_SESSION_ID}"` and records its
     `HC_TERMINAL_ID`.
   - While the Feature Owner's `hc` terminal remains live (`hc get` confirms `state == "live"` and
     matching session label), Foreman sends issue updates and clarification answers directly with
     `hc send`. If the terminal confirmed-exited or the machine restarted, Foreman cold-resumes via
     `launch-role --resume <agent_session_id>` (which restores the exact `FACTORY_AGENT_SESSION_ID`
     and passes the harness's native resume flag: `pi --session-id`, `claude --resume`,
     `codex resume`, `opencode --session`).
3. **Non-Pi Feature Owner & Research role profiles (`coordinator_profiles.py`):**
   - Provision `.factory/agents/feature-owner/` with `AGENTS.md` (and `CLAUDE.md` pointer when
     `claude_code` is selected so Claude Code loads role instructions automatically in `cwd: "."`),
     `skills/feature-owner/SKILL.md`, `skills/herdr-delegation/SKILL.md`, and `grill_me_skill`.
   - Provision `.factory/agents/research/` with `AGENTS.md` / `CLAUDE.md` and
     `skills/research/SKILL.md`.

---

## Stage 3: Agent-driven Forgetful memory and Herdr plan UI

Replace Foreman's Pi-only, HTTP-server-only `pi-forgetful` extension coupling on `herdr` with
explicit agent-driven Forgetful CLI recall/capture in **both** Foreman and Feature Owner (no
automated background sidecar or extra hidden model calls), plus an optional `herdr-app` plan/fleet
mod:

```text
Foreman & Feature Owner (`pi` | `claude_code` | `codex` | `opencode` | `antigravity`)
  │  • `AGENTS.md` rules: explicit triggers for when to recall and when to capture
  │  • `skills/forgetful-memory/SKILL.md`: scoped native Forgetful CLI commands
  ▼
Forgetful Backend (Local SQLite `.factory/data/forgetful.db` OR Remote Server)
  ▲
Optional `herdr-app` Mod (`docs/herdr-mod/forgetful-factory/` -> live Plans & Fleet panel)
```

1. **Bundled `forgetful-memory` skill in Foreman and Feature Owner
   (`resources/herdr/skills/forgetful-memory/SKILL.md`):**
   - Provisioned into **both** `.factory/agents/foreman/skills/forgetful-memory/` and
     `.factory/agents/feature-owner/skills/forgetful-memory/` on `herdr` (omitting
     `pi-forgetful/factory.ts` and `forgetful.json`).
   - Uses the existing scoped native Forgetful CLI (`FACTORY_FORGETFUL_DIR`,
     `FACTORY_FORGETFUL_CONFIG_DIR`, `FACTORY_FORGETFUL_PROJECT_ID`) for memory discovery, recall,
     and capture (`tools list --category memory --json`, `tools info`, `query_memory`, `get_memory`,
     `create_memory`, `update_memory`, `link_memories`).
   - Works identically on **local SQLite** (`--local`) and **remote servers**
     (`--server "$FORGETFUL_SERVER"`), reusing the single shared CLI project scope with zero extra
     tokens or HTTP servers.
2. **Explicit recall & capture triggers in Foreman and Feature Owner `AGENTS.md`:**
   - **When to recall:** Before enriching a new feature plan or starting `grill-me`; when diagnosing
     recurring CI, deployment, or cross-repository issues; and before answering user questions about
     prior workspace architecture or operational decisions.
   - **When to capture:** When the user states a durable workspace preference or constraint; when an
     investigation uncovers a non-obvious cross-repository contract, environment quirk, or CI
     pitfall; or when recording durable context that spans plans (never capturing secrets/tokens or
     duplicating transient task state that belongs in Forgetful plan tasks or repository ADRs).
3. **Optional `herdr-app` Forgetful Plans & Fleet Mod (`docs/herdr-mod/forgetful-factory/`):**
   - Audited `herdr-app` mod (`mod.json`, `main.js`, `RECIPE.md`), exported only on explicit user
     request (`forgetful-factory herdr-mod --export <dir>` — never silently written into
     `~/.config/herdr-app`).
   - Renders active/waiting Forgetful plans, task checklists, unmet criteria, and `assigned_agent`
     claims correlated with live `hc` terminals (`factory.workspace` label tree + OSC 7501 status
     badges and one-click terminal focus).

---

## Stage 4: Harness-agnostic Foreman on `herdr`

With `HerdrForemanTerminal`, `HerdrForemanOwner`, `HerdrRoleLauncher`, native `hc` delegation, and
agent-driven `forgetful-memory` skills in place, Stage 4 lifts the final Pi-only assumption on
**Foreman** for `herdr` factories:

1. **Provider-neutral `AgentTeam` port & zero-Pi composition
   (`agents/ports.py`, `cli/bootstrap.py`):**
   - Replace Pi-named methods on `AgentTeam` (`choose_pi_home`, `save_pi_choice`, `pi_home`) with
     provider-neutral profile consent methods (`choose_shared_profile`, `save_profile_choice`,
     `shared_profile`, `uses_shared_profile`), and tighten `test_ports_and_models_name_no_provider`
     in `tests/test_architecture.py` to also forbid `\bpi\b` in `factory/` and `*/ports.py`.
   - Compose `PiInstall` (`pi`, Node 22.19+, npm) and `.factory/pi-profile.json` consent **only**
     when at least one configured role selects `pi`. A `herdr` factory using Claude Code, Codex, or
     OpenCode across all roles requires zero Pi/Node installation and no `~/.pi` directory.
2. **Multi-harness Foreman definitions & required guidance
   (`agent_definitions.py`, `agent_team.py`):**
   - When `runtime == "herdr"`, `foreman_launch()` and `selected_launch()` accept `pi`,
     `claude_code`, `codex`, and `opencode` as root Foreman (`antigravity` remains available for
     Feature Owner / Research / Implementation / Review until `agy` exposes interactive TUI hooks).
   - Enforce required Foreman guidance (`skills/foreman/SKILL.md`,
     `skills/factory-maintenance/SKILL.md`, `skills/herdr-delegation/SKILL.md`, `AGENTS.md`, and
     `APPEND_SYSTEM.md`) for every Foreman harness:
     - `pi` & `opencode`: native `agent.resources.skills` + `AGENTS.md`.
     - `claude_code`: provisioned local plugin directory
       (`.factory/agents/foreman/plugin/.claude-plugin/plugin.json` bundling the required Foreman
       skills) + `CLAUDE.md` referencing `AGENTS.md` and `APPEND_SYSTEM.md`.
     - `codex`: native `AGENTS.md` in Foreman's role `cwd` referencing the required skill files and
       `APPEND_SYSTEM.md`, verified by `selected_launch()`.
   - Preflight verifies Discord compatibility (`[discord]` requires a Foreman harness whose
     `launch-role` hook emits structured `text` events, which `pi`, `claude_code`, `codex`, and
     `opencode` all provide).
3. **`init --foreman-harness` & maintenance guidance (`cli/main.py`, `resources/foreman/`):**
   - Add `--foreman-harness` to `init` (defaulting to `'pi'` when omitted on noninteractive CLI
     calls; offering numbered Foreman harness choice in interactive `herdr` setup).
   - Update `resources/foreman/AGENTS.md` and `factory-maintenance/SKILL.md` so maintenance guidance
     explains folder-based `.factory/agents/<name>/` agent additions (no `roster` edits or `/reload`
     needed on `herdr`; edits and new agent folders take effect immediately on the next `hc run`,
     while root Foreman model/env changes still use a user-led restart).

---

## Implementation slices (vertical, test-first, single repository)

Every slice lives in `/home/scott/development/ai/forgetful-factory`, starts with failing
`unittest.TestCase` tests (TDD; importing `pytest` in `tests/` remains banned by Ruff `TID251`), and
keeps `ruff`, `lint-imports --no-cache`, `compileall`, 100-column checks, and `< 500`-line
`docs/architecture.md` green.

### Stage 1 slices (native `herdr-core` runtime)

- [x] **Slice 1.1 — Runtime settings, `HerdrHost` & `init --runtime`:**
  - Add `RuntimeSettings` (`runtime/model.py`), `HerdrHost` and `HerdrInstall`
    (`runtime/adapters/herdr.py`) with `SessionHostContract` and `ToolInstallerContract` tests.
  - Wire optional `runtime` / `[runtime]` (`kind`, `session`, `space`, `tab`, `ui_labels`) in
    `FactoryConfiguration`, `TomlConfigurationStore`, `cli/bootstrap.py`, and `cli/main.py`
    (`--runtime`; interactive `init` without `--runtime` defaults to `tmux` without adding a new
    stdin prompt so existing golden operator transcripts stay unchanged). Verify zero diffs on
    `test_saved_data.py` and `test_operator_transcripts.py`.
- [x] **Slice 1.2 — `HerdrClient`, `HerdrTarget` & fake/real `hc` test harness:**
  - Implement `agents/adapters/herdr/client.py` (`hc connect` JSON-RPC 2.0 client + `HerdrTarget`
    identity verification across `server_pid` restarts + configurable `herdr.space`/`herdr.tab`
    labels).
  - Build a deterministic fake `hc` JSON-RPC server in `tests/` (CI-safe without `hc` installed)
    plus real-`hc` contract tests (skipped only when `shutil.which('hc')` is `None`, isolated via
    `HC_SESSION` and scratch `XDG_*`).
- [x] **Slice 1.3 — `HerdrRoleLauncher`, OSC 7501 hooks, model catalog & `herdr-delegation`:**
  - Implement `agents/adapters/herdr/launcher.py` (`.factory/runtime/herdr/launch-role`), OSC 7501 +
    `events.jsonl` hooks for Pi and worker harnesses (`claude_code`, `codex`, `opencode`,
    `antigravity`), depth and `can_delegate` enforcement, `--auto-approve` gating, `-P` safe-path
    execution, `agents/adapters/herdr/model_catalog.py`, and bundled
    `resources/herdr/skills/herdr-delegation/SKILL.md`.
- [x] **Slice 1.4 — `HerdrForemanTerminal`, `HerdrForemanOwner` & composition wiring:**
  - Implement `agents/adapters/herdr/terminal.py` and `owner.py` (plain `watch`, persistent
    `foreman`, `--attach`, `watch --start/--status/--stop`, Linux `pidfd` + 1s `HerdrTarget`
    polling, Discord `ForemanReply` tap, and dual `tmux`/`herdr` owner target validation), and wire
    `herdr-delegation` provisioning (omitting `agentshell.ts`) + `list_native_models` in
    `CoordinatorProfiles` / `PiAgentTeam` / `cli/bootstrap.py`.
- [x] **Slice 1.5 — Full-fleet `hc` lifecycle validation, ADR & Mycelium refresh:**
  - Add `tests/test_herdr_lifecycle.py` verifying plain `watch`, Discord replies, persistent
    `foreman`, `--attach`, `watch --start/--status/--stop`, `pidfd` uncertainty, configurable
    `herdr.space`/`herdr.tab` labels, and live `Foreman -> Feature Owner -> Workers` `hc run` /
    `<hc from="...">` / `hc wait` coordination with OSC 7501 statuses (zero model API calls).
  - Update `factory-maintenance/SKILL.md`, write `docs/adrs/herdr-runtime.md`, update
    `docs/architecture.md`, `docs/configuration.md`, `docs/plan.md`, `README.md`, and regenerate
    `docs/assets/mycelium_class_diagram.md`.

### Stage 2 slices (harness-agnostic Feature Owner & Research on `herdr`)

- [x] **Slice 2.1 — Multi-harness `launch-role` session tracking & `--resume`:**
  - Add `FACTORY_AGENT_SESSION_ID` allocation, `.factory/runtime/herdr/sessions/` persistence, and
    per-harness cold `--resume` mapping across `pi`, `claude_code`, `codex`, `opencode`, and
    `antigravity`, plus optional-effort and roster-free `agent.json` support on `herdr`.
- [x] **Slice 2.2 — `init` setup & CLI installers for non-Pi Feature Owner and Research:**
  - Lift Pi-only blocks on `feature-owner` and `research` when `runtime == "herdr"`, add
    `--feature-owner-harness` and `--research-harness` + numbered wizard selection, provision
    `CLAUDE.md` bridges where needed, and add non-Pi CLI `ToolInstaller` checks.
- [x] **Slice 2.3 — Live `hc` + cold-resume ownership lifecycle & docs:**
  - Update `foreman/SKILL.md` and `feature-owner/SKILL.md` for `FACTORY_AGENT_SESSION_ID` +
    `HC_TERMINAL_ID` live `hc send` vs cold-resume recovery; add
    `tests/test_herdr_multi_harness_owners.py`, write `docs/adrs/herdr-role-harnesses.md`, and
    refresh docs and Mycelium.

### Stage 3 slices (agent-driven Forgetful memory & Herdr plan UI)

- [x] **Slice 3.1 — Native CLI `forgetful-memory` skill & Foreman/Feature Owner `AGENTS.md` rules:**
  - Provision `forgetful-memory` skill into both Foreman and Feature Owner on `herdr`, add explicit
    recall and capture guidance to both `AGENTS.md` templates, verify memory tool catalog access on
    both `--local` SQLite and `--server`, and omit `pi-forgetful` / `forgetful.json` on `herdr`.
- [x] **Slice 3.2 — Optional `herdr-app` Forgetful Plans & Fleet mod + docs:**
  - Ship opt-in `herdr-app` mod (`docs/herdr-mod/forgetful-factory/` + `--export`), write
    `docs/adrs/herdr-forgetful-memory.md`, and refresh docs and Mycelium.

### Stage 4 slices (harness-agnostic Foreman on `herdr`)

- [x] **Slice 4.1 — Provider-neutral `AgentTeam` port & zero-Pi composition:**
  - Provider-neutralize `agents/ports.py` (`AgentTeam`), tighten `test_architecture.py` to ban `pi`
    in `factory/` and `*/ports.py`, and require `PiInstall` / `.factory/pi-profile.json` only when
    at least one role selects `pi`.
- [x] **Slice 4.2 — Multi-harness Foreman definitions & required-guidance packaging:**
  - Generalize `foreman_launch()` and `selected_launch()` on `herdr` for `pi`, `claude_code`
    (provisioned local plugin + `CLAUDE.md`), `codex` (`AGENTS.md`), and `opencode` (`skills`).
- [x] **Slice 4.3 — `init --foreman-harness`, full zero-Pi lifecycle validation & docs:**
  - Add `--foreman-harness` + numbered wizard choice on `herdr`, update reload/restart and
    folder-based agent maintenance guidance in `AGENTS.md` and `factory-maintenance/SKILL.md`,
    validate a zero-Pi `herdr` factory end-to-end (Foreman + Feature Owner + custom agent folder +
    workers + Discord relay + local-SQLite Forgetful CLI memory), write
    `docs/adrs/herdr-foreman-harnesses.md`, refresh Mycelium, and run full package/SonarQube/review
    gates.
