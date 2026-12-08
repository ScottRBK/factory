# Herdr agent-driven Forgetful memory and plan UI

When `runtime = "herdr"` is selected, Factory replaces Foreman's Pi-only, HTTP-only
`pi-forgetful` extension coupling with agent-driven Forgetful CLI memory in both Foreman and the
Feature Owner, plus an opt-in `herdr-app` mod for plans and live fleet inspection.

Back to [architecture](../architecture.md), [Foreman memory](foreman-memory.md), and the
[Herdr adapter plan](../plans/herdr_runtime_adapter.md).

## Context

On the `tmux` runtime, Foreman relies on the bundled `pi-forgetful` Pi extension
(`pi-forgetful/factory.ts`) and `forgetful.json` for two capabilities:

1. Automatic pre-turn recall and background memory capture over Forgetful's HTTP `/api/v1` API.
2. An interactive `/forgetful plans` TUI view inside Pi.

That design has two structural limits when moving to `runtime = "herdr"`:

- **Harness coupling:** `pi-forgetful` runs only inside Pi. On `herdr`, Feature Owners (Stage 2)
  and Foreman (Stage 4) can run on `pi`, `claude_code`, `codex`, `opencode`, or `antigravity`.
- **Transport split:** As recorded in the
  [Foreman memory ADR](foreman-memory.md#local-setup-and-the-current-transport-difference),
  `pi-forgetful` requires an HTTP Forgetful server and cannot read a local SQLite database
  (`.factory/data/forgetful.db`), forcing local factories into CLI-only planning without memory UI
  or automatic recall/capture.

## Decision

### 1. Agent-driven `forgetful-memory` skill and `AGENTS.md` triggers (Implemented — Slice 3.1)

Instead of building a background memory sidecar or extra per-turn LLM extraction loop on `herdr`,
Factory provisions a shared `forgetful-memory` skill into **both** Foreman and Feature Owner role
folders (`.factory/agents/foreman/skills/forgetful-memory/` and
`.factory/agents/feature-owner/skills/forgetful-memory/`) and adds explicit recall and capture
rules to both `AGENTS.md` templates:

- **Shared CLI scope:** Agents run inside `"$FACTORY_FORGETFUL_DIR"` with per-command
  `XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR"` and `"$FACTORY_FORGETFUL_EXECUTABLE"`,
  passing `--local --json` or `--server "$FORGETFUL_SERVER" --json` and scoping queries/writes to
  `project_ids: [<FACTORY_FORGETFUL_PROJECT_ID>]` (`strict_project_filter: true` for isolated
  recall):
  - `tools list --category memory --local|--server "$FORGETFUL_SERVER" --json`
  - `tools info TOOL --local|--server "$FORGETFUL_SERVER" --json`
  - `call TOOL --args JSON --local|--server "$FORGETFUL_SERVER" --json` for `query_memory`,
    `get_memory`, `create_memory`, `update_memory`, and `link_memories`.
- **Local and server parity:** The same skill and commands work identically against local SQLite
  and remote HTTP servers without extra bearer-token files (`forgetful-auth.json`) or separate
  HTTP daemons.
- **Explicit triggers instead of hidden hooks:**
  - *Recall* before enriching a new feature plan or starting `grill-me`, when diagnosing recurring
    CI/deployment/cross-repository issues, and before answering user questions about prior
    workspace decisions.
  - *Capture* when the user states durable workspace preferences or constraints, when an
    investigation uncovers non-obvious cross-repository contracts or environment/CI pitfalls, or
    when recording durable context that spans plans. Agents never store secrets/tokens or duplicate
    transient task status that belongs in Forgetful plan tasks or repository ADRs.
- **No `pi-forgetful` provisioning on `herdr`:** `herdr` setups omit `pi-forgetful/factory.ts` and
  `forgetful.json`, keeping `tmux` untouched on its existing Pi + `AgentShell` + `pi-forgetful`
  stack.

### 2. Opt-in `herdr-app` Forgetful Plans & Fleet mod (Implemented — Slice 3.2)

To give operators a live graphical view of plans and running agents without requiring Pi's TUI:

- Factory bundles an audited `herdr-app` mod (`mod.json` and pure ESM GPUI `main.js`) under
  package resources (`herdr/mod/forgetful-factory`) and documents it under
  `docs/herdr-mod/forgetful-factory/` with `RECIPE.md`.
- The mod discovers active Factory workspaces from `herdr` terminals carrying the root
  `factory.workspace` label, reads each workspace's `.factory/factory.toml` `[forgetful]` section,
  and renders a plans-first adaptive view (master-detail above `620px`, inline accordion when
  docked narrow) with a pinned `Workspace` strip for Foreman and unlinked terminals:
  - **Transport & caching:** Local loopback `server` setups use unauthenticated `GET /api/v1/plans`
    and `GET /api/v1/tasks` for sub-50 ms refreshes, falling back automatically to parallel
    `herdr.exec` (`forgetful call list_plans` and `query_tasks` via safe argument arrays, never a
    shell) for local SQLite, remote HTTPS servers, or remote machines. `localStorage` provides
    per-workspace stale-while-revalidate caching alongside native GPUI spinners and skeleton cards.
  - **Plan-to-agent correlation:** Live non-root agents link to open plans through task
    `assigned_agent` UUIDs resolved via `.factory/runtime/herdr/sessions/<uuid>.json`
    (`hc_terminal_id` and `hc_created_ms`), `.factory/worktrees/<slug>` `cwd` matches against
    `external_ref`, ordered upward/downward non-root parent propagation, and unambiguous terminal
    name hints (never rendering raw UUIDs).
- **Explicit export only:** Factory never writes into `~/.config/herdr-app` automatically during
  `init`, `watch`, `foreman`, or `update`. Users opt in with `forgetful-factory herdr-mod
  --export <dir>`, which refuses symlinks and refuses overwriting modified files unless `--force`
  is supplied.

## Consequences

- **Zero extra LLM cost or hidden sidecars:** Memory recall and capture occur only when Foreman or
  Feature Owner decides they are warranted, using the active conversation context directly.
- **Full harness portability:** `pi`, `claude_code`, `codex`, `opencode`, and `antigravity` share
  one native CLI workflow for plans, tasks, and memories.
- **Reliance on agent compliance:** Omitting pre-turn hooks trades deterministic automatic recall on
  every prompt for simplicity, zero background token burn, and SQLite/server parity. Explicit
  `AGENTS.md` instructions mitigate missed recall/capture at planning and diagnostic boundaries.
- **Clear user-config boundary:** Requiring `--export` preserves user control over
  `~/.config/herdr-app` and keeps Factory out of desktop UI state unless the user chooses to install
  the mod.
