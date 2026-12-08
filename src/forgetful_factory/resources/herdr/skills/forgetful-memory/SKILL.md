---
name: forgetful-memory
description: Recall, create, update, and link project-scoped Forgetful memories via native CLI.
---

# Forgetful CLI memory

Use the Factory-configured native Forgetful CLI for durable recall and capture across both local
SQLite (`--local`) and remote HTTP server (`--server "$FORGETFUL_SERVER"`) backends.

## Shared CLI scope and safety rules

Run every Forgetful command inside `"$FACTORY_FORGETFUL_DIR"` with a per-command
`XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR"` prefix and `"$FACTORY_FORGETFUL_EXECUTABLE"`:

- Never globally export `XDG_CONFIG_HOME`, copy credentials, or set `FORGETFUL_TOKEN`.
- Never discard errors with `2>/dev/null`; check exit status and surface stderr on failure.
  (Local SQLite runs log Alembic/embedding status to stderr while JSON output goes to stdout.)
- Target `--local` when `FACTORY_FORGETFUL_INSTANCE=local` (or `FORGETFUL_SERVER` is empty), and
  `--server "$FORGETFUL_SERVER"` when targeting a remote Forgetful server.
- Verify `FACTORY_FORGETFUL_PROJECT_ID` is a non-empty positive integer and pass
  `"project_ids": [<id>]` on `query_memory` and `create_memory` calls.

## 1. Discover memory tools and inspect schemas

List available memory tools (local SQLite or remote server):

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    tools list --category memory --local --json
)
```

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    tools list --category memory --server "$FORGETFUL_SERVER" --json
)
```

Inspect a tool's exact parameters before calling it (swap `--local` for
`--server "$FORGETFUL_SERVER"` in server mode):

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    tools info query_memory --local --json
)
```

## 2. Recall existing memories

Recall before enriching a new feature plan or starting `grill-me`, when diagnosing recurring CI,
deployment, or cross-repository regressions, and before answering questions on prior decisions.

Run `query_memory` with `query`, `query_context` (why you are searching; improves ranking), `k`
(1-20), `project_ids`, and `strict_project_filter: true` for project-isolated recall (set
`strict_project_filter: false` only when intentionally discovering linked cross-project patterns):

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  ARGS=$(python3 -c 'import json, os, sys; print(json.dumps({
    "query": sys.argv[1],
    "query_context": sys.argv[2],
    "k": 5,
    "project_ids": [int(os.environ["FACTORY_FORGETFUL_PROJECT_ID"])],
    "strict_project_filter": True,
  }))' "CI import-linter cache" "Diagnosing recurring CI failures")
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    call query_memory --args "$ARGS" --local --json
)
```

For remote server mode, pass `--server "$FORGETFUL_SERVER"` instead of `--local`:

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  ARGS=$(python3 -c 'import json, os, sys; print(json.dumps({
    "query": sys.argv[1],
    "query_context": sys.argv[2],
    "k": 5,
    "project_ids": [int(os.environ["FACTORY_FORGETFUL_PROJECT_ID"])],
    "strict_project_filter": True,
  }))' "CI import-linter cache" "Diagnosing recurring CI failures")
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    call query_memory --args "$ARGS" --server "$FORGETFUL_SERVER" --json
)
```

Retrieve the full record for any returned or linked ID with `get_memory`:

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    call get_memory --args '{"memory_id":42}' --local --json
)
```

## 3. Capture, update, and link durable memories

Keep each memory atomic (one concept, `< 400` words / max 2000 chars `content`, max 200 chars
`title`, max 500 chars `context` explaining why it matters). Required fields for `create_memory` are
`title`, `content`, `context`, `keywords` (list, max 10), `tags` (list, max 10), and `importance`
(1-10; use 7-10 for durable team rules, pitfalls, and conventions). Always pass `project_ids`:

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  ARGS=$(python3 -c 'import json, os, sys; print(json.dumps({
    "title": sys.argv[1],
    "content": sys.argv[2],
    "context": sys.argv[3],
    "keywords": ["lint-imports", "ci", "worktree"],
    "tags": ["ci", "gotcha"],
    "importance": 8,
    "project_ids": [int(os.environ["FACTORY_FORGETFUL_PROJECT_ID"])],
  }))' \
    "Run lint-imports with --no-cache in CI" \
    "Pass --no-cache after worktree rebases so stale import graphs do not hide errors." \
    "Prevents false passes across CI runs")
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    call create_memory --args "$ARGS" --local --json
)
```

Check `similar_memories` and `obsolete_matches` in the `create_memory` response. Inspect matches
with `get_memory`, update existing notes in place with `update_memory` (PATCH semantics; omitted
list fields stay unchanged) instead of duplicating, and link related concepts bidirectionally with
`link_memories` (replace `--local` with `--server "$FORGETFUL_SERVER"` in server mode):

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    call update_memory --args '{"memory_id":42,"importance":9}' --local --json
)
```

```bash
(
  cd "$FACTORY_FORGETFUL_DIR" || exit
  XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" "$FACTORY_FORGETFUL_EXECUTABLE" \
    call link_memories --args '{"memory_id":42,"related_ids":[43]}' --local --json
)
```

## 4. What never to capture in memory

- **Never store secrets, tokens, keys, passwords, or `.env` values.**
- **Never store ephemeral per-task progress or transient run status** (for example, active PR polls
  or worktree creation steps); keep task status in Forgetful plan tasks (`update_task` /
  `transition_task`).
- **Never duplicate repository architecture records** that belong in `docs/adrs/`, `FACTORY.md`,
  or repository `AGENTS.md`; record brief cross-plan operational notes and cite file paths instead.
