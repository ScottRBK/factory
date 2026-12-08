# Herdr runtime adapter (`herdr-core` / `hc`)

When `runtime = "herdr"` is configured, Factory runs Foreman and its entire delegation tree
natively inside [`herdr-core`](https://github.com/ScottRBK/herdr) (`hc`) terminals over JSON-RPC
2.0 and `hc`'s built-in multi-agent CLI—with zero `AgentShell` and zero `pi-agentshell-extension`
on the `herdr` runtime path. Back to [architecture](../architecture.md),
[issue watcher](issue-watcher.md), [agent definitions](agent-definitions.md),
[Herdr memory](herdr-forgetful-memory.md), and the
[Herdr adapter plan](../plans/herdr_runtime_adapter.md).

## Context

On the default `tmux` runtime, Foreman and Feature Owner rely on `agent-shell-py` (`AgentShell`)
and the bundled `pi-agentshell-extension` for terminal hosting, child process trees, and reply
streaming. That stack hides child work behind extension subagent calls and couples coordination to
Pi + `AgentShell`.

`herdr-core` (`hc`) already provides persistent PTY terminals, parent-child ancestry, OSC 7501
status tracking, `<hc from="...">` inter-terminal messaging, `hc attach`, and event-driven
`hc wait`. Wrapping `AgentShell` inside `hc` would duplicate abstractions across three
repositories. Instead, Stage 1 adds `herdr` as a peer `[runtime]` adapter inside Factory while
keeping `tmux` untouched on its existing Pi + `AgentShell` stack.

## Decision

### 1. Optional `[runtime]` configuration and `SessionHost` adapter

- `RuntimeSettings` and `runtime_from_mapping` (`runtime/model.py`) accept omitted config (default
  `tmux`), shorthand `runtime = "herdr"`, or a `[runtime]` table with `kind` and optional
  `session`, `space`, `tab`, and `ui_labels` (default `true`).
- `TomlConfigurationStore.save` writes nothing for default `tmux` (`runtime is None`), preserving
  existing `.factory/factory.toml` layouts without migration.
- `HerdrHost` and `HerdrInstall` (`runtime/adapters/herdr.py`) implement `SessionHost` and
  `ToolInstaller`. `init --runtime tmux|herdr` persists `[runtime]`, and `cli/bootstrap.py`
  composes `(PiInstall, HerdrInstall, ForgetfulInstall)` on `herdr`—omitting `TmuxInstall` and
  `AgentShellRuntimeInstall`.
- `HerdrHost.enter` prints `Enter Foreman: hc attach <terminal_id> (detach with Ctrl+\)`,
  prefixing `HC_SESSION=<session>` only for explicit non-default sessions, attaches interactively
  when stdin is a TTY, and refuses self-attach when `HC_TERMINAL_ID` matches in the same session.

### 2. Direct JSON-RPC 2.0 client and `HerdrTarget` identity

`HerdrClient` (`agents/adapters/herdr/client.py`) speaks line-delimited JSON-RPC 2.0 over
`hc connect --json [--session <session>]` using stdlib `asyncio` subprocess pipes:

- **RPC surface:** `server.status`, `terminal.run`, `terminal.get`, `terminal.send`,
  `terminal.keys`, `terminal.read`, `terminal.kill`, `terminal.rm`, and `events.subscribe`.
- **`HerdrTarget` identity:** Captures `(session, core_id, server_pid, terminal_id, created_ms,
  terminal_pid)`. `verify_target` checks `session`, `core_id`, `terminal_id`, `created_ms`,
  `terminal_pid`, and `state == "live"`, intentionally allowing `server_pid` to change so live
  Foreman terminals survive `hc server restart` and `hc update`.
- **UI grouping labels:** Root Foreman `terminal.run` sets `no_parent=True`, `no_notify=True`,
  and scoped `env`. `foreman_labels` attaches `factory.workspace` and `factory.role = "foreman"`.
  When `ui_labels = true`, it also sets `herdr.space` (configured `space` or sanitized workspace
  folder name, falling back to `"factory"`) and `herdr.tab` (configured `tab` or `"foreman"`),
  grouping Foreman and its child tree in `herdr-app`. When `ui_labels = false`, `herdr.*` labels
  are omitted.

### 3. Native `hc` delegation and folder-based role launcher

- On `herdr`, `CoordinatorProfiles` provisions `resources/herdr/skills/herdr-delegation/SKILL.md`
  into Foreman and Feature Owner and omits `agentshell/extensions/agentshell.ts`, leaving
  `roster` disabled (`{"enabled": false, "roles": []}`). `PiAgentTeam.selected_launch` requires
  `foreman`, `factory-maintenance`, and `herdr-delegation` skills on `herdr`.
- `prepare_foreman_launch` writes `.factory/runtime/herdr/launch-role` (`herdr_role_launcher`
  invoking `python -P -m forgetful_factory.agents.adapters.herdr.launcher`) and sets
  `FACTORY_HERDR_LAUNCH` and `FACTORY_HIDDEN_ENV`, omitting `PI_AGENTSHELL_ROSTER_FILE`.
- `launch-role` discovers `.factory/agents/<name>/` folders dynamically (`--list`, `AGENTS.md`,
  `skills/`, and optional flat or envelope `agent.json`) without parent `roster` pointers. It
  strips chat/Forgetful secrets (`DISCORD_BOT_TOKEN`, `FORGETFUL_TOKEN`, `UNDICI_USE_MILO`,
  `[discord].token_variable`, `FACTORY_HIDDEN_ENV`), enforces `FACTORY_AGENT_DEPTH <
  FACTORY_MAX_AGENT_DEPTH` (`0` -> `1` -> `2`) and `can_delegate`, gates native approval-bypass
  flags behind explicit `--auto-approve`, and discovers models via `model_catalog.py`.
- Per-harness hooks (`pi` extension, `claude_code` `--settings` hooks, `codex` `--no-daemon`
  `notify`, `opencode` `OPENCODE_CONFIG_CONTENT` plugin, and `antigravity` launcher/PTY wrapper)
  emit OSC 7501 (`idle`, `working`, `blocked`, `done`, `error`) and append structured `ready`,
  `text`, and `turn_error` records to Foreman's private `0600` `events.jsonl`.
- Foreman and Feature Owner coordinate subagents via `hc run --bg`, `hc wait`, `hc send`
  (`<hc from="...">`), `hc read`, `hc get`, `hc kill`, and `hc rm`, keeping Feature Owner
  terminals live and steerable across clarification rounds.

### 4. Foreman supervision, `pidfd` liveness, and Discord replies

- `HerdrForemanTerminal` (`agents/adapters/herdr/terminal.py`) handles plain `watch`: waits for
  `ready` in `events.jsonl`, yields `ForemanReply` items from `text` and `turn_error` events to
  `ChatRelay` (Discord), verifies `HerdrTarget` before `send_text`, gives `terminal.send` a `70s`
  budget (`hc` holds `terminal.send` for up to 60s while a human has an unsent draft), treats
  pre-delivery `blocked` rejections as clean non-delivery without writing to the PTY or latching
  permanent uncertain-delivery state (whereas mid-flight transport/RPC errors do latch it), and
  kills/removes only verified owned targets on `close()`.
- `HerdrForemanOwner` and `HerdrOwnerDaemon` (`agents/adapters/herdr/owner.py`) supervise
  persistent `foreman` and `watch --start/--status/--stop` (`BorrowedForemanTerminal` over
  `--owner-fd`) using `events.subscribe`, Linux `pidfd_open`, and 1-second `verify_target` polling.
- `owner_client.py` validates both `tmux` targets and `HerdrTarget` payloads on control replies.

## Consequences and failure modes

- **No `AgentShell` on `herdr`:** Fleet terminals are visible and attachable (`hc attach`), while
  `tmux` factories remain unchanged.
- **Fail-closed supervision:** Sudden process exit without confirmed `hc` `finished` state within
  `_PIDFD_CONFIRM_GRACE`, unreachable `hc`, or recycled `(core_id, terminal_id, created_ms,
  terminal_pid)` identity latches `foreman = "unknown"` (`observation = "saved"` with recovery
  guidance) and never kills or auto-replaces Foreman. Transport errors on `send_text` latch
  `delivery uncertain` without automatic retry.
- **Child environment boundary under `hc run`:** `hc run` starts child terminals from the `hc`
  core daemon's environment rather than forwarding arbitrary `FACTORY_*` shell variables from the
  parent terminal. `launch-role` embeds `--workspace`, persists non-secret scoped defaults in
  `.factory/runtime/herdr/root-env.json` (`0600`), and records terminal ancestry depth under
  `.factory/runtime/herdr/terminals/<id>.json` (`0600`) queried via `HerdrClient.get_terminal_sync`,
  preserving `FACTORY_WORKSPACE`, `FACTORY_FORGETFUL_*`, and `FACTORY_AGENT_DEPTH` (`0 -> 1 -> 2`)
  across `hc run` boundaries automatically.
- **Channel and isolation scope:** Discord relay runs only with plain `watch`; persistent `foreman`
  warns when `[discord]` is set. Automated tests isolate `HC_SESSION` and scratch `XDG_*` paths so
  `hc server stop` never affects a user's `default` `hc` session.
