# Harness-agnostic Feature Owner and Research on Herdr

## Status

Implemented for the `herdr` runtime (Stage 2, Slices 2.1–2.3). Default `tmux` factories remain on
Pi + `AgentShell` and keep `feature-owner` and `research` restricted to `pi`.

## Context

On `tmux`, `pi-agentshell-extension` manages subagent delegation and requires `feature-owner` and
`research` to run as Pi roles with a static `roster` tree and `PI_SESSION_ID`. Stage 1 replaced
that runtime path on `herdr` with native `hc` terminals (`hc run --bg`, `hc send`, `hc wait`) and
folder-based role discovery via `.factory/runtime/herdr/launch-role`, removing the technical
coupling to Pi for delegated roles.

## Decision

When `runtime = "herdr"`, `feature-owner` and `research` (along with `implementation` and `review`)
support `pi`, `claude_code`, `codex`, `opencode`, and `antigravity`:

1. **Setup & validation (`agents/model.py`, `cli/main.py`, `cli_install.py`):**
   - `InitialAgentChoices` includes `feature_owner_agent_harness: str = 'pi'`.
   - `validate_initial_agents(..., allow_non_pi_owners=False)` keeps provider-neutral naming and
     enforces Pi-only owners by default (`tmux`), while `allow_non_pi_owners=True` (`herdr`)
     validates against `WORKER_HARNESSES` and `WORKER_EFFORTS[harness]`.
   - `WORKER_EFFORTS['opencode'] == ()`: `opencode` omits CLI effort (`effort: null` or omitted in
     `agent.json`), and `read_definition()` accepts `effort: null`/omitted for `opencode` plus
     optional boolean `can_delegate`.
   - `init` adds `--feature-owner-harness` and `--research-harness` (defaulting to `'pi'` in
     non-interactive flag mode when omitted, and offering numbered selection in interactive `herdr`
     setup without changing any `tmux` prompts).
   - `HarnessCliInstall` checks PATH via `executable_path(workspace)` for required non-Pi binaries
     (`claude`, `codex`, `opencode`, `agy`) and refuses unreviewed automatic installation.

2. **Instruction & skill delivery across harnesses:**
   - `CoordinatorProfiles` writes `'agent_type': harness` and `'roster': {'enabled': False, ...}`
     on `herdr`, omitting Pi-only resource keys when `harness != 'pi'` while retaining `cwd: '.'`
     and `resources.skills` (`['./skills', grill_me_skill]` for `feature-owner`, `['./skills']` for
     `research`).
   - When `feature-owner` or `research` selects `claude_code`, `CoordinatorProfiles` writes
     `CLAUDE.md` containing `@AGENTS.md\n` so stock `claude` loads role instructions in `cwd`.
   - `_build_claude_command` in `launcher.py` also appends `role.agents_md` via
     `--append-system-prompt` when `role.directory == launch_cwd` and no `CLAUDE.md` exists (e.g.
     folder-only custom roles), and always includes selected skill paths without duplicating
     `AGENTS.md` when `CLAUDE.md` is present.
   - For non-root `herdr` launches, `launcher.py` supplies short child-reporting guidance across all
     five harnesses (targeting the verified parent terminal ID when available, or falling back to
     the parent ID from the task assignment) so child roles know reporting results or blockers back
     via `hc send` is permitted despite read-only or `can_delegate=false` rules. Pi appends it via
     the `herdr-pi-events.mjs` `before_agent_start` hook (preserving native `APPEND_SYSTEM.md`
     discovery), and OpenCode launches children with `--standalone` so per-child
     `herdr-reporting.md` files cannot leak across a shared background service.

3. **Session tracking, live `hc` steering, and cold `--resume`:**
   - `launch-role` injects `FACTORY_AGENT_SESSION_ID` (and `PI_SESSION_ID` for `pi`) and persists
     `{agent_session_id, hc_terminal_id, role, harness, cwd, native_session_id}` under
     `.factory/runtime/herdr/sessions/<agent_session_id>.json` (`0600`).
   - Root `launch-role` persists non-secret scoped environment defaults in
     `.factory/runtime/herdr/root-env.json` (`0600`) and terminal depth records under
     `.factory/runtime/herdr/terminals/<id>.json` (`0600`), so `hc run` child spawns (which inherit
     the `hc` server environment) retain `FACTORY_FORGETFUL_*`, `FACTORY_WORKSPACE`, and
     delegation-depth enforcement.
   - Native session IDs are captured by hooks (`pi` `session_start`, `claude_code` `SessionStart`,
     `codex` `agent-turn-complete`, `opencode` `session.created`, `antigravity` `.agents/hooks.json`
     `SessionStart`/`Stop` reading `conversationId`) and mapped on `--resume <agent_session_id>` to
     `pi --session-id`, `claude --resume`, `codex resume`, `opencode --session`, and
     `agy --conversation`.
   - Both `foreman/SKILL.md` and `feature-owner/SKILL.md` use
     `"${FACTORY_AGENT_SESSION_ID:-$PI_SESSION_ID}"` for Forgetful `claim_task` ownership, keep
     `feature-owner` terminals live across `grill-me` rounds via `hc send`, and verify
     `hc get <owner>` before steering live terminals or cold-resuming exited ones.

## Consequences

- `tmux` `agent.json` definitions, bundled Pi extensions, Pi-only coordinator validation, and
  golden CLI transcripts remain byte-identical, while shared `AGENTS.md` templates gain Forgetful
  CLI recall/capture guidance.
- Foreman itself remains `pi` in Stage 2; multi-harness Foreman support follows in Stage 4.
- Custom `.factory/agents/<role>/` folders on `herdr` inherit root defaults or override
  `agent_type` / `model` / `effort` without parent `roster` updates or `/reload`.
