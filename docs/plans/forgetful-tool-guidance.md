# Forgetful tool guidance

Work record for a problem found on 2026-12-06. Back to the [plan](../plan.md).

## Problem

The second live factory's Foreman spent about 5.5 minutes on one request to bring its plans up to
date. It made 27 tool calls. About half were guesses or retries:

- It guessed `query_plans` (not a tool) and gave `list_plans` a `limit` field it does not take.
- It tried `complete_task`, `start_task`, `park_task` and `set_task_state` (not tools) before it
  found `transition_task`.
- It tried waiting -> done, and doing -> done with unmet acceptance criteria. Both are refused.
- Its scripts sent errors to `/dev/null` and printed success without checking the result, so it
  read the cause only after several retries.

Cause: the Foreman skill named `transition_task` once and did not name `list_plans` or
`verify_criterion`. It did not state the task state rules. The Foreman worked from memory and did
not read its skill in that turn. The personal Forgetful skills are not loaded
(`inherit_personal_resources: false`), and they do not cover plans or tasks. Forgetful's own
`tools info transition_task` text does not state the rules either: see
[ScottRBK/forgetful#280](https://github.com/ScottRBK/forgetful/issues/280).

## Change

- `resources/foreman/skills/foreman/SKILL.md` and
  `resources/feature-owner/skills/feature-owner/SKILL.md`: a new "Plan and task tools" section at
  the end of "Shared Forgetful access". It names the plan and task tools and states four rules:
  waiting cannot go straight to done; doing needs every dependency done; done needs every criterion
  verified with evidence; each write changes the version. It tells the agent to run
  `tools list --category plan|task` (the CLI form of `discover_forgetful_tools`) and
  `tools info TOOL` (the CLI form of `how_to_use_forgetful_tool`) instead of guessing, and to show
  the full error text.
- `resources/foreman/AGENTS.md` and `resources/feature-owner/AGENTS.md`: two lines that send the
  agent to `tools list` when it is not sure of a tool. These files are always loaded; a skill is
  read only on demand.

`update` never changes `.factory/agents/`, so the same text was inserted by hand in the second
live factory and in DinoLand: the Foreman and feature-owner `AGENTS.md` and `SKILL.md`. Only lines
were added; local edits in those files are unchanged.

## Validation

- Tool names and fields were checked against Forgetful 0.5.5 with the factory's own CLI:
  `tools list --category plan` and `--category task`, and `tools info` for `list_plans`,
  `verify_criterion` and `add_criterion`. The rules were checked against Forgetful's
  `VALID_TASK_TRANSITIONS` (`app/models/plan_models.py`, line 58) and `task_service.py`
  (lines 280, 288 and 473), and against the refusals in the Foreman session.
- No test asserts the wording; the project does not test prompt phrases
  ([placeholder record](issue-plan-placeholder.md)). Full suite: 871 passed, 14 skipped.
- Not yet observed: a Foreman run that follows the new text.
