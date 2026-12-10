# Per-agent context compaction

## Status

Implemented for the `herdr` runtime across all five supported harnesses (`pi`, `claude_code`,
`codex`, `opencode`, and `antigravity`), covering both root Foreman and child roles. Back to
[architecture](../architecture.md), [configuration](../configuration.md), and
[Foreman harnesses](herdr-foreman-harnesses.md).

## Context

Long-lived sessions on 1M-context models (such as Foreman or Feature Owner sessions running on
Antigravity Neon, Codex, Claude Code, Pi, or OpenCode) can accumulate hundreds of thousands of
tokens before hitting each harness's default compaction limit. Users want a single,
harness-agnostic way to cap active context per role folder (for example, compacting Foreman at
300,000 tokens while leaving short-lived workers on defaults) without leaking settings between
parent and child agents.

Terminal orchestration (`herdr-core` / `hc`) only observes PTY streams and OSC 7501 status; it has
no token visibility, and slash commands such as `/compact` are client-side commands rather than
model tools. Compaction therefore needs a harness-agnostic configuration contract backed by thin
harness-aware adapters inside `herdr/launcher.py` and the Foreman supervisors.

## Decision

### 1. Per-agent `compaction` schema in `agent.json`

Each `.factory/agents/<role>/agent.json` accepts an optional `compaction` object (in both the
`{"agent": {...}, "roster": {...}}` wrapper and flat `herdr` role formats):

```json
{
  "compaction": {
    "max_tokens": 300000
  }
}
```

- `agents/model.py` defines `MAX_COMPACTION_TOKENS = 9_007_199_254_740_991`,
  `CompactionSettings(max_tokens: int | None = None)`, and `validate_compaction()` with no provider
  or harness references.
- When `compaction` is omitted or `{}`, the harness keeps its native default behavior.
- When `max_tokens` is set, it must be a positive integer within `1..9_007_199_254_740_991`
  (`bool`, floats, strings, zero, negative values, values above the JS safe-integer bound, `null`,
  and unknown keys are rejected before launch by both `agent_definitions.py` and
  `herdr/launcher.py`).
- On `tmux`, `agent_definitions.py` rejects `agent.compaction` before launch because the bundled
  AgentShell roster parser (`agentshell/config.ts`) rejects unknown keys on `agent`. Pi on `tmux`
  continues to use its shared native `settings.json` (`reserveTokens`; see
  [Foreman memory](foreman-memory.md)).
- `launch-role --list --json` includes `"compaction": {"max_tokens": ...}` on roles that set it.
- `_scoped_environment()` restores user-exported compaction env baselines and strips inherited
  Factory-managed compaction variables so a parent role's limit never leaks into child roles that
  omit `compaction`.
- Existing workspaces require no migration: edit `.factory/agents/<role>/agent.json` directly.
  Child role edits take effect on the next `hc run`; Foreman edits take effect on the next Foreman
  restart.

### 2. Per-harness enforcement on `herdr`

Trigger timing varies by harness capability: `codex`, `claude_code`, and `opencode` compact
natively mid-turn, `pi` compacts between settled turns, and `antigravity` performs best-effort
between-turn `/compact` while idle.

- **`codex`:** passes `-c model_auto_compact_token_limit=<max_tokens>` natively (compacts
  mid-turn).
- **`claude_code`:** exports `CLAUDE_CODE_AUTO_COMPACT_WINDOW=<max_tokens>` natively (compacts
  mid-turn). Fails fast before launch if `DISABLE_AUTO_COMPACT` or `DISABLE_COMPACT` is set in the
  inherited environment. Snapshots the user's pre-Factory `CLAUDE_CODE_AUTO_COMPACT_WINDOW` state
  (value or unset) in `FACTORY_CLAUDE_BASE_COMPACT_WINDOW` so child roles restore the user's
  original environment instead of inheriting a parent role's limit. Claude Code enforces a 100k
  minimum, caps at the model window, and compacts below the window by its reserve buffer.
- **`opencode`:** merges `compaction.auto = true` and
  `providers.<provider>.models.<base_model>.limit.input = <max_tokens>` into
  `OPENCODE_CONFIG_CONTENT` and launches with `--standalone` so a shared background server cannot
  ignore the per-role config override (native mid-turn and background compaction). Strips any
  `#variant` suffix when computing `<base_model>` while keeping the full selector in `--model`, and
  fails fast if the selector lacks `provider/model`. Snapshots the user's pre-Factory
  `OPENCODE_CONFIG_CONTENT` state in `FACTORY_OPENCODE_BASE_CONFIG` so child roles do not inherit
  parent overrides. Setting only `limit.input` leaves smaller catalog models capped by their native
  `limit.context`; OpenCode compacts below `limit.input` by its configured `compaction.buffer`
  (default 15%).
- **`pi`:** exports `FACTORY_AUTO_COMPACT_TOKENS=<max_tokens>` to the injected
  `herdr-pi-events.mjs` extension. When a turn ends cleanly (`agent_end`) with
  `ctx.getContextUsage().tokens >= max_tokens`, it suppresses the premature `idle` status and waits
  for `agent_settled` (skipping error or aborted runs) before emitting
  `OSC 7501 working title=compact` and calling `ctx.compact()`, restoring `idle` on
  `onComplete`/`onError`. Compacting on `agent_settled` prevents Pi's `compact()` (which calls
  `abort()` internally) from aborting an active run or dropping queued continuations.
- **`antigravity`:** uses the `Stop` hook on `transcriptPath` plus best-effort bare `/compact`
  when idle (between turns); see section 3 below.

### 3. Antigravity (`agy`) hook, supervisor, and PTY flow

Antigravity compaction and PTY tracking live in `agents/adapters/herdr/agy_compaction.py`, wired
from `herdr/launcher.py`, `herdr/owner.py`, and `herdr/terminal.py`. Because Antigravity CLI
(`agy`) exposes no settings key, flag, or environment variable for auto-compaction threshold and
hooks cannot invoke `/compact` directly:

1. **Detection (`_handle_antigravity_hook` -> `maybe_signal_compaction` on `Stop`):**
   - Persists `transcriptPath` on every `Stop` hook into a private `0600` `compact-meta.json` file
     (`FACTORY_HERDR_COMPACT_META`) so manual `/compact` runs also get `CHECKPOINT` recovery.
   - Scans `transcriptPath` backwards in bounded 64 KB chunks up to 4 MB using `O_NOFOLLOW`. If a
     `CHECKPOINT` entry appears after the latest `PLANNER_RESPONSE`, no compaction is needed.
   - Measures active context as `input_tokens + cache_read_tokens` from the latest
     `PLANNER_RESPONSE`.
   - Skips compaction when below `max_tokens`, when `fullyIdle` is `false`, or when
     `terminationReason` is `USER_CANCELED` or `ERROR`.
   - Deduplicates by `(conversation_id, step_index)` in a private `0600` state file inside the
     per-launch hook directory, using atomic `O_CREAT | O_EXCL | O_NOFOLLOW` temp writes and
     recording dedupe state only after signal publishing succeeds.
2. **Dispatch (Foreman vs. child roles):**
   - **Foreman** (`events_file` active): appends a `compact_needed` event to `events.jsonl`.
     `HerdrOwnerDaemon` and `HerdrForemanTerminal` consume `compact_needed` (never forwarding it
     as a reply or Discord message, and preserving events queued in the same batch as `ready`) and
     send bare `/compact` via `HerdrClient.send_text(..., if_status='idle')` with a short timeout
     (`<= 2s`). `HerdrOwnerDaemon` runs the send asynchronously on a dedicated short-lived
     `HerdrClient` and cancels it immediately if a watcher relay request arrives, keeping the
     persistent `send_client` clean. Delivery is strictly best-effort: status mismatches
     (`working`), `blocked`, `draft_wait`, or timeouts skip cleanly without latching
     `delivery_error` or stopping the watcher.
   - **Child roles** (`events_file` absent): exports `FACTORY_HERDR_COMPACT_SIGNAL` only for
     interactive TTY launches (`_run_agy_pty`, not headless non-TTY runs). `_run_agy_pty` polls
     the signal file and injects `/compact\r` only when the stdin line buffer and escape parser are
     empty, a 0.15s post-signal settle window and 0.25s stdin quiet window have elapsed, and the
     signal payload is valid and newer than the last submitted prompt (preventing injection into a
     paused draft or stale compaction after a user submits a new prompt).
3. **OSC 7501 idle recovery after bare `/compact`:**
   - Bare `/compact` writes a checkpoint without invoking the agent or firing a `Stop` hook.
   - `_run_agy_pty` tracks stdin across reads with a stateful ANSI CSI/OSC escape stripper (so
     split bracketed-paste sequences are decoded accurately), recognizes bare `/compact` (including
     `hc send` and manual `/compact`, while treating `/compact <text>` as a normal turn), emits
     `OSC 7501 state=working title=compact`, and restores `OSC 7501 state=idle` as soon as
     Antigravity prints a completion/no-op/cancel marker (`Conversation compacted`,
     `Nothing to compact yet.`, `Compaction cancelled.` searched across full newly-read chunks),
     appends a new `CHECKPOINT` entry to `transcript.jsonl` (tailed incrementally by byte offset),
     reaches a 120s fallback deadline (overrideable via `FACTORY_HERDR_COMPACT_DEADLINE`), or exits.

## Deferred

- Custom per-agent compaction `instructions` are deferred because harness semantics diverge:
  Codex, Claude Code, Pi, and OpenCode steer summarization silently, whereas Antigravity's
  `/compact <message>` summarizes and then runs a follow-up agent turn answering `<message>`.
- Interactive `init` prompts or `factory.toml` flags for compaction thresholds are deferred;
  per-agent edits in `.factory/agents/<role>/agent.json` cover current needs.
