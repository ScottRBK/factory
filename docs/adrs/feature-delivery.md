# Implementation, review and merge

Factory uses [child-owned agent files](agent-definitions.md) and the audited AgentShell extension
1.5.0. DinoLand has delivered features through the factory. The full controlled trial of DoD
verification across deployment, deployed E2E, failure and restart remains unverified.
See [current evidence](../plan.md#current-status) and the [Slice 6 checks](../plans/slice-6.md).

## Slice 7A completion handoff

[The DoD agreement](completion-agreement.md) now controls required completion evidence, separately
from feature acceptance criteria. Owner implementation/review/merge duties remain. New role guidance
hands back actual merge commits, PRs, target branches, workflow links and mappings to Foreman, keeps
ownership open, and adds only required post-merge checks. Foreman owns final completion, including
merge-only delivery. The owner and Foreman carry out these steps through their role guidance.

Roles leave worktrees/branches for [completed-plan watcher cleanup](completed-plan-cleanup.md).
Existing edited guidance is preserved, not silently migrated. The earlier Slice 6
cleanup description below explains historical records and read-only restart compatibility; it is
not current deletion authority for new roles. Old mappings require review before disposal.

## Responsibilities

The feature-owner coordinates implementation, independent review and merge. The watcher scaffolds,
notifies and disposes of validated completed-plan resources; Foreman alone dispatches owners.
Implementation and review workers report to their owner and do not update Forgetful.

The owner plans the actual feature changes, affected repositories, acceptance criteria and tests.
Generic tasks named Implementation, Review and Merge do not replace that detail. A small feature
may need only one implementation task; larger features need a useful breakdown and dependencies.

Scott agreed that clear requirements are sufficient to proceed. There is no separate mandatory
plan-approval round unless the repository requires one. Unresolved decisions still go back to the
user. Implementation follows the explicit automatic-approval policy below; repository protections
still apply.

## Role configuration

The Foreman dispatches owners; each owner launches workers through the AgentShell extension. There
is no Python worker controller. Each worker's `agent.json` owns its name, harness (`agent_type`),
model, effort and resource selections. The owner's roster contains only child file references.
Starter names are templates; later names are arbitrary. Implementation/review starter definitions
omit cwd so the owner's call supplies the assigned worktree. Every non-Pi child has a disabled,
empty roster.

Starter Foreman, owner and research definitions deliberately select their role cwd and native
instructions. Research calls omit the cwd override and carry absolute repository/worktree and
AGENTS.md paths for read-only inspection. Select by configured responsibilities, not fixed names.
Preserve the selected definition: a custom context-gathering worker may have a different valid
configuration. A conflicting call alone does not authorize removing configured cwd; surface genuine
configuration/task conflicts through maintenance. This clarifies guidance only, without changing
research agent.json, native permissions or liveness/no-concurrent-resume safeguards. Public setup
tests check delivered guidance/config consistency; native probes check launch and instruction
loading with controlled children. Neither proves model compliance. Existing copied guidance requires
deliberate reconciliation. Scott approved the specific DinoLand guidance edits recorded in the
[research cwd follow-up](../plans/slice-7.md#research-cwd-guidance-correction).

Init provisions the configured starter team once. Its worker menu offers Pi, Codex, Claude Code
and Antigravity; that menu does not define the full set of native app capabilities. The wizard
does not ask for skill paths. Optional initial skill flags are saved in the worker's
`agent.resources.skills`, not TOML.
Add files beneath a selected directory or edit that selection directly. Reload affected parent
snapshots before new launches; do not rerun init to register skills. Bundled guidance still requires
TDD. A root Foreman launch-setting change requires restart.

The owner reads the selected worker definition and supplies the full role, task, worktree and review
briefing, including absolute selected skill references and instructions to read them before work.
The normalized extension also supplies deterministic references for Codex/Claude children (1.5)
and Antigravity children (1.6).
It strips only outbound native `skills`, retaining the complete canonical saved selection and all
other resource options. Unsupported other options still fail through native checks. This is prompt
skill delivery, not native skill registration or proof of model compliance. Pi and OpenCode retain
native selected-skill support. The [release record](../plans/agent-definitions.md) covers the
audited bundle and controlled native checks.

Worker instructions and selected local skills must reach the native harness without replacing
repository instructions. Pi-specific resource options cannot be passed to a harness that does not
support them. Native profiles, settings, tools and permission controls remain relevant; task
instructions are not a sandbox. No skill or package download is needed for role selection.
Factory does not provision browser/computer-use tools for workers.

Owner guidance directs implementation calls, including review fixes, to pass `auto_approve=true`.
For Codex this disables approval prompts and the sandbox, not just network restrictions. Research
and review retain `auto_approve=false` unless separately authorized. The parent supplies these
controls; this is agent guidance, not Python enforcement or a native global-setting change.

Workers need worktree edits, access to the original repository's Git metadata and network/tool
operations for push, CI and GitHub review. Repository-required controls, CI, review and merge gates
remain. Conflicts with this policy and unavailable native capabilities must be reported rather than
overridden. No credential changes or native global configuration edits are authorized by the policy.
Setup checks do not establish that a worker's effective permissions support the whole workflow.

Older factories must not silently gain execution authority. Preserve existing configuration and
edited guidance. Enabling workers requires an explicit `execution_enabled` change in TOML,
suitable child definitions/references, and reconciliation of incompatible guidance. Stop delegated
work and reload affected parents before new launches. Ordinary init does not activate workers or
renew a fingerprint. Existing/DinoLand factories have no automatic migration.

## From implementation to merge

1. The owner gives an implementation worker the specific task, acceptance criteria, repository,
   worktree, applicable instructions and dependencies. It records the launch separately from a
   returned native session ID.
2. The worker uses TDD, runs local checks, commits and pushes its changes, then opens or reuses the
   repository PR. It checks the intended repository/head/base and follows repository templates and
   the owner's PR content guidance. The owner coordinates one feature PR per repository and names
   the PR-opening task when workers share a branch. After uncertain creation, the worker reuses a
   matching open PR; closed/merged PRs need reconciliation, not automatic reopening. The worker owns
   the CI correction loop and reports task IDs, the PR URL, exact commit, tests and CI evidence.
   Failed or unavailable checks mean blocked, not complete.
3. The owner verifies the returned PR and exact-commit evidence, records the PR in plan context and
   launches a separate review worker for one review pass per repository PR. Review findings identify
   the reviewed commit. The owner decides what needs fixing according to requirements and repository
   rules; implementation workers make and validate the fixes. Create feature-specific fix tasks
   rather than reopening completed implementation prerequisites. Review remains pending until the
   implementation fix report and exact-final-commit CI evidence are verified. The owner then accepts
   the reported fixes and completes review, without another reviewer or owner code-review pass.
   Resuming the owner does not reset this limit; it checks saved review evidence before dispatch.
   CI correction attempts remain allowed without restarting review. Unresolved blockers or
   repository requirements for further review go to Foreman; required approvals and gates are never
   bypassed.
4. ADRs and other required documentation are included before final validation. The owner rechecks
   the final PR head, required checks, review findings and repository approvals before merging.
   Changed commits need current evidence; an earlier green commit is not sufficient.
5. Merge uses the expected head commit and the repository's merge policy, without bypassing
   protections. A queued or scheduled merge is not a completed merge. Multiple repositories merge
   in a compatible order; partial progress is recorded rather than treated as an atomic operation.
6. After confirmed merge, the owner records the actual merge commits, target branches, PRs,
   workflow links and preserved mappings, then reports the handoff to Foreman. It retains resources,
   leaves ownership open and keeps only required completion checks unfinished. It does not complete
   the plan. See the [7A contract](completion-agreement.md#delivery-and-completion).

Independent agent review does not establish a second GitHub identity. If both agents use the same
account, findings can be posted as comments; they do not satisfy a required external approval.
Review retains its native approval restrictions; branch protections must be respected.

The delivery contract assigns PR creation to implementation. The worker opens the PR before
waiting for PR-triggered CI; it need not wait for checks that cannot start without a PR. Required
checks still must pass before implementation is complete. Draft status follows repository rules
and owner guidance, with no factory-wide draft-only requirement. Opening a PR grants no approval
or merge authority: the owner retains independent review and merge control.

## Durable state and recovery

Forgetful remains the durable record for tasks, worktree mappings, PRs and evidence. Native session
IDs and transient AgentShell Job IDs are different. A missing job record, silence or timeout does
not establish that a worker stopped. Check saved work and actual process status before resuming
or replacing it. Preserve work and report uncertainty rather than launch a competing worker.

The owner uses the native task APIs and current versions for transitions and claims. Forgetful
0.5.5's `update_task` cannot change `assigned_agent`; `claim_task` accepts only `todo` or `waiting`
and moves the task to `doing`. A worker's native ID may arrive only with its completed result.
Record launch intent separately and leave an unknown identity unset. Any later claim must use the
real returned ID and an eligible state, not an invented assignment API or a Job ID.

The owner records an in-flight task as `doing` without inventing a worker identity. Once the actual
native ID returns, it can transition through `waiting`, claim with that ID and the current version,
then verify evidence and criteria before marking it done. Each transition still requires eligible
state and satisfied dependencies. Interrupted transitions are reconciled from the current task.

Selected-session resume depends on the owning parent history and unchanged canonical child
selections. Full child definitions and parent membership are snapshots; reload adopts edits for
new launches, while changed selections fail resumes of older selected sessions. Skill contents
and directory membership are resolved again, not frozen by a settings fingerprint. AgentShell's
Codex resume command (0.5.0, unchanged in 0.6.0) does not forward its per-call approval/sandbox
option. If the effective native policy cannot be established as suitable, report that limit and use
a fresh worker only after confirming the previous one stopped. Do not silently enable bypass
permissions.

## Worktree cleanup and restart

Under Slice 6, a plan could remain active after the owner removed a merged worktree. The watcher
can still recover that plan after restart. Each ownership mapping can carry a `cleanup` object
with `state`, `pull_request_url` and `merge_commit`. The mapping retains the original repository,
local directory, branch and path.
Use the canonical GitHub PR URL and the actual full lowercase Git commit SHA from verified merge
evidence. Repository matching is case-insensitive, as on GitHub; the recorded URL is preserved.
Since slice 2 of the [domain contexts plan](../plans/domain-contexts.md), the watcher asks the
`Forge` whether the URL is a change request of the repository named by the configured remote,
not by the mapping's `repository` (the ticket source).

The earlier owner guidance called for saving `pending` before removal and `removed` only after
checking that the path and its registration were absent. The owner had to coordinate updates to
preserve other mappings because Forgetful description updates lack compare-and-swap protection.

The watcher validates the marker's shape; it does not verify the GitHub merge or CI evidence.
Its `Worktrees` port delegates read-only origin/path/registration checks to the Git adapter:

- No marker: existing worktree validation remains required; missing work is never recreated.
- `pending`: the tree must still validate. If missing, stop for interrupted-cleanup reconciliation.
- `removed`: the path must be absent, with no registration at that path or for that branch.
  Occupied paths, symlinks, stale registrations and changed origins stop without mutation.

The recovered notification retains the mapping and status. Foreman/owner must inspect actual PR
and task state, not launch implementation into a removed/pending tree. Partial epic cleanup keeps
separate status for each repository. This fixes restart after cleanup; it does not implement
post-merge deployment monitoring.

## Completion boundary

Slice 6 historically ended at verified merge and safe cleanup. Slice 7A now supplies the plain
Markdown agreement and agent-guided completion contract. Required checks and ownership remain open
until Foreman verifies them; excluded deployment/E2E checks need no tasks. The owner never completes
the plan at merge, even with a merge-only agreement.

Python validates setup and resource selection; agent guidance describes delivery and recovery.
Automated wiring tests cannot establish that a model follows the whole workflow. The agreed live
trial will use a disposable GitHub repository selected with Scott after automated checks pass.

Native cancellation remains limited by [agent-shell#28][cancellation]. No workaround is provided;
confirm process exit before resuming or replacing a worker.

[cancellation]: https://github.com/ScottRBK/agent-shell/issues/28
