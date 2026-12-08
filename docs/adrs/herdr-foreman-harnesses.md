# Harness-agnostic Foreman and zero-Pi `herdr` factories

## Status

Implemented for the `herdr` runtime (Stage 4, Slices 4.1–4.3). Default `tmux` factories remain
on Pi + `AgentShell` with Pi-only Foreman and Feature Owner setup. Back to
[architecture](../architecture.md), [Herdr runtime](herdr-runtime.md),
[role harnesses](herdr-role-harnesses.md), and the
[Herdr adapter plan](../plans/herdr_runtime_adapter.md).

## Context

Stages 1–3 moved `runtime = "herdr"` execution to native `herdr-core` (`hc`) terminals, unlocked
non-Pi harnesses for `feature-owner`, `research`, `implementation`, and `review`, and replaced
Pi-only `pi-forgetful` hooks with an agent-driven `forgetful-memory` skill. Three Pi couplings
remained:

1. `agents/ports.py` named Pi in `AgentTeam` methods (`choose_pi_home`, `save_pi_choice`,
   `pi_home`) and `list_models(..., harness: str = 'pi')`, and `tests/test_architecture.py` only
   checked `github|gitlab|codeberg|linear|tmux|herdr|agent_?shell`, missing `\bpi\b`.
2. `cli/bootstrap.py` always included `PiInstall` (`pi`, Node 22.19+, npm) on `herdr`, and `init`,
   `watch`, and `foreman` unconditionally requested/validated `.factory/pi-profile.json` and
   `PI_CODING_AGENT_DIR`.
3. `foreman_launch()` and `PiAgentTeam.selected_launch()` required root Foreman `agent_type == 'pi'`
   and only validated Pi skill/extension lists rather than harness-specific Foreman guidance
   delivery.

## Decision

### 1. Provider-neutral `AgentTeam` port and `pi` architecture guard (Slice 4.1)

- **`agents/ports.py` and `tests/contracts/agents.py`:** `AgentTeam` now defines provider-neutral
  `choose_shared_profile()`, `save_profile_choice()`, `shared_profile()`, and
  `uses_shared_profile(*, harnesses=())`, with `list_models(..., harness: str = ..., cwd=None)`
  using an ellipsis default so zero `\bpi\b` tokens remain in `agents/ports.py`. `PiAgentTeam`
  implements those contract methods (retaining internal Pi helper names and default
  `harness='pi'` in the adapter).
- **`tests/test_architecture.py`:** `test_ports_and_models_name_no_provider` now enforces
  `re.compile(r'\bpi\b', re.IGNORECASE)` across all `*/ports.py` and `factory/**/*.py` files,
  permitting only the preserved user-facing status string in `factory/services/watch_factory.py`
  (`'Submitted ... to Pi (submission only).'`). `agents/model.py` defines `FOREMAN_HARNESSES`
  (without `herdr` or `tmux` substrings), re-exported as `FOREMAN_HERDR_HARNESSES` in
  `agents/adapters/herdr/cli_install.py`. `chat_relay.py` comments were aligned from `Pi` to
  `Foreman`.

### 2. Zero-Pi composition and lazy shared-profile consent (Slices 4.1 & 4.3)

- **`configured_workspace_harnesses` (`agent_definitions.py`):** Inspects `foreman_agent_file` (or
  `factory.toml`'s `foreman_agent_file`) and `.factory/agents/*/agent.json` to collect unique
  configured `agent_type` values without imposing edits on untouched `tmux` factories.
- **Conditional `PiInstall` (`cli/bootstrap.py`):** On `tmux`, `build_tools` retains
  `(PiInstall, TmuxInstall, ForgetfulInstall, AgentShellRuntimeInstall)`. On `herdr`, it resolves
  active harnesses from callers (during `init`) or `configured_workspace_harnesses(workspace)` (on
  subsequent commands):
  - When `active` is non-empty and `'pi'` is absent, `PiInstall` is omitted so `pi`, `node`, and
    `npm` are never required on `PATH`.
  - `HarnessCliInstall` is appended for non-Pi binaries (`claude`, `codex`, `opencode`, `agy`),
    leaving an empty uninitialized `herdr` workspace on `[HerdrInstall, ForgetfulInstall]` or
    defaulting `PiInstall` when no role harness choice is yet known.
- **Conditional profile & runtime validation (`PiAgentTeam`, `cli/main.py`):**
  `uses_pi_profile()` returns `False` on `herdr` whenever configured or selected harnesses exclude
  `'pi'` and no `.factory/pi-profile.json` exists. `list_models()`, `validate_setup()`,
  `optional_shared_profile()`, `foreman`, `watch`, and `init --finalize` pass `pi_home=None` into
  `role_environment` in zero-Pi mode instead of requiring `~/.pi/agent` consent. When interactive
  `herdr` `init` selects `'pi'` for Foreman or a downstream role after skipping upfront consent,
  `_start_initial_setup` requests shared Pi consent and runs `PiInstall` lazily at selection time.

### 3. Multi-harness Foreman definitions and required guidance packaging (Slice 4.2)

- **Supported root Foreman harnesses:** `FOREMAN_HARNESSES = ('pi', 'claude_code', 'codex',
  'opencode', 'antigravity')` on `herdr`. Antigravity (`agy`) mounts `.agents/hooks.json`
  (`SessionStart`, `PreInvocation`, `PreToolUse`, `PostToolUse`, `Stop`), `.agents/skills.json`
  entries for selected skills, and `Stop` transcript `PLANNER_RESPONSE` extraction for
  `events.jsonl` and Discord relay (`[discord]` validation in `build_watcher` enforces
  `FOREMAN_HERDR_HARNESSES` on `herdr`).
- **Setup choices (`InitialAgentChoices`):** `foreman_agent_harness: str = 'pi'` is appended after
  existing fields so positional callers stay compatible. `foreman_agent_effort: str | None = None`
  allows `opencode` to omit effort (`WORKER_EFFORTS['opencode'] == ()`) while defaulting `pi` /
  `claude_code` / `codex` Foreman effort when non-Pi setups are validated.
- **Required Foreman guidance across harnesses:**
  - `foreman_launch(..., runtime_kind=...)` accepts `FOREMAN_HERDR_HARNESSES` on `herdr` (returning
    `'agent_type'`) while keeping `tmux` restricted to `'pi'` with unchanged keys.
  - `HerdrForemanTerminal.__init__` accepts `agent_type: str | None = None`.
  - `CoordinatorProfiles._prepare_foreman_resources` packages per-harness starter guidance:
    - `claude_code`: writes `CLAUDE.md` (`@AGENTS.md\n@APPEND_SYSTEM.md\n`), packages the local
      plugin `.factory/agents/foreman/plugin/.claude-plugin/plugin.json` with `plugin/skills`
      symlinked to `../skills` (and `selected_launch()` verifying skill presence and byte parity),
      and records `{'skills': ['./skills'], 'plugins': ['./plugin']}`.
    - `codex` / `opencode` / `pi`: retains `./skills` (plus `hide-tools/index.ts` for `pi` on
      `herdr`, omitting `agentshell.ts` and `pi-forgetful`).
  - `PiAgentTeam.selected_launch()` requires `AGENTS.md` and `APPEND_SYSTEM.md` in Foreman's
    directory on `herdr`, plus `CLAUDE.md` and `.claude-plugin/plugin.json` when
    `agent_type == 'claude_code'`.
  - `herdr/launcher.py` (`_role_guidance_text`, `_build_claude_command`, `_build_opencode_command`)
    delivers `APPEND_SYSTEM.md` cleanly for Codex (`developer_instructions`), OpenCode
    (`instructions` + `skills.paths`), and Claude Code (`--plugin-dir`, avoiding duplicate
    `APPEND_SYSTEM.md` injection when `CLAUDE.md` already includes `@APPEND_SYSTEM.md`).

### 4. `init --foreman-harness` and maintenance guidance (Slice 4.3)

- `init` adds `--foreman-harness` (rejecting non-Pi values unless `--runtime herdr`), offers a
  numbered `Foreman harness` choice during interactive `herdr` setup (while flag-driven invocations
  supplying `--foreman-model` without `--foreman-harness` keep defaulting to `'pi'`), and leaves
  `tmux` prompts untouched.
- `resources/foreman/AGENTS.md` and `skills/factory-maintenance/SKILL.md` document multi-harness
  Foreman configurations, clarify that `/reload` is Pi-specific, and explain that folder-only
  `.factory/agents/<name>/` additions on `herdr` take effect immediately on the next `hc run`
  while root Foreman configuration/model edits use a user-led restart.

## Consequences

- A `herdr` factory configured exclusively with `claude_code`, `codex`, `opencode`, and/or
  `antigravity` runs full end-to-end orchestration (`init`, `--finalize`, `foreman`, `watch`,
  Discord relay, `update`, `hc` delegation, and local-SQLite/server `forgetful` memory) with
  zero `pi`, `node`, or `npm` installation and without creating `.factory/pi-profile.json`.
- Mixed teams (`pi` + non-`pi`) still validate `.factory/pi-profile.json` and `PiInstall`.
- All five `herdr` harnesses (`pi`, `claude_code`, `codex`, `opencode`, `antigravity`) are
  supported uniformly across Foreman, Feature Owner, Research, Implementation, and Review.
