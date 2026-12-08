# Restart replay

Work record for a problem found on 2026-12-06. The
[issue planning ADR](../adrs/issue-planning.md#updates-and-restart) has the design. Back to the
[plan](../plan.md).

## Problem

After a restart of the second live factory on 2026-12-06, the watcher sent 11 notifications for 6
unfinished plans. It sent 5 plans twice, about 2 minutes apart. No issue changed on GitHub in that
time.

Cause: each cycle ran recovery before it read GitHub. At startup, recovery has no live issue, so it
used the snapshot that intake saved in the plan context. The watcher stored the snapshot revision
as submitted. On the next poll, the live revision was different, because the issues had comments
added after intake. So the watcher sent each issue again. The sixth plan had no comments after
intake, so its revisions matched and the watcher sent it once.

The first notification for each plan also carried the snapshot placeholder body, not the live body.

The behaviour came from `97f34b1` (2026-10-17), which sent saved snapshots before polling. The
watcher refactor `38e7a60` (2026-10-25) kept it. The restart test accepted it: it waited for 2
messages after a restart and checked only the last one.

## Change

`WatchFactory._watch` now reads all sources before recovery (`_read_sources`). The read step makes
the first-success baseline. Then it sets the issue copy of each blocked plan from this cycle's read
only: the live issue if it matches, or none. Then recovery runs, then the sources are processed
(`_process_sources`). Recovery uses the saved snapshot when the issue is closed, does not match the
label, or its source read failed in that cycle.

Other effects:

- Sources are read in each cycle, also when recovery pauses after a Forgetful read failure. Before,
  that pause skipped the GitHub reads. A read makes no writes.
- The first-success baseline can now occur in a cycle where recovery pauses. Before, the baseline
  waited for a cycle without that pause. With `--new-only`, an issue created during the pause was
  then part of the baseline and was not sent.
- `_process_issues` no longer attaches the live issue to blocked work; the read step does it.
  Before, blocked work kept the copy from its last poll, also after the issue stopped matching.

## Tests

- `tests/test_planning_watch.py`,
  `test_new_only_restart_recovers_open_issue_once_with_offline_change`
  (was `test_new_only_restart_delivers_changes_to_already_owned_issue`). After the first message,
  it waits for 2 more complete polls and expects exactly one message: recovered, with the live
  body and not the saved revision. It failed first with 2 messages.
- `tests/test_watcher_alerts.py`,
  `test_paused_recovery_uses_snapshot_when_issue_stops_matching_before_repair`. The first poll
  sees an edit while plan reads fail; later polls do not match the issue. After repair, recovery
  sends the saved snapshot. It failed first with the earlier poll's body (review finding).
- `tests/test_watcher_alerts.py`,
  `test_paused_recovery_uses_snapshot_when_source_read_fails_before_repair`. The same, but the
  later GitHub reads fail. A version that cleared the copy only after a successful read made this
  test fail, and only this test.
- `tests/test_watcher_alerts.py`, `test_new_only_baselines_first_read_while_recovery_reads_pause`.
  An unrelated open issue at startup stays in the baseline; an issue opened during the pause is
  sent after repair. The old watcher fails it: it baselined the new issue.
- Unchanged and passing: `tests/test_watcher_alerts.py`,
  `test_new_only_covers_first_success_batch_before_interrupted_recovered_intake`. GitHub fails at
  startup, so recovery uses the snapshot and the live change follows later.
- Unchanged and passing: `tests/test_planning_watch.py`,
  `test_long_issue_uses_placeholder_and_recovers_closed_work_with_stable_ids`. A closed issue
  recovers from the placeholder.

Run against the old watcher, the restart test and the baseline test fail. The snapshot tests
pass there, because the old watcher never read GitHub before recovery; they guard the new order.

## Review

Two reviews through AgentShell, read-only (the working-tree hashes matched before and after):

- Astra (Codex, `gpt-6.2-astra`, effort high): REQUEST-CHANGES. A warning: blocked work kept the
  issue from an earlier poll, so recovery after a pause could send a stale copy instead of the
  snapshot. Fixed test first (see Tests). Suggestions: assert the revision in the restart test
  (done), and the cause dates from `97f34b1`, not the refactor (corrected above).
- Neon (Antigravity, `gemini-4-neon`, effort high): APPROVE-WITH-NITS. Suggestions: test the
  baseline during a recovery read pause (done), and say "before recovery", not "first" (done).

Second pass, with all first-pass findings in the prompt:

- Neon: APPROVE. All five items resolved.
- Astra: all five items resolved; REQUEST-CHANGES for a warning on an older path (see Open item).
  Suggestion: test a failed GitHub read in the snapshot case (done; see Tests). Suggestion not
  taken: compare the restart test's revision with the exact live hash. `_submit` puts the same
  `issue.revision` in the payload and in `seen` (`watch_factory.py`, lines 544 and 548), and an
  expected hash in the test would copy the adapter's hash code.

## Open item

Astra found that the pending-lookup path keeps an issue copy after the issue stops matching. If
a plan lookup fails, `_handle_intake_read_problem` keeps the ticket in `pending_lookup`.
`_include_pending_lookups` adds it to later cycles. If the issue then loses its label and the
lookup finds a saved plan, `_process_issue` passes that old copy to recovery and sends it, not the
saved snapshot. This path is older than this change and this change does not touch it. Scott
decides whether to fix it.

## Validation

- Full suite: 871 passed, 14 skipped (before: 868 passed, 14 skipped). Ruff passes; all 8 import
  contracts are kept.
- Mycelium 0.5.0 map refresh (the cached exporter, run offline): only the renamed methods, their
  calls and the signature numbers changed. The repeat export matches byte-for-byte.
- SonarQube (local, project `forgetful-factory`, gate "Sonar way sans code coverage"): the gate
  fails only on the older `cli/resource_update.py:22` (python:S3516), which this work does not
  touch. No open issue is in the changed files; new-code duplication is 0.0%.
- Live restart of the second live factory with this build (`69b81a0`), 2026-12-06 at 16:30: 4
  unfinished plans, 4 notifications, none repeated in the next 3.5 minutes. Before the fix the
  same factory got 11 notifications for 6 plans.
