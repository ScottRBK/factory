# Configuration

How to change a factory's settings after first setup. The commands use `$wheel` from
[Run from source](../README.md#run-from-source). Run them from the workspace folder, or add
`--workspace /absolute/path/to/workspace`.

## Settings files

| File | What it holds |
|---|---|
| `.factory/factory.toml` | Factory settings: repositories, labels, Forgetful, runtime, Discord |
| `.factory/agents/<role>/agent.json` | One agent's settings (optional for custom `herdr` folders) |
| `.factory/definition_of_done.md` | The completion agreement |
| `.factory/agents/foreman/forgetful.json` | Foreman's `tmux` memory extension settings |

Repeated `init` preserves saved files; it does not refresh settings or repeat setup.
Use `init --finalize` to complete or revalidate unfinished first setup. For later edits,
see the [reload rules](adrs/agent-onboarding.md#maintenance-and-selected-resources).
You can also ask Foreman for help with `/skill:factory-maintenance` (or `factory-maintenance`).

## Runtime (`tmux` and `herdr`)

Default setups use `tmux` with Pi and `AgentShell` (omitting `[runtime]` from `factory.toml`).
Initialize a `herdr-core` (`hc`) factory with `forgetful-factory init --runtime herdr`, supporting
`pi`, `claude_code`, `codex`, `opencode`, and `antigravity` across Foreman, Feature Owner,
Research, Implementation, and Review. Zero-Pi `herdr` factories omit `.factory/pi-profile.json`.

Optional `[runtime]` fields in `.factory/factory.toml`:

```toml
[runtime]
kind = "herdr"
# session = "default"   # optional explicit hc session name
# space = "my-factory"  # optional herdr-app space label (defaults to workspace slug)
# tab = "foreman"       # optional herdr-app tab label
# ui_labels = true      # set false to omit herdr.space / herdr.tab labels
```

On `herdr`, `.factory/agents/<name>/` folders are discovered live via
`.factory/runtime/herdr/launch-role --list` without parent `roster` lists or `/reload`: create
`.factory/agents/<name>/AGENTS.md` and `skills/`, add an optional `agent.json` to override
`agent_type` / `model` / `effort`, and note in Foreman or Feature Owner `AGENTS.md` when to use it.
See the [Herdr runtime ADR](adrs/herdr-runtime.md),
[role harnesses ADR](adrs/herdr-role-harnesses.md),
[Foreman harnesses ADR](adrs/herdr-foreman-harnesses.md), and
[per-agent compaction ADR](adrs/agent-compaction.md).

### Per-agent compaction (`herdr`)

Any `.factory/agents/<role>/agent.json` on `herdr` can set an optional token threshold to compact
earlier than the model's full context window (for example, compacting a 1M-context Foreman at
300,000 tokens):

```json
{
  "compaction": {
    "max_tokens": 300000
  }
}
```

Put `"compaction"` inside `"agent"` when using the generated `{"agent": {...}, "roster": {...}}`
format, or at the top level of a flat `herdr` `agent.json`. Omit it to keep the harness default.
`compaction` is supported on `herdr` only (rejected on `tmux`). All five `herdr` harnesses
(`codex`, `claude_code`, `opencode` natively mid-turn; `pi` between settled turns; `antigravity`
best-effort between turns while idle) honor `compaction.max_tokens` for both Foreman and child
roles, without leaking limits from parent to child roles. Child edits apply on the next `hc run`;
Foreman edits apply after a Foreman restart. See
[per-agent compaction](adrs/agent-compaction.md) for per-harness trigger timing and limits.

To export the optional `herdr-app` Forgetful Plans & Fleet panel mod to an explicit folder (never
written automatically to `~/.config/herdr-app`):

```bash
uvx --refresh --from "$wheel" forgetful-factory herdr-mod --export /path/to/herdr-mod-dir
```

See the [Herdr memory and mod ADR](adrs/herdr-forgetful-memory.md) and
`docs/herdr-mod/forgetful-factory/RECIPE.md`.

## Update role resources

After you install a newer Factory, update the bundled role resources in `.factory/resources`.
Stop Foreman, watch and delegated work first. Preview the changes, then apply them:

```bash
uvx --refresh --from "$wheel" forgetful-factory update --dry-run \
  --workspace /absolute/path/to/workspace
uvx --refresh --from "$wheel" forgetful-factory update --workspace /absolute/path/to/workspace
```

The update replaces only unedited files and never changes `.factory/agents/` or `.factory/data/`.
An edited file stops the update; `--force` backs it up, then replaces it. When the new bundle
changes the AgentShell lock, the update installs the locked packages from PyPI;
`--no-install-role-runtime` skips that. See the [update ADR](adrs/role-resource-update.md).

## Watch log and source alerts

Each watch writes a private log, `.factory/runtime/watch/watch.log`. It has each line the watch
shows, with its time, and the full trace of each error. It also has the warnings from AgentShell,
such as `Agent failed: ...`. A new file starts each day; the watch keeps 3 days of files.

When a source cannot be read, the screen and the log show why at once. Foreman gets an alert only
after the same source fails 3 polls in a row. The alert has one cause word, such as `network` or
`auth`. To change the number of failed polls, put this line before the first `[table]` in
`.factory/factory.toml`, then restart watch:

```toml
alert_after_failed_polls = 5
```

The value must be a whole number of 1 or more. 1 alerts at the first failure. See the
[watch diagnostics ADR](adrs/watch-diagnostics.md).

## Foreman memory

On `tmux`, Foreman's Forgetful extension reads its settings from
`.factory/agents/foreman/forgetful.json`. On `herdr`, Foreman and Feature Owner omit the extension
and instead use the CLI-backed `forgetful-memory` skill across both local SQLite and remote
Forgetful servers ([Herdr memory](adrs/herdr-forgetful-memory.md)).

On `tmux`, `forgetful.json` takes the extension's own settings and rules, for example:

```json
{"enabled": true, "capture_mode": "auto", "model": "provider/model-id",
 "context_limit_tokens": 262144, "logging": "debug"}
```

Factory sets the server, authentication, project and log folder, so the file must not set them.
Stop Foreman, edit the file, then start Foreman. After a Factory upgrade, run `update` first.
See [memory settings](adrs/foreman-memory.md#memory-settings).

## Discord

Plain watch can use one Discord channel for each factory. The channel shows:

- 🟢 when Foreman is ready, and 🔴 with the reason when watch stops;
- each text block that Foreman writes, as it comes (not tool calls or thinking);
- after a restart, how many messages came while watch was off.

People on the allowlist write to Foreman by mentioning the bot, for example `@YourBot status
please`. Foreman gets `[Discord] <display name>: status please`. Other messages are ignored. When
you type `@`, pick the bot, not a role with the same name. Each message gets 👀 when the bot has
it, then ✅ sent, ⚠️ delivery uncertain, or 💤 not sent because watch was stopping.

Messages and replies move while watch polls GitHub and Forgetful. Watch checks Discord every
second; to change this, use `watch --chat-interval <seconds>` (at most 60).

A Discord problem never stops watch. Watch prints a warning and continues without Discord, and
the Foreman terminal works as before. The persistent Foreman does not use Discord yet.

1. Run watch with the `discord` extra:

   ```bash
   uvx --refresh --from "forgetful-factory[discord] @ $wheel" forgetful-factory watch
   ```

2. In the [Discord Developer Portal](https://discord.com/developers/applications), make an
   application with a bot and copy its token. The bot needs no privileged intent. Invite it to
   your server with these permissions: View Channel, Send Messages, Read Message History and Add
   Reactions.

3. Put the token in the environment or in the secrets file. The default file is
   `~/.config/forgetful-factory/.env`; keep it outside the workspace and run `chmod 600` on it:

   ```bash
   DISCORD_BOT_TOKEN=your-bot-token
   ```

4. Add the settings to `.factory/factory.toml`. To copy IDs, switch on Developer Mode in
   Discord. `env_file` and `token_variable` are optional; `env_file` must come before the first
   `[table]`. A relative `env_file` is relative to the workspace.

   ```toml
   env_file = "~/.config/forgetful-factory/.env"

   [discord]
   channel_id = "123456789012345678"
   allowed_users = ["234567890123456789"]
   token_variable = "DISCORD_BOT_TOKEN"
   ```

The environment wins over the file. If each factory has its own bot, give each one its own
`token_variable`. Factory removes these variables from Foreman's environment, so Pi and its agents
never receive the token. Older Factory builds refuse a `factory.toml` with these settings.

**Security:** a message from an allowed person can do what typing in the Foreman terminal can do.
Keep the allowlist short and use two-factor sign-in on those Discord accounts. Discord stores the
Foreman replies. See the [Discord ADR](adrs/discord-channel.md).
