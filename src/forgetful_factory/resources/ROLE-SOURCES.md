# Bundled role resources

The adjacent archive contains source files, never an installer or built executable. First setup
verifies each file against `role-resources.json`, copies missing files, and preserves edited files.
Ordinary repeated init preserves the existing setup without repair or synchronization. The manifest
records full upstream commits and SHA-256 hashes. No moving URL runs at initialization.

`role-resources-history.json` lists every SHA-256 that Factory has shipped for each bundle path,
including the current bundle. `forgetful-factory update` uses it to replace unedited files from
earlier releases. When adopting a new bundle, append each new hash and remove none; update
refuses to run when a current hash is missing. See the
[update ADR](../../../docs/adrs/role-resource-update.md).

Reviewed sources:

- ScottRBK/pi-agentshell-extension, commit `e80d062d064e87353daed50c8a77c9107e16e0eb`
  (package 1.6.0). MIT license included. Imports Node built-ins and Pi-provided peer modules.
  Its Python worker has an independent agent-shell-py 0.6.0 lock. With explicit consent,
  setup runs upstream `uv sync` against the bundled lock, with source builds, dev dependencies,
  config discovery, and Python
  downloads disabled. Verified metadata is staged in an independent temporary uv workspace to
  exclude ancestor workspace overrides. A successful input-matching receipt and import check are
  required for readiness. It creates the extension's real `.venv`; no interpreter override is used.
- ScottRBK/pi-hide-tools-extension, commit `a811fd2a2fcdb2ab94bf11b4ce4d6c0c9e210029`
  (package 0.1.0). Imports Node built-ins and Pi-provided modules. No installer or network calls.
  No upstream license file was present. Source remains attributed to Scott's repository.
- ScottRBK/pi-forgetful-extension, base `30d929ef91c2c1e2b613fad0f9ea2082936ffe9e`, with
  local patch `b1d7e82ba332e09cc503ceff6e797c1f1ab4ed6b5f8297ed9afd8bbd3987660e`. The patch
  hash is the SHA-256 of `git diff --cached --full-index --binary` in a checkout of the base after
  copying in the 42 bundled files and running `git add -A`. See the refreshes below.
  The original 40-file runtime closure was independently approved for inert internal inclusion.
  The runtime-alignment follow-up removes only the Factory-specific host gate from that closure.
  Its new patch hash covers the complete local diff against the same upstream revision. Its managed
  entrypoint is `pi-forgetful/factory.ts`; `index.ts` retains standalone behavior. New starter
  Foreman definitions select the managed entry, while child and edited legacy selections remain
  unchanged. Internal testing describes the audit scope, not a redistribution restriction.
  Retain applicable copyright and license notices when distributing bundled code.
  The unused post-close permission change was removed. Scott accepted the remaining concurrent
  workspace-path replacement limitation rather than adding containment work. Existing checks
  remain; source approval does not claim sandboxing, live enablement or backend/model access.
  Original exact-source approval: `implementation/source-audit/v7/approval.json` under
  `/tmp/factory-foreman-forgetful-2ptedi1m/`. All 15 prior bundle members are byte-identical.

The 1.5.0 published archive passed independent signature/provenance and source-byte verification.
Its exact 11 runtime files were adopted after source and artifact review. All four hide-tools files
and the SDK project/lock remain unchanged. Normalized definitions and Codex/Claude prompt skill
references pass real Pi 1.4.0 SDK/fake-native probes without inference. These probes do not install
the worker or establish model compliance. Audit evidence is under
`/tmp/factory-normalized-approved-O7PbkX/extension/bundle-audit`.

Review covered import/dependency manifests, process launch paths, upstream setup consent,
configuration writes, worker protocol and tool rendering. AgentShell runs a fixed local Python
worker with argument arrays; that worker delegates agent execution to the AgentShell library.
Hide-tools writes only its preference file under the selected Pi directory. Both extensions run
with the host user's privileges. This review is not a guarantee of security or Pi compatibility.

The hide-tools package declares Pi 0.99.1/0.99.2 peers. The factory does not use npm to resolve
or replace those peers; native compatibility checks use the reviewed runtime below.
The adjacent `install-locks.zip` pins Pi 1.4.0 with its normal Undici 8.10.2 dependency, without an
override. Its SHA-256 is `eba2b047dfed011a219b5d4f53133cf51d687ce40dd25416dfe91ce9556727f6`.
Scott rejected the earlier Factory-only dependency policy. The follow-up changes one package entry;
all other npm entries and Python requirements remain unchanged. Before adoption, the Undici archive
was checked against npm's SHA-512 integrity and registry signature. It has no installation hooks or
runtime dependencies. Fresh OSV checks still report eight advisories; alignment is not a security
clearance or an exposure assessment. No package was installed during this change.
The experimental Milo parser remains disabled. Evidence and exact diffs are under
`/tmp/factory-pi-alignment-YYrJLb/`; see the
[runtime-alignment record](../../../docs/plans/foreman-memory.md#runtime-alignment).

The earlier independent audit of the overridden lock verified 119 archives and 15,012 installed
files. Its clean advisory result does not apply to this restored upstream dependency. Historical
evidence: `implementation/AUDIT.md` under `/tmp/factory-foreman-forgetful-2ptedi1m/`.
Installer audit and memory-source approval remain separate from licensing and release readiness.
Pi installs with `npm ci --ignore-scripts` into `.factory/runtime/pi`. The hash-bearing Python
requirements are unchanged; Forgetful 0.5.5 uses wheel-only, hash-checked `uv pip sync` in its own
`.factory/runtime/forgetful` environment. The reviewed Python resolution targets Python 3.12.
The factory asks before either installation. Existing executables are never upgraded.

Ubuntu 24.04 amd64 has a consent-gated `apt-get` recipe for tmux 3.4-1ubuntu0.1. A simulation must
report zero upgrades and removals before proceeding. APT uses configured distro repositories;
privileged package installation and OS dependencies remain an explicit trust boundary. There is
no APT index update. Other platforms and custom executable names require manual installation.

The factory defaults Pi's fallback binary downloads and Forgetful model downloads to offline/cache
mode. Local checks need an already provisioned model cache. Review and prepare models separately.
## Adopting a new bundle

1. Fetch the exact upstream commit; never a moving branch name.
2. For `pi-forgetful`, rebuild the Factory patch as the diff between the bundled files and the
   recorded base. Apply it with `git apply --3way`. Resolve conflicts by keeping upstream's code
   and re-applying Factory behavior: the managed `factory.ts` entry, fixed project, no host gate.
3. Recompute the runtime import closure from the entry points. Removal of a dropped file is not
   implemented yet; add it, with a CLI test, before adopting a bundle that drops one.
4. Review the runtime diff: imports, process launches, network, file writes, environment reads,
   logging and dependency manifests. Type-check and run upstream tests on the patched tree.
   Strict `tsc` fails when the extension's settings type gains or loses a key. Add a new key to
   `SETTING_KEYS` in `src/bootstrap/factory.ts`, and also to `FACTORY_OWNED_KEYS` when it sets a
   path, network target or identity.
5. Rebuild the zip (sorted names, deflate, 2026-01-01 timestamps, mode 0600). Update the manifest
   revision, patch hash and file hashes. Append every new hash to the history file.
6. Run the full suite and `update --dry-run` against real factories. Record the evidence here.

## 2026-12-21 pi-forgetful refresh (`30d929e`)

The second refresh of the day. Moved from base `86276aa` to `30d929e`, one upstream commit on
`main` by Scott, unsigned. It passed the GitHub Actions `Check` workflow (run `50795039053`).
The runtime closure stays at 42 files with the same external imports. Only `src/capture.ts`
changes. `package.json`, the npm lock, `agentshell` and `hide-tools` bytes are unchanged.

The change makes the capture candidate format strict:

- Memory candidates: a candidate that is not `kind:maintenance` must have all five keys `title`,
  `content`, `context`, `keywords` and `tags`, and must not have `searchDescription`. The error
  names the missing keys. The Forgetful server still checks the values and their lengths.
- Maintenance-only items: `kind:maintenance` still needs a nonblank `searchDescription`. A
  `create` or `supersede` decision on such an item without the five memory keys is refused; the
  error tells the model to retire, merge, skip, escalate or send a full memory candidate.
- Overlap search: the query now comes from `overlapSearchQuery`. Maintenance items search by
  `searchDescription`; memory candidates search by title and content, with context.
- Corrections: the merge-correction check tests for the same five keys and names the missing
  ones. The correction prompt asks the model to fix all errors in one submission.
- Tool and field descriptions say which fields belong to which kind.

Runtime review: the change is validation and prompt text only. There are no new imports,
processes, network origins, file writes, environment reads or log output.

The patch hash `8c4c78b3…` reproduced from the bundled files against `86276aa`. The patch applied
to `30d929e` with `git apply --3way` and no conflicts. The patch also changes `src/capture.ts`
(fixed project option, `getProject` read wrapper, fixed destination check), but away from the
upstream change. The rebuilt patch differs only in that file's blob IDs and hunk line numbers, so
the patch hash changes to `b1d7e82b…`.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the include list, passes. Upstream's
1,428 tests give the same result on the patched and plain trees: 1,042 pass, 0 fail, 386 skipped.
Dev dependencies were copied from Scott's checkout at `30d929e`, whose package files match that
commit; nothing was installed. The architecture script reports the same single `factory.ts`
inventory entry (`17` reviewed legacy edges). The zip builder reproduced the old `276,542`-byte
zip byte for byte; the new zip is `277,429` bytes. The manifest, history and zip agree for all 57
files. Factory's full suite passes (`1,048` passed, `15` skipped). Read-only
`update --dry-run` plans `0` changes on the current `herdr` factories, and `1` addition plus
`9` replacements (`0` edited) on the two `tmux` factory snapshots from the previous refresh.

## 2026-12-21 pi-forgetful refresh

Moved from base `aee0628` to `86276aa`, two upstream commits on `main` by Scott, unsigned.
`8a69aff` changes runtime code; `86276aa` changes one test fixture only. Both passed the GitHub
Actions `Check` workflow (runs `50786657943` and `50789907198`). The runtime closure stays at 42
files (`41` TypeScript modules plus `package.json`) with the same external imports. Three files
change: `src/model-context.ts`, `src/model.ts` and `src/queue.ts`. `package.json`, the npm lock,
`agentshell` and `hide-tools` bytes are unchanged.

The change limits the size of private-task compaction summaries:

- Summary budget: compaction prompts ask for a summary under a target size (20% of the summary
  reply allowance, at most 2,000 tokens). When the earlier summary is larger than the trigger
  (40% of the allowance, at most 4,000 tokens), the task first asks the same memory model to
  condense that summary in place, with no new records. The result must be below the trigger or at
  most 75% of the old size, and the context must get smaller. If not, the step fails and no
  records are clipped.
- Durable reuse: the capture queue accepts a shorter summary at the same history boundary. It
  records SHA-256 digests of the replaced summary texts (`replacedSummaryDigests`, at most 16) in
  the existing snapshot store. Older work still cannot replace a newer summary on the same path.
- Settings check: a `reserveTokens` value of 1 is now refused, because the summary reply
  allowance is 80% of it.

Runtime review: no new external imports, processes, network origins, file writes or environment
reads. The condense step uses the existing memory-model call and sends only the earlier summary,
which is already derived from the same evidence. The digests use `createHash` from `node:crypto`,
which `queue.ts` already imported.

The old patch hash reproduced from the bundled files against `aee0628` and applied to `86276aa`
with `git apply --3way` and no conflicts. The patch touches none of the three changed files, so
the rebuilt patch is byte-identical and its hash is unchanged.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the project's include list, passes.
Upstream's 1,421 tests give the same result on the patched and plain trees: 1,036 pass, 0 fail,
385 skipped. Dev dependencies came from Scott's checkout at `86276aa`, whose package files match
that commit; nothing was installed. Upstream's architecture script reports the same single
`factory.ts` inventory entry (`17` reviewed legacy edges). Run it with a copied `node_modules`:
through a symlink it reports a false `src/capture.ts` edge on both trees. The zip builder
reproduced the old `274,088`-byte zip byte for byte before the swap; the new zip is `276,542`
bytes. The manifest, history and zip agree for all 57 files. Factory's full suite passes (`1,048`
passed, `15` skipped). Read-only `update --dry-run` plans `0` changes on the current `herdr`
factories, and `1` addition plus `8` replacements (`0` edited) on two `tmux` factory snapshots.
The snapshots are the pre-herdr backups of 2026-12-08; their files match the `c215c01` manifest.

## 2026-12-10 pi-forgetful refresh

Moved from base `c215c01` to `aee0628`, one upstream commit on `main` (verified on GitHub Actions
`Check` run `48649962998`). The runtime closure grows from 41 to 42 files (`41` TypeScript modules
plus `package.json`) with the same external imports: one file is added
(`src/adapters/pi/planning-render.ts`) and five change (`src/domain/planning.ts`,
`src/application/ports/planning.ts`, `src/application/planning.ts`,
`src/adapters/forgetful/planning.ts` and `src/adapters/pi/planning.ts`). `package.json`, the npm
lock, `agentshell` and `hide-tools` bytes are unchanged.

The change redesigns the read-only planning viewer and speeds up its REST reads:

- Layout and hierarchy: `PlanBrowser` renders a responsive two-column master-detail view on wide
  terminals (`>= 92` columns) and a single-column view on narrow terminals, with Unicode segmented
  progress bars, grouped `Now` / `Next` (calm dim `queued` for dependency-blocked `todo` items) /
  collapsible `Done` sections, hidden raw UUID claims (`claimed`), preserved multiline breaks in
  descriptions/goals/context, `.unref()`'d Braille spinner and cold-load skeleton, and mouse
  click/wheel navigation.
- Scope and concurrency: `[Active]` / `[All]` filtering (`a` key or header pill) queries
  `GET /plans?project_id=<id>` when `All` is selected, parses sanitized `external_ref` fields,
  reads visible plan task summaries concurrently, runs selected plan detail and task summary reads
  in parallel, and retains healthy `planTasks` across plan switches until `task_count` changes or
  details close.

Runtime review: no new external imports, processes, network origins, file writes or environment
reads. All requests remain read-only `GET` calls through the existing authenticated bounded REST
transport, with control, bidi/zero-width and known-secret sanitization.

The old patch hash reproduced from the bundled files against `c215c01` and applied to `aee0628`
with `git apply --3way` and no conflicts, preserving Factory's `fixedProjectId` and
`ManagedPlanningPreferences` hunks in `adapters/forgetful/planning.ts`, `application/planning.ts`
and `bootstrap/planning.ts`.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the project's include list, passes.
Upstream's 1,405 tests give the same result on the patched and plain trees: 1,020 pass, 0 fail,
385 skipped. Dev dependencies came from Scott's checkout, whose package files match `aee0628`;
nothing was installed. Upstream's architecture script reports the same single `factory.ts`
inventory entry (`17` reviewed legacy edges). The zip builder reproduced the old `263,172`-byte zip
byte for byte before the swap. Factory's resource, lifecycle and architecture suites pass (`1,045`
passed, `15` skipped; `herdr-app check` requires a GPU display surface outside headless shells).
Read-only `update --dry-run` plans `0` changes on current `herdr` factories and `1` addition plus
`5` replacements (`0` edited) on `c215c01` `tmux` factory snapshots.

## 2026-12-06 pi-forgetful refresh

Moved from base `3a2150c` to `c215c01`, one upstream commit by Scott, unsigned and pushed to
`main` without a pull request. GitHub `main` and Scott's checkout are both at `c215c01`. The
runtime closure stays at the same 40 files, plus `package.json`, with the same external imports.
Four files change: `capture-limits.ts`, `capture.ts`, `model-context.ts` and `model.ts`.
`package.json`, the npm lock, `agentshell` and `hide-tools` bytes are unchanged.

The change sends less to the memory model. The model still chooses each action.

- History and private summaries: assistant thinking blocks are left out. Pinned originals and
  explicit `read_capture_evidence` reads keep them.
- Merge, correction and link review: these steps get only the evidence entries that the
  candidate, its resources or its decision cite, plus the raw records of cited images. They no
  longer get the full conversation. Correction input drops repeated draft and failure fields.
- Field limits: the "aim for" content length target is removed. The published limits and the
  merge-fit rule stay.

Runtime review: no new external imports, processes, network targets, file writes or environment
reads. The changes select and trim data that capture already holds.

The old patch hash reproduced from the bundled files against `3a2150c`. The patch applied to
`c215c01` with `git apply --3way` and no conflicts. Its changed and context lines are identical;
only blob hashes and hunk line numbers changed, which changes the patch hash. The Factory hunks in
`capture.ts` (fixed project, `getProject`, source inspector) do not touch the new code.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the project's include list, passes.
Upstream's 1394 tests give the same result on the patched and plain trees, test by test:
1009 pass, 0 fail, 385 skipped. Dev dependencies came from Scott's checkout, whose package files
match `c215c01`; nothing was installed. Upstream's architecture script gives the same two
findings on the old and new patched trees. The zip builder reproduced the old zip byte for byte
before the swap.
Full Factory suite: 868 passed, 14 skipped. Read-only `update --dry-run` from the source tree:
DinoLand and the second live factory each plan 9 replacements, 0 additions and 0 edited. Five
are the AgentShell 1.6.0 files, which neither factory has applied yet; four are these files.

## 2026-12-05 AgentShell extension 1.6.0

Moved from `5acb6aa` (1.5.0) to `e80d062` (1.6.0), the commit at tag `v1.6.0`. The npm tarball
is byte-identical to the tag and has valid registry signatures and SLSA provenance. Its worker
lock pins `agent-shell-py` 0.6.0. The full audit is in
[agentshell-0.6-audit.md](../../../docs/plans/agentshell-0.6-audit.md).

Five bundled files change: `index.ts`, `runner.ts`, `package.json`, `python/pyproject.toml` and
`python/uv.lock`. The other six `agentshell` files, `hide-tools` and `pi-forgetful` are unchanged.
The change adds Antigravity to the roster prompt-skill mapping. It also adds two optional
environment variables, `PI_AGENT_SHELL_PYTHON` and `PI_AGENT_SHELL_RUNTIME_DIR`, which replace
the bundled `.venv` when set. Factory sets neither.

Runtime review: one new import (`resolve` from `node:path`), the two environment reads above, and
one new probe process (`python -I -c "import agent_shell"`). No new network target or file write.

The zip builder reproduced the old zip byte for byte before the swap. Full Factory suite:
868 passed, 14 skipped. Read-only `update --dry-run` from the source tree: DinoLand and the
second live factory each plan 5 replacements, 0 additions and 0 edited.

## 2026-11-30 pi-forgetful refresh

Moved from base `365bcf3` to `3a2150c`, one upstream commit by Scott, unsigned and pushed to
`main` without a pull request. GitHub `main` and Scott's checkout are both at `3a2150c`. The
runtime closure stays at the same 40 files, plus `package.json`, with the same external imports.
Two files change: `capture-limits.ts` and `capture.ts`. `package.json`, the npm lock,
`agentshell` and `hide-tools` bytes are unchanged.

Live capture still merged into memories near Forgetful's content limit, and the corrections could
not cut the result enough. The changes are prompt text only; the model still chooses each action.

- Decide: a length check comes before the merge guidance. The model adds the `content_length`
  values; when the sum is over the limit, it chooses create, also for the same subject. The
  decision prompt now gets only the content limit, not the full field-limit list.
- Compose: rewrite the whole memory to fit, instead of joining the texts.
- Correction: cut the stated excess in one step. If a merge cannot fit without losing content,
  submit a create decision with only the new knowledge.
- Extract: name the subject in each candidate, and split a candidate that would be over the limit.

Runtime review: no new external imports, processes, network targets, file writes or environment
reads. The new prompt text uses the same cached `/.well-known` limits read.

The old patch hash reproduced from the bundled files against `365bcf3`. The patch applied to
`3a2150c` with `git apply --3way` and no conflicts. Its changed and context lines are identical;
only blob hashes and hunk line numbers changed, which changes the patch hash.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the project's include list, passes.
Upstream's 1391 tests give the same result on the patched and plain trees, test by test:
1007 pass, 0 fail, 384 skipped. Dev dependencies came from Scott's checkout, whose package files
match `3a2150c`; nothing was installed. Upstream's architecture script gives the same two
findings on the old and new patched trees. The zip builder reproduced the old zip byte for byte
before the swap.
Full Factory suite: 849 passed, 14 skipped. Read-only `update --dry-run` from the source tree:
DinoLand and the second live factory each plan 2 replacements, 0 additions and 0 edited.

## 2026-11-29 pi-forgetful refresh

Moved from base `d2cff4c` to `365bcf3`, one upstream commit by Scott, unsigned and pushed to
`main` without a pull request. GitHub `main` and Scott's checkout are both at `365bcf3`. The
runtime closure stays at the same 40 files, plus `package.json`, with the same external imports.
Two files change: `capture-limits.ts` and `capture.ts`. `package.json`, the npm lock,
`agentshell` and `hide-tools` bytes are unchanged.

- The overlap decision and merge composition inputs give `content_length` for each memory and
  candidate, counted in code points as Forgetful counts them. The model cannot count characters,
  so merges near Forgetful's content limit failed after each correction.
- Lengths are measured before redaction and saved with the overlap checkpoint, so a resumed
  decision states the stored length.
- The overlap decision prompt states Forgetful's published limits. When a content limit is
  published, a merge must fit it; otherwise the model creates separate knowledge.
- The limits are read before the model-call permission check, as for the other prompts.

Runtime review: no new external imports, processes, network targets, file writes or environment
reads. The overlap prompts use the same cached `/.well-known` limits read, once per capture pass.

The old patch hash reproduced from the bundled files against `d2cff4c`. The patch applied to
`365bcf3` with `git apply --3way` and no conflicts; the three files it adds apply directly. Its
changed and context lines are identical; only blob hashes and hunk line numbers changed, which
changes the patch hash.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the project's include list, passes.
Upstream's 1389 tests give the same result on the patched and plain trees, test by test:
1006 pass, 0 fail, 383 skipped. Dev dependencies came from Scott's checkout, whose package files
match `365bcf3`; nothing was installed. Upstream's architecture script gives the same two
findings on the old and new patched trees. The zip builder reproduced the old zip byte for byte
before the swap. Full Factory suite: 849 passed, 14 skipped. Read-only `update --dry-run` from the
source tree: DinoLand and the second live factory each plan 2 replacements, 0 additions and 0
edited.

## 2026-11-28 pi-forgetful refresh

Moved from base `d9a7c98` to `d2cff4c`, the squash merge of PR #7 (three commits by Scott; GitHub
reports the merge commit as verified). GitHub `main` is at `d2cff4c`, and its tree is the same as
the PR head `a5d2c50` in Scott's checkout. The runtime closure grows from 39 to 40 files, plus
`package.json`, with the same external imports. One file is new, `src/capture-limits.ts`, and four
change: `capture.ts`, `contracts.ts`, `http.ts` and `http-knowledge.ts`. `package.json`, the npm
lock, `agentshell` and `hide-tools` bytes are unchanged.

- Capture prompts state Forgetful's own published field limits. The extension reads them once
  per capture pass from `/.well-known` on the configured server (`getDeployment`, which the
  planning adapter already uses). A 404 or 405 means no limits, and other read errors are logged
  at debug level; capture then continues without numbers. Type and field names must match
  `^[a-z][a-z0-9_]{0,63}$` and bounds must be safe non-negative integers before they reach a
  prompt. The fixed "at most 2000 characters" merge text is replaced by the published limit.
- Readback no longer applies the extension's own length and count limits to memory, project and
  knowledge fields; Forgetful owns them. The response byte limits (1 MB, 14 MB for files) stay.
- Each model call checks the read permission again just before it starts.

Runtime review: no new external imports, processes, network targets, file writes or environment
reads. The only new request is the `/.well-known` read above, on the same server.

The old patch hash reproduced from the bundled files against `d9a7c98`. The patch applied to
`d2cff4c` with `git apply --3way` and no conflicts. Its changed and context lines are identical;
only blob hashes and hunk line numbers changed, which changes the patch hash.

Validation: strict `tsc --noEmit`, with `factory.ts` added to the project's include list, passes.
Upstream's 1383 tests give the same result on the patched and plain trees, test by test:
1002 pass, 0 fail, 381 skipped. Dev dependencies came from Scott's checkout, whose package files
match `d2cff4c`; nothing was installed. Upstream's architecture script gives the same two
findings on the old and new patched trees (40 production modules instead of 39). The zip builder
reproduced the old zip byte for byte before the swap. Read-only `update --dry-run` from the
source tree, 0 edited in both: the second live factory plans 1 addition and 4 replacements;
DinoLand plans 1 addition and 10 replacements, because it did not take the `d9a7c98` refresh.

## 2026-11-25 pi-forgetful refresh

Moved from base `574a4e8` to `d9a7c98` (two upstream commits by Scott, unsigned). GitHub `main`
and Scott's checkout are both at `d9a7c98`. The runtime closure stays at the same 40 files, with
the same external imports. 8 files changed: `package.json`, `contracts.ts`, `capture.ts`,
`capture-feedback.ts`, `capture-links.ts`, `capture-merge.ts`, `knowledge-write.ts` and
`extension.ts`. `agentshell` and `hide-tools` bytes and the npm lock are unchanged.

- `37ad7b2`: Forgetful's 404 answer to a dispatched write now counts as a rejection, like 400 and
  422, so the error goes back to the model for correction. Before, the outcome was unknown. The
  check moved into `rejectedHttpStatus` and `rejectedHttpError` in `contracts.ts`.
  `capture-feedback.ts` already counted 404, so read errors do not change.
- `d9a7c98`: `/forgetful project init` shows Forgetful's error text, and the missing-origin
  message says that the origin must name owner/repo. `package.json` adds only a `check:real`
  script.

Runtime review: no new external imports, processes, network targets, file writes or environment
reads. `extension.ts` also imports `ForgetfulHttpError` from the bundled `http.ts`.

The old patch hash reproduced from the bundled files against `574a4e8`. The patch applied to
`d9a7c98` with `git apply --3way` and no conflicts. Its changed and context lines are identical;
only the blob hashes in its `index` lines changed, which changes the patch hash.

Validation: strict `tsc --noEmit`, including `factory.ts`, passes. Upstream's 1356 tests give the
same result on the patched and plain trees, test by test: 983 pass, 0 fail, 373 skipped. Dev
dependencies came from Scott's clean upstream checkout at `d9a7c98`, whose package files match;
nothing was installed. Upstream's architecture script gives the same findings on the old and new
patched trees. The zip builder reproduced the old zip byte for byte before the swap. Factory's
full suite: 761 passed, 14 skipped. With native tests on the Pi 1.6.0 SDK: 772 passed,
3 skipped (the Ubuntu 24.04 tmux recipe). Ruff and the 7 import contracts pass. Read-only
`update --dry-run` from the source tree, 0 edited and 0 to add in both: the second live
factory and DinoLand each plan the same 8 replacements.

## 2026-11-23 managed memory settings

Same base `574a4e8`; only the Factory patch changed, in two files ([issue #5][issue-5]).

- `src/bootstrap/factory.ts` (Factory-only): the managed entry no longer checks `enabled`,
  `capture_mode` and `model` itself, and no longer hardcodes the other settings. It refuses keys
  that Factory sets and unknown keys. It then calls the extension's exported
  `loadForgetfulConfig()` with `forgetful.json` as both the user and the project settings file.
  Factory still sets the server, authentication, project, scope and state folders.
- `src/extension.ts`: in managed mode, the no-model warning and the blocked-command message
  point to the selected Foreman `forgetful.json`.

Runtime review: no new imports, processes or network targets. The extension's ordinary reader
reads `forgetful.json` again after Factory's bounded, no-follow read. A file replaced between the
two reads is within the accepted workspace path-replacement limitation above. The loader also
reads optional `prompts/*.md` beside `forgetful.json`; Factory ignores the result. File logging
is new only when `forgetful.json` sets `logging`; logs stay in `.factory/data/pi-forgetful/logs`.

Validation: the old patch hash reproduced before the change. Strict `tsc --noEmit`, including
`factory.ts`, passes. Upstream's 1359 tests give the same result on the earlier and new patched
trees: 990 pass, 0 fail, 369 skipped. Factory's full suite with native tests on the Pi 1.6.0
SDK: 658 passed, 3 skipped. Read-only `update --dry-run`, 0 edited and 0 to add in both:
DinoLand plans 9 replacements, the second live factory 3.

## 2026-11-23 pi-forgetful refresh

Moved from base `45a0b79` to `574a4e8` (one upstream commit). In the 40-file runtime closure,
only `src/model-context.ts` changed, and its imports did not. `agentshell` and `hide-tools`
bytes, `package.json` and the npm lock are unchanged.

- `574a4e8`: history summaries keep Pi's full summary reply (80% of `reserveTokens`, capped by
  `maxTokens`). Before, a batch that filled most of the private window got a reply cut to the
  space left. The provider then stopped at "length", so the capture job failed and blocked later
  jobs on its branch. Now such a batch splits between whole records; one record that cannot fit
  fails with the existing "cannot fit" error. Task replies keep their cap. The change is local
  token budgeting only: no new imports, processes, network, file writes or environment reads.

The old patch hash reproduced from the bundled files against `45a0b79`. The Factory patch does
not touch `model-context.ts`, and no patched file changed upstream, so the patch applied without
conflicts and its hash is unchanged.

Validation: strict `tsc --noEmit`, including `factory.ts`, passes. Upstream's 1359 tests give
the same result on the patched and plain trees: 990 pass, 0 fail, 369 skipped. That includes the
three new tests: the near-window split, the single-record failure and the real Pi SDK queue
drain. Dev dependencies came from Scott's clean upstream checkout at `574a4e8`, whose package
files match; nothing was installed. Factory's full parallel suite: 646 passed, 9 skipped; ruff
and import contracts pass. Read-only `update --dry-run` from the built wheel, 0 edited
and 0 to add in both: the second live factory, already on `45a0b79`, plans 1 replacement;
DinoLand plans 8.

## 2026-11-22 pi-forgetful refresh

Moved from base `e670a88` to `45a0b79` (five upstream commits). The runtime closure stays at the
same 40 files; 8 changed: `model-context.ts`, `logging.ts`, `model.ts`, `capture.ts`,
`config.ts`, `extension.ts` and both `planning.ts` files. `agentshell` and `hide-tools` bytes,
external imports and `package.json` are unchanged.

- `b4630a8`: private memory tasks always compact when needed. Pi's `compaction.enabled` now
  controls only the main session. Before, a profile with it off failed every long-session capture.
- `4cdf632`: debug logging keeps complete events as numbered trace chunks, plus event and task
  IDs. Rows still pass credential exclusion and sanitizing. The log folder is now created 0700 and
  files 0600. Logging stays `off` unless a user selects `debug`; Factory does not change it.
- `d2a04ea`: the default recall model timeout rises from 5 to 15 seconds.
- `45a0b79`: SonarQube refactor of status and planning code; no new capabilities, imports or
  process, network or file access.
- `a0587f7`: tests only.

The old patch hash method was not recorded and its evidence folder no longer exists, so the patch
was rebuilt from the bundled files against `e670a88`: 10 modified and 3 Factory-only files. Two
conflicts were resolved by hand. In `extension.ts`, upstream's new `refreshStatusProject` keeps
Factory's managed-mode skip and `config` argument, and status keeps Factory's managed and fixed
project text. In `application/planning.ts`, upstream's new `readProject` keeps the fixed project.

Validation: strict `tsc --noEmit`, including `factory.ts`, passes. Upstream's 1356 tests give
the same result on the patched and plain trees: 987 pass, 0 fail, 369 skipped. That includes the
new Pi SDK test with auto-compaction off. Factory's native probes pass with the Pi 1.3.0 SDK. The
Pi 1.4.0 pin was not probed. Read-only `update --dry-run` on DinoLand and the second live factory
plans 8 replacements, 0 additions and 0 edited files each. Evidence was in this session's scratch
folder.

## Historical audits

The 2026-10-17 independent extension audit verified release 1.4.0 and worker 0.5.0.
That upgrade changed seven agentshell archive members; hide-tools was unchanged.
Evidence: `/tmp/astra-factory-1.4-audit/report.md` (local audit handoff).

The 1.4.1 follow-up inspected the local official release tag and its delta from 1.4.0. Five
members changed: `package.json`, `config.ts`, `index.ts`, `limits.ts` and `runner.ts`. They rename
configuration keys and their uses to snake_case. Dependency declarations, package scripts and
the Python worker/lock are unchanged. Each bundled member matches the immutable source commit
and the manifest's SHA-256. Evidence: `/tmp/factory-extension-141/audit.json`.
Registry DNS was unavailable, so published npm artifact integrity/provenance and fresh advisory
checks were not repeated. That 1.4.1 bundle used inspected Git source, not an unverified download.

The narrow Forgetful 0.5.5 audit verified source commit
`8964f8e626bc4945d2ca3cc2bd38a69ff44082e6` and 114 wheels for CPython 3.12,
Linux x86-64, glibc 2.39. The other 113 transitive versions and npm locks are unchanged.
Forgetful wheel SHA-256:
`a9c4089a8fb6efb8fdadd64136c1ae7fd797fbf2522614d0296a72e924789602`.
Source archive SHA-256 (not installed under the wheel-only policy):
`435a46380f5440164a1e46b210cb3a763824e755967f83c8984b539742bc530a`.
Evidence: `/tmp/forgetful-055-audit/AUDIT.md` (local audit handoff).
Neither audit proves a fresh host installation, live authentication, or autonomous planning.
Existing executables and edited installed resources require explicit reconciliation.

[issue-5]: https://github.com/ScottRBK/factory/issues/5
