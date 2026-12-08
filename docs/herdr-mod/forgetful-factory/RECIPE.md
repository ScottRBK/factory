# Forgetful Plans & Fleet `herdr-app` Mod

This optional mod displays active Forgetful plans, task breakdowns, unmet acceptance criteria,
`assigned_agent` claims, and live `hc` agent trees (`Foreman`, `Feature Owner`, `Research`,
`Implementation`, `Review`) inside `herdr-app`.

## Opt-in installation

Forgetful Factory never writes automatically to `~/.config/herdr-app`. Export the mod explicitly
when you want to install or refresh it:

```sh
forgetful-factory herdr-mod --export ~/.config/herdr-app/mods/forgetful-factory
```

If you have edited the exported mod files locally, export refuses to overwrite them unless you
explicitly pass `--force`:

```sh
forgetful-factory herdr-mod --export ~/.config/herdr-app/mods/forgetful-factory --force
```

You can also validate an exported copy against your installed `herdr-app` binary without touching
your active config by using an isolated `HERDR_APP_HOME` and scratch copy:

```sh
tmp_dir="$(mktemp -d)"
cp -R ~/.config/herdr-app/mods/forgetful-factory "$tmp_dir/mod"
HERDR_APP_HOME="$tmp_dir/home" herdr-app check "$tmp_dir/mod"
rm -rf "$tmp_dir"
```

## Opening the panel in `herdr-app`

1. Open the command palette (`app.palette`) and run **Forgetful Plans & Fleet** (`mod.open`).
2. Or add `"mod": "forgetful-factory"` to a block in a personal `herdr-app` layout under
   `~/.config/herdr-app/layouts/`.
3. Select a Factory workspace at the top when multiple `herdr` factories are running, inspect plan
   progress and task states, and click any terminal row to jump to its pane or peek view.

## How it reads Factory state

- Discovers live Factory workspaces from `herdr` terminals carrying the `factory.workspace` label
  and walks `parent` links to include child Feature Owner and worker terminals.
- Reads `<workspace>/.factory/factory.toml` `[forgetful]` settings (`local` SQLite or `server`
  HTTP URL, `project_id`, and `.factory/runtime/forgetful/bin/forgetful` when present).
- Queries `forgetful call list_plans` and `forgetful call query_tasks` directly via `herdr.exec`
  using argument arrays (never a shell) and `XDG_CONFIG_HOME=<workspace>/.factory/cli-config`.
