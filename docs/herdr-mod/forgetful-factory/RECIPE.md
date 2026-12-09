# Forgetful Plans & Fleet `herdr-app` Mod

This optional GPUI mod joins active Forgetful plans with live `hc` agent terminals (`Foreman`,
`Feature Owner`, `Research`, `Implementation`, `Review`, and custom roles) inside `herdr-app`.
Wide windows (`>= 620px`) render a master-detail plans list and selected plan inspector; narrow
docked panels render an inline accordion, with a pinned `Workspace` strip for Foreman and unlinked
workspace terminals.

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

## Opening and docking the panel in `herdr-app`

1. Open the command palette (`app.palette`) and choose:
   - **Forgetful Plans & Fleet** (`mod.open`) for a floating window,
   - **Forgetful Plans & Fleet: Split Right** (`pane.split`) to dock beside the active terminal, or
   - **Forgetful Plans & Fleet: Open in Tab** (`tab.new`) for a full-width `Plans` tab.
2. You can also switch modes with one click from the header icons (**Dock as right split pane**,
   **Open in full tab**, or **Pop out to floating window** when docked), or add
   `"mod": "forgetful-factory"` to a block in a personal layout under
   `~/.config/herdr-app/layouts/`.
3. Select a Factory workspace when multiple `herdr` factories are running, inspect plan progress,
   correlated agents, and grouped tasks (`Now`, `Next`, `Done`), and click any agent or live-claimed
   task row to focus its pane or open Herdr's peek view.

## How it reads Factory state and correlates agents

- Discovers live Factory workspaces from `herdr` terminals carrying the root `factory.workspace`
  label and walks `parent` links across all known terminals to include child coordinators and
  workers.
- Reads `<workspace>/.factory/factory.toml` `[forgetful]` settings (`local` SQLite or `server`
  HTTP URL, `project_id`, and `.factory/runtime/forgetful/bin/forgetful` when present).
- Uses loopback HTTP (`GET /api/v1/plans` and `GET /api/v1/tasks`) without credentials when
  `instance = "server"` targets a local loopback URL on the local machine, falling back
  automatically to parallel `herdr.exec` (`forgetful call list_plans` / `query_tasks` with argument
  arrays, never a shell, and `XDG_CONFIG_HOME=<workspace>/.factory/cli-config`) for remote servers,
  remote machines, or local SQLite databases.
- Caches the latest board per workspace in `localStorage` for instant stale-while-revalidate display
  and renders native GPUI spinners and pulsing skeleton cards during cold loads.
- Correlates non-root live terminals to open plans via:
  1. Task `assigned_agent` UUIDs resolved through
     `<workspace>/.factory/runtime/herdr/sessions/<uuid>.json` (`hc_terminal_id` + `hc_created_ms`
     recycle verification), never rendering raw UUIDs in the UI.
  2. Worktree `cwd` matching `.factory/worktrees/<slug>` against the plan's `external_ref` slug.
  3. Ordered upward (worker children to unlinked non-root owner) and downward (linked owner to
     children) tree propagation, followed by unambiguous task/issue number hints in terminal names.
