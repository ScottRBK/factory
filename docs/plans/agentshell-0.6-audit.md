# AgentShell 0.6.0 and extension 1.6.0 audit

Scope: upgrade the Factory's direct `agent-shell-py` dependency from 0.5.0 to 0.6.0, and the
bundled Pi AgentShell extension from 1.5.0 to 1.6.0. The extension's Python worker lock moves to
`agent-shell-py` 0.6.0 in the same release. Purpose: Antigravity (`agy`) workers.
`pi-forgetful` has no newer upstream commit; its bundle is unchanged.
Audit performed on 2026-12-05, before changing the manifest, lockfile or bundle.

## agent-shell-py 0.6.0

- [PyPI metadata][pypi]: Python >=3.12, MIT, no `Requires-Dist`. OSV and PyPI report no
  advisories for 0.6.0 at review time. This is a dated lookup, not proof of no vulnerabilities.
- Downloaded wheel and sdist hashes match PyPI. The [GitHub release][release] for v0.6.0 has no
  attached files, so the cross-check against release artifacts that 0.5.0 had was not possible.
- PyPI publish attestations name `ScottRBK/agent-shell`, workflow `publish.yml`, ref
  `refs/tags/v0.6.0`, trigger `release` and source commit
  `8b3f7d1b97d9cc66d4e9137da03ad38eff0b62ff`, which is the tag's commit. Each statement signature
  verifies with its certificate key. The Rekor time is inside the certificate's validity. The
  certificate chain and Rekor inclusion proof were not checked. The tag is lightweight and unsigned.
- The wheel matches `src/agent_shell` at the tag, except for the generated `_version.py`. All 50
  RECORD hashes match. There are no entry points, `.pth` files or `sitecustomize`/`usercustomize`.
- Source change: one new adapter, `antigravity_adapter.py`, plus its registration (`shell.py`,
  `models/agent.py`). Other changes are tests, docs and Nix packaging. The adapter launches `agy`
  with argument lists and no shell. Without `auto_approve` it pins `agy` to review mode for the
  run; with it, it passes `--dangerously-skip-permissions`, like Codex's bypass. Per-run settings
  are passed with `--settings` and are not saved. The adapter accepts no session resources.
  `agy mcp add/remove` run only from AgentShell's separate MCP-management methods, which write
  `~/.gemini/config/mcp_config.json`. Neither Factory nor the extension worker calls them.

## pi-agentshell-extension 1.6.0

- npm `latest` is 1.6.0, published by GitHub Actions. `gitHead` and the SLSA provenance source
  are commit `e80d062d064e87353daed50c8a77c9107e16e0eb` at `refs/tags/v1.6.0`, workflow
  `publish.yml`. The tarball's SHA-512 matches the registry integrity. Both registry signatures
  and the SLSA provenance signature verify. The tag is lightweight and unsigned.
- All 14 tarball files are byte-identical to `git archive v1.6.0`. No `dependencies`, no install
  scripts; peer dependencies and `engines` are unchanged. OSV reports no advisories.
- Bundled runtime files that change: `index.ts`, `runner.ts`, `package.json`,
  `python/pyproject.toml`, `python/uv.lock`. `worker.py`, `config.ts`, `jobs.ts`, `limits.ts`,
  `extensions/agentshell.ts` and `LICENSE` are unchanged. The worker lock pins
  `agent-shell-py` 0.6.0 with the wheel and sdist hashes checked above.
- `index.ts`: `antigravity` joins `codex` and `claude_code` in the roster prompt-skill mapping.
  Selected skills become read-before-work file references; the native request sends `skills: []`.
  Other changes are tool-description text and runtime guidance messages.
- `runner.ts`: the only new import is `resolve` from `node:path`. New environment reads:
  `PI_AGENT_SHELL_PYTHON` selects an existing interpreter and disables setup;
  `PI_AGENT_SHELL_RUNTIME_DIR` moves the virtualenv. With neither set, the worker uses
  `python/.venv` as before. The runtime check now also runs `python -I -c "import agent_shell"`
  once per load, with a 5 s timeout. Setup still runs `uv sync --locked --no-build`.

## Artifact SHA-256

```text
agent_shell_py-0.6.0-py3-none-any.whl
1df26761c63383feae901aaa3e1492cae622b19eef883790ec7c255b2eeebd23

agent_shell_py-0.6.0.tar.gz
879f861567dc314cf9a36611b552cbd2e88bf39e4524ae4e86f84ab35ff78c8e

pi-agentshell-extension-1.6.0.tgz (npm integrity)
sha512-fcb+49sxm1EVDIYu8bRNGRysYcYaJJUUIgDQw23xLb4kVPkaTehsWiqP8BCKFjHlTcNPZF4um151z2PcQPrQxA==
```

## Decision and limits

Both packages are approved for the Factory environment and the bundle, under the 0.5.0 audit's
use constraints. No transitive dependency is added.

- If `PI_AGENT_SHELL_PYTHON` or `PI_AGENT_SHELL_RUNTIME_DIR` is set in the environment that
  starts Pi, the extension uses that interpreter or location, not the Factory-installed
  `.venv`. Factory does not set them and does not clear them. Its readiness check still inspects
  the bundled `.venv`.
- Antigravity needs a native `agy` sign-in. AgentShell measured its flags on `agy` 1.5.20. No
  live `agy` run was made in this audit.

## Factory change

- `pyproject.toml` pins `agent-shell-py==0.6.0`. `uv lock` changed only that package.
- The bundle carries extension 1.6.0. The zip builder first rebuilt the old zip byte for byte.
- Setup offers Antigravity as worker app 4, with efforts `low`, `medium`, `high`, `xhigh` and
  `max`. Its worker definition selects only `skills`, like Codex and Claude Code.
- Research setup stays Pi-only. The refusal now gives the real reason: setup writes research as a
  Pi agent with Pi-only settings. AgentShell rejects those settings for Codex, Claude Code and
  Antigravity. A hand-made research definition that selects only skills works with those apps.
- A new test runs `init` once for every AgentShell `AgentType`. A future upstream app must be
  offered or refused for a named reason, not reported as unknown.

## Validation

- Full suite: 868 passed, 14 skipped (baseline 863 passed, 14 skipped). Ruff passes; all 8
  import contracts are kept.
- New tests failed first for the expected reasons: unknown harness, menu out of range, old
  research message, and bundle version 1.5.0.
- Read-only `update --dry-run` from the source tree: DinoLand and the second live factory each
  plan 5 replacements, 0 additions and 0 edited files. A real `update` also installs the changed
  worker lock unless `--no-install-role-runtime` is given.
- The cached Mycelium exporter changed only test-filter counts and two line numbers. A map from
  unchanged `main` differs from the committed map by one existing relationship block; that
  exporter difference was not adopted.
- Not done: the opt-in `tests/smoke_foreman.py` (needs installed native apps) and any live
  Antigravity launch.

[pypi]: https://pypi.org/pypi/agent-shell-py/0.6.0/json
[release]: https://github.com/ScottRBK/agent-shell/releases/tag/v0.6.0
