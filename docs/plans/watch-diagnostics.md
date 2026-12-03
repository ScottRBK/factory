# Watch diagnostics

Work record for [issue #7][issue]. The [decision record](../adrs/watch-diagnostics.md) has the
design. Back to the [plan](../plan.md).

## Scope

Scott agreed three changes on 2026-12-03, in this order:

1. A private watch log with times, error traces and the lines from AgentShell, kept for 3 days.
2. A setting for how many failed polls in a row come before the Foreman alert.
3. A fixed cause word in the source alert, with advice that fits it.

The test seams were agreed before the tests were written:

- A. The real `watch` command, with fake `gh` and fake AgentShell.
- B. The log-file opener, for the 3-day clean-up only.
- C. Loading `factory.toml`, for the new setting.
- D. GitHub issue listing with a fake `gh`, for the table of real gh failures.

## Progress

- [x] Slice 1: the watch log (seams A and B).
- [x] Slice 2: `alert_after_failed_polls` (seams A and C).
- [x] Slice 3: the cause word (seams A and D).
- [x] Docs: architecture overview, [watch diagnostics ADR](../adrs/watch-diagnostics.md),
  [watcher ADR](../adrs/issue-watcher.md) and [watcher problems ADR](../adrs/watcher-problems.md).

## Tests

- `tests/test_watch_log.py` (seam A): a failed read is in the log with its time and trace, and
  so is the line from AgentShell. The screen has no trace. The folder is private.
- `tests/test_watch_log.py` (seam A): an error that stops the watch is in the log with its trace.
- `tests/test_watch_log.py` (seam B): a new day keeps today's file and the 2 newest earlier files.
- `tests/test_configuration.py`, `FailedPollSettingTests` (seam C): the default 3, set values,
  refused values and a saved value.
- `tests/test_watcher_alerts.py` (seam A): no alert for 3 failures, a success, then 3 failures;
  one alert at the 4th failure in a row; the "read again" lines.
- `tests/test_watcher_alerts.py` (seam A): `network`, `auth` and `unknown` alerts carry the word
  and fitting advice, never the text from gh.
- `tests/test_ticketing.py`, `GitHubReadFailureTests` (seam D): each real gh failure gets its
  word; the login hint comes only for `auth`; bad replies; a timeout.

The retention test was written after the handler setting. A changed setting (9 days) made it fail,
and the correct setting (3 days) made it pass.

## Changed existing tests

- Three tests expected an alert after one failed read: the two first-success baseline tests in
  `tests/test_watcher_alerts.py`, and the malformed-read test in `tests/test_watch.py`. They test
  other behaviour, so they set `alert_after_failed_polls = 1`.
- `tests/test_worker_configuration.py` lists every setting `init` writes. It now includes the new
  setting and checks its default.
- The fake AgentShell can write a library warning (`WATCH_PI_STDERR`), as the real library does.

## Problem found during the work

The first version sent the controller's stderr through a pipe to the watch. Then
`test_parent_stdin_eof_closes_controller_while_waiting_for_pi_ready` failed: when the watch is
killed, the controller cannot write to the closed pipe, and it stops before it closes Pi. The
controller now keeps the watch's stderr and sends only a copy through a second pipe (D3).

## Review

One review by Astra (Codex, `gpt-6.2-astra`, effort high) found 11 points. Fixed, test first:

- A failed log write printed a logging trace on the screen, and a failed last write hid why the
  watch stopped (exit code 1, not 130). Test: `tests/test_watch_log.py`, a log linked to
  `/dev/full`.
- HTTP 404 lost `Check gh auth status and access.`, and `init` uses the same text. The hint is
  back for `unknown`. Test: `GitHubReadFailureTests`.
- `server_error` took any code from 500; now 500 to 599. Test: a row in `GH_FAILURES`.
- The changed-cause test used two `unknown` causes, so it could not see a second alert. It now
  uses `server_error` then `auth`. A changed check (an alert at each failure past the setting)
  made it fail, as it must. The failed-polls test now also reads the log before the alert.
- Two threads in the controller could close the copy pipe twice. A lock stops this. No test: the
  timing cannot be forced.

Not changed, and why:

- A link or a FIFO in place of `watch.log`: only the owner can write in the private folder.
- Errors before the log opens, the memory notice, the controller's own trace, multi-line
  prefixes and the clock-change date: Scott accepted them as limits on 2026-12-03. See the
  [ADR limits](../adrs/watch-diagnostics.md#limits).
- An AgentShell line with no line end can grow in memory, and the copy pipe is made when the log
  is off. Both need a fault that the controller does not make.

## Validation

- Full suite after the review fixes: 863 passed, 14 skipped (`uv run --locked pytest -q -n auto`).
- `ruff check src tests`: no findings. `lint-imports`: 8 contracts kept.
- SonarQube (2026-12-03, gate "Sonar way sans code coverage"): 0 open issues in the changed
  source files, 0 hotspots, 0.0% duplication on new code. Scans found a nested conditional in
  `_reason` (python:S3358), now plain `if` statements, and a bare `raise` in the log handler
  (python:S5747), now `raise sys.exception()`. The gate still fails
  on one older issue that this work does not touch: `cli/resource_update.py:22` (python:S3516,
  first seen 2026-11-22).
- User guide: [configuration](../configuration.md#watch-log-and-source-alerts).

[issue]: https://github.com/ScottRBK/factory/issues/7
