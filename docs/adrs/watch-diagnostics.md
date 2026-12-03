# Watch diagnostics

Decision record for [issue #7][issue]. The [work record](../plans/watch-diagnostics.md) has the
tests and the validation. Back to [architecture](../architecture.md).

## Problem

When a source read failed, the Foreman got a fixed alert with no cause. The full cause went only
to the terminal of the watch. It scrolled away, and no file kept it. On 2 December, three alerts
came from network failures, but each alert told the Foreman to check access.

## D1. A private watch log

- Each watch writes `.factory/runtime/watch/watch.log`, beside `status.json`. Plain watch and the
  watcher child of managed watch both write it. Managed watch output also stays in `owner.log`.
- The log gets each line the watch shows, with its time and level (INFO, WARNING or ERROR). An
  error also gets its full trace, with the original cause. The screen keeps its short text.
- When an error stops the watch, the log keeps the error and its trace. The command still shows
  only `Error: ...`. Ctrl-C is logged as `Watch interrupted.`, with no trace.
- The log escapes control characters, as the screen does (`shared/printable.py`).
- The folder must be private and owned (`private_watch_directory`). The status file uses the same
  check. The file has normal permissions; other users cannot open the folder.
- If the log cannot be opened, the watch shows a warning and continues without a log, as it does
  for status observation. If a write fails later, for example on a full disk, the watch shows one
  warning and continues without a log. A log failure never changes why the watch stopped.

## D2. Three days of log files

- Python's `TimedRotatingFileHandler` starts a new file at midnight. It keeps today's file and the
  2 newest earlier files, and deletes older files when it starts a new file.
- A file changes only when the watch writes a line. A watch that starts some days later moves the
  old file aside at its first line, named by the date of that file.
- If the watch did not run for some days, the 2 earlier files can be older than 3 days. They are
  the last 2 days that have a file.
- Only one watch runs for a workspace (the workspace lease), so one process writes the files.

## D3. Lines from AgentShell

- Lines such as `Agent failed: ...` come from the AgentShell library in the controller process.
  In plain watch, the controller copies each Python write to stderr through a second pipe. The
  watch logs each copied line as WARNING.
- The controller's stderr itself stays the stderr of the watch. If the watch is killed, the
  controller and its child processes can still write to stderr and still close Pi.
- The copy never blocks the controller. When the pipe is full, a part of the copy is lost. When
  the watch has gone, the copy stops. Native code and child processes write to stderr only.

## D4. Alert after failed polls in a row

- `alert_after_failed_polls` is a new optional setting in `factory.toml`: a whole number of 1 or
  more, default 3. With the default interval of 30 seconds, an alert comes after about 90 seconds.
  The value 1 gives the earlier behaviour.
- Each failure shows on the screen and in the log at once, once until its text changes. The
  Foreman alert goes once, when the count for a source reaches the setting.
- A successful read ends the count. The watch then shows `Source <id> was read again after N failed
  polls.`, so the log shows how long the problem lasted.
- The count is for each source. Failures of many sources in one poll do not alert sooner, because
  a network failure reaches many sources at once.
- `init` writes the setting only when it is not the default, so existing files stay the same.

## D5. A fixed cause word

- The GitHub adapter chooses one word for each failure: `network`, `timeout`, `auth`,
  `server_error`, `malformed_response` or `unknown` (`SourceReadError` in `ticketing/model.py`).
  Only the adapter reads the text from gh. The watch reads only the word.
- `run_command` keeps stderr and the timeout as fields (`CommandFailed`), so the adapter does not
  read its own message text.
- The rules come from the gh source (`cli/cli`, read through Context7) and from real failures:

  | gh text | Word |
  |---|---|
  | `error connecting to <host>` (gh writes it for a DNS failure) | `network` |
  | `TLS handshake timeout` | `network` |
  | The command passed its deadline | `timeout` |
  | `gh: ... (HTTP 401)` | `auth` |
  | `gh: ... (HTTP 5xx)` or `gh: HTTP 5xx` | `server_error` |
  | `unexpected end of JSON input`, or a reply that is not valid issue JSON | `malformed_response` |
  | Anything else, such as HTTP 403 or 404 | `unknown` |

- The alert has a `cause` field. The advice depends on it:
  - `auth` asks the user to check the saved login and its access.
  - `network`, `timeout`, `server_error` and `malformed_response` say that no change is needed
    unless the problem continues.
  - `unknown` keeps the earlier advice: check access to this source.
- The operator text adds `Check gh auth status and access.` for `auth` and `unknown`. Other
  words do not get it, because a new login does not help. `init` uses the same text, so a
  missing repository (HTTP 404) still gets the hint.
- Command text from gh still never goes into an alert. See [watcher problems](watcher-problems.md).
- One alert goes for each run of failures. If the cause then changes, the screen and the log show
  it, but no new alert goes. Thus an outage that changes between `network` and `timeout` does not
  send many alerts.
- Another provider can raise a plain `FactoryError`. The watch then uses `unknown`.

## Limits

Scott accepted these limits on 2026-12-03, after the review.

- The log has the lines of the watch only. The output of the Pi session stays in tmux.
- The log opens after the settings load. An error before that, such as a bad `--interval`, shows
  on the screen only. It shows at once, and an earlier log would make `.factory/` folders before
  the watch knows that the folder is a factory.
- The memory notice at start (`bootstrap.py`, line 133) shows on the screen only. Sending it to
  the log is a small change, left for later.
- A failure inside the AgentShell controller reaches the log as its message and the watch's trace.
  The controller's own trace is not sent; Scott chose to leave it out.
- Only the first line of a message has the time and level. The next lines, such as the lines of
  a trace, follow it without them.
- If the watch was stopped during a clock change, Python can choose the wrong date for the old
  file. If a file with that date is there, the old lines stay in `watch.log` with the new lines.
  A fix needs file rotation of our own, so this is accepted.
- HTTP 403 and 404 are `unknown`, because they can mean a missing repository or missing access.
- Times are in local time.

[issue]: https://github.com/ScottRBK/factory/issues/7
