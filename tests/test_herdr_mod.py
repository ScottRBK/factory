"""Tests for the bundled herdr-app mod, correlation, transport, CLI exporter, and docs."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.resources import resource_root

ROOT = Path(__file__).resolve().parents[1]
MOD_ID = 'forgetful-factory'
BUNDLED_MOD = resource_root() / 'herdr' / 'mod' / MOD_ID
DOCS_MOD = ROOT / 'docs' / 'herdr-mod' / MOD_ID
MEMORY_ADR = ROOT / 'docs' / 'adrs' / 'herdr-forgetful-memory.md'
UUID_PATTERN = re.compile(
    r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', re.IGNORECASE,
)

_NODE_HARNESS = r'''
import { existsSync } from "node:fs";
import { registerHooks } from "node:module";
import { pathToFileURL } from "node:url";

const GPUI_KIT_SRC = `
  export class View {}
  function makeEl(kind) {
    const node = {
      kind,
      idValue: null,
      _children: [],
      clickHandler: null,
      mouseDownHandlers: {},
      sizeChangeHandler: null,
      loopCalls: [],
      spinMs: null,
    };
    const proxy = new Proxy(node, {
      get(target, prop) {
        if (prop === "id") {
          return (v) => { target.idValue = v; return proxy; };
        }
        if (prop === "child") {
          return (c) => {
            if (c !== null && c !== undefined && c !== false) target._children.push(c);
            return proxy;
          };
        }
        if (prop === "children") {
          return (list) => {
            for (const c of list || []) {
              if (c !== null && c !== undefined && c !== false) target._children.push(c);
            }
            return proxy;
          };
        }
        if (prop === "when") {
          return (cond, fn) => (cond ? fn(proxy) : proxy);
        }
        if (prop === "hover") {
          return (fn) => { fn(makeEl("hover")); return proxy; };
        }
        if (prop === "on_click") {
          return (fn) => { target.clickHandler = fn; return proxy; };
        }
        if (prop === "on_mouse_down") {
          return (button, fn) => { target.mouseDownHandlers[button] = fn; return proxy; };
        }
        if (prop === "on_size_change") {
          return (fn) => { target.sizeChangeHandler = fn; return proxy; };
        }
        if (prop === "loop") {
          return (property, policy) => {
            target.loopCalls.push({ property, policy });
            return proxy;
          };
        }
        if (prop === "spin") {
          return (ms) => { target.spinMs = ms; return proxy; };
        }
        if (prop in target) return target[prop];
        return () => proxy;
      },
    });
    return proxy;
  }
  export function div() { return makeEl("div"); }
  export function svg() { return makeEl("svg"); }
  export function image() { return makeEl("image"); }
`;

const GPUI_BASE_SRC = `
  import { div } from "gpui-kit";
  export function v_flex() { return div(); }
  export function h_flex() { return div(); }
`;

const HERDR_SRC = `
  const st = () => globalThis.__HERDR_TEST_STATE__;
  export function terminals() { return st().terminals; }
  export function agents() { return st().agents || []; }
  export function panes() { return st().panes || []; }
  export function spaces() { return st().spaces || []; }
  export function focused() { return st().focused || null; }
  export function props() { return st().props || {}; }
  export function settings() { return st().settings || { zoom: 1 }; }
  export function checking() { return Boolean(st().checking); }
  export function window() { return st().window ?? { visible: true, platform: "linux" }; }
  export function home() { return st().home || "/home/tester"; }
  export function theme() {
    return new Proxy({}, { get: (_t, k) => "#" + String(k) });
  }
  export function readTextFile(path, opts) {
    st().reads.push({ path, opts });
    const val = st().files[path];
    return Promise.resolve(val === undefined ? null : val);
  }
  export function exec(command, args, options) {
    st().execCalls.push({ command, args, options });
    return Promise.resolve(st().execHandler(command, args, options));
  }
  export function run(command, args) {
    st().runCalls.push({ command, args });
    return null;
  }
  export function closeOverlay(id) {
    st().closedOverlays.push(id);
    return null;
  }
`;

registerHooks({
  resolve(specifier, context, nextResolve) {
    if (specifier === "gpui-kit" || specifier === "gpui-base" || specifier === "herdr") {
      return { shortCircuit: true, url: `mock://${specifier}` };
    }
    return nextResolve(specifier, context);
  },
  load(url, context, nextLoad) {
    if (url === "mock://gpui-kit") {
      return { shortCircuit: true, format: "module", source: GPUI_KIT_SRC };
    }
    if (url === "mock://gpui-base") {
      return { shortCircuit: true, format: "module", source: GPUI_BASE_SRC };
    }
    if (url === "mock://herdr") {
      return { shortCircuit: true, format: "module", source: HERDR_SRC };
    }
    return nextLoad(url, context);
  },
});

function collectText(node, out = []) {
  if (typeof node === "string" || typeof node === "number") {
    out.push(String(node));
  } else if (node && Array.isArray(node._children)) {
    for (const c of node._children) collectText(c, out);
  }
  return out;
}

function collectIds(node, out = []) {
  if (!node || typeof node !== "object") return out;
  if (node.idValue) out.push(node.idValue);
  for (const c of node._children || []) collectIds(c, out);
  return out;
}

function assertUniqueIds(node, label) {
  const ids = collectIds(node);
  const seen = new Set();
  const dupes = [];
  for (const id of ids) {
    if (seen.has(id)) dupes.push(id);
    seen.add(id);
  }
  if (dupes.length > 0) {
    throw new Error(`Duplicate GPUI ids in ${label}: ${dupes.join(", ")}`);
  }
  return ids;
}

function findById(node, id) {
  if (!node || typeof node !== "object") return null;
  if (node.idValue === id) return node;
  for (const c of node._children || []) {
    const found = findById(c, id);
    if (found) return found;
  }
  return null;
}

const mainPath = process.argv[2];
const scenario = JSON.parse(process.env.HERDR_SCENARIO_JSON);

const storageMap = new Map(Object.entries(scenario.initialStorage || {}));
globalThis.localStorage = {
  getItem(k) { return storageMap.has(k) ? storageMap.get(k) : null; },
  setItem(k, v) { storageMap.set(k, String(v)); },
  removeItem(k) { storageMap.delete(k); },
};

const fetchCalls = [];
globalThis.fetch = async (url, options = {}) => {
  fetchCalls.push({ url: String(url), options });
  if (!scenario.httpEnabled) {
    throw new Error("HTTP disabled in scenario");
  }
  if (scenario.httpFailOnce && fetchCalls.length === 1) {
    throw new Error("Simulated loopback failure");
  }
  const responses = scenario.httpResponses || {};
  if (String(url) in responses) {
    const entry = responses[String(url)];
    if (entry.status && entry.status >= 400) {
      return { ok: false, status: entry.status, async json() { return entry.body || {}; } };
    }
    return { ok: true, status: 200, async json() { return entry; } };
  }
  return { ok: false, status: 404, async json() { return {}; } };
};

const spawnPromises = [];
let holdBarrierResolve = null;
const holdBarrier = scenario.captureLoadingState
  ? new Promise((resolve) => { holdBarrierResolve = resolve; })
  : null;

function makeCx() {
  return {
    notifyCount: 0,
    stoppedCount: 0,
    notify() { this.notifyCount += 1; },
    stop_propagation() { this.stoppedCount += 1; },
    timer: { every() {} },
    spawn(fn) {
      const p = Promise.resolve(fn(makeCx()));
      spawnPromises.push(p);
      return p;
    },
  };
}

globalThis.__HERDR_TEST_STATE__ = {
  terminals: scenario.terminals || [],
  agents: scenario.agents || [],
  panes: scenario.panes || [],
  spaces: scenario.spaces || [],
  focused: scenario.focused || null,
  props: scenario.props || {},
  settings: scenario.settings || { zoom: 1 },
  checking: Boolean(scenario.checking),
  files: scenario.files || {},
  home: scenario.home || "/home/tester",
  reads: [],
  execCalls: [],
  runCalls: [],
  closedOverlays: [],
  async execHandler(command, args, _options) {
    if (holdBarrier) await holdBarrier;
    if (command === "test" && args[0] === "-x") {
      return { code: existsSync(args[1]) ? 0 : 1, stdout: "", stderr: "" };
    }
    const key = JSON.stringify(args);
    if (scenario.execResponses && key in scenario.execResponses) {
      return scenario.execResponses[key];
    }
    const callIdx = args.indexOf("call");
    const tool = callIdx >= 0 ? args[callIdx + 1] : "";
    const argsIdx = args.indexOf("--args");
    const toolArgs = argsIdx >= 0 ? JSON.parse(args[argsIdx + 1]) : {};
    if (tool === "list_plans") {
      return { code: 0, stdout: JSON.stringify(scenario.plansResponse), stderr: "" };
    }
    if (tool === "query_tasks") {
      const pid = String(toolArgs.plan_id);
      const reply = (scenario.tasksByPlan && scenario.tasksByPlan[pid]) || {
        tasks: [],
        total_count: 0,
      };
      return { code: 0, stdout: JSON.stringify(reply), stderr: "" };
    }
    return { code: 1, stdout: "", stderr: "unexpected command: " + command };
  },
};

const mod = await import(pathToFileURL(mainPath).href);
if (scenario.unitTestOnly) {
  const out = {};
  if (scenario.testPickTransport) {
    out.transports = scenario.testPickTransport.map((item) => ({
      rest: item.config.server ? mod.restBase(item.config.server) : null,
      picked: mod.pickTransport(item.config, item.machine, item.forceCli),
    }));
  }
  if (scenario.testTickActions) {
    out.ticks = scenario.testTickActions.map((item) => mod.tickAction(item.now, item.state));
  }
  if (scenario.testCorrelate) {
    const c = scenario.testCorrelate;
    const workspaces = mod.discoverWorkspaces(c.terminals, c.spaces || [], null);
    const fleet = workspaces[0]?.fleet || [];
    const sessMap = new Map(Object.entries(c.sessions || {}));
    const board = mod.buildBoard({
      plans: c.plans,
      tasksByPlan: c.tasksByPlan,
      fleet,
      sessions: sessMap,
      machine: c.machine || null,
      showAll: Boolean(c.showAll),
      wide: c.wide !== false,
    });
    out.planAgents = Object.fromEntries(
      board.plans.map((pm) => [
        String(pm.plan.id),
        pm.agents.map((a) => ({
          address: a.address,
          level: a.level,
          source: a.source,
          taskId: a.taskId,
        })),
      ]),
    );
    out.stripAgents = board.stripAgents.map((a) => a.address);
    out.openPlanId = board.openPlanId;
  }
  console.log(JSON.stringify(out));
  process.exit(0);
}

const ViewClass = mod.default;
const view = new ViewClass();
const cx = makeCx();
view.init({}, cx);

let loadingIds = [];
let loadingText = [];
if (holdBarrierResolve) {
  const loadingTree = view.render(cx);
  loadingIds = assertUniqueIds(loadingTree, "loadingTree");
  loadingText = collectText(loadingTree);
  holdBarrierResolve();
}

await Promise.allSettled(spawnPromises);
spawnPromises.length = 0;

if (scenario.viewportWidth) {
  const initialTree = view.render(cx);
  if (initialTree.sizeChangeHandler) {
    initialTree.sizeChangeHandler({ width: scenario.viewportWidth, height: 580 }, makeCx());
  }
}

const tree1 = view.render(cx);
const ids1 = assertUniqueIds(tree1, "tree1");
const text1 = collectText(tree1);

const mouseDownStops = {};
for (const checkId of ["filter-toggle", "refresh-btn", "body"]) {
  const el = findById(tree1, checkId);
  if (el && el.mouseDownHandlers?.left) {
    const mCx = makeCx();
    el.mouseDownHandlers.left({}, mCx);
    mouseDownStops[checkId] = mCx.stoppedCount;
  }
}

const results = {
  loadingIds,
  loadingText,
  renderedIds: ids1,
  workspaceText: text1,
  execCalls: globalThis.__HERDR_TEST_STATE__.execCalls,
  fetchCalls,
  reads: globalThis.__HERDR_TEST_STATE__.reads,
  mouseDownStops,
  clickedOpen: [],
  closedOverlays: [],
  switchedWorkspaceText: null,
  switchedExecCalls: [],
  toggledAllText: null,
  toggledAllExecDelta: 0,
  lazyClosedPlanText: null,
  lazyClosedExecDelta: 0,
  manualRefreshFetchDelta: 0,
  storedKeys: [...storageMap.keys()],
};

for (const termId of scenario.clickTerminals || []) {
  const btn = findById(tree1, termId);
  if (!btn || !btn.clickHandler) {
    throw new Error("Missing clickable element for " + termId);
  }
  btn.clickHandler({ stop_propagation() {} }, makeCx());
}
results.clickedOpen = [...globalThis.__HERDR_TEST_STATE__.runCalls];
results.closedOverlays = [...globalThis.__HERDR_TEST_STATE__.closedOverlays];

if (scenario.clickDoneTogglePlanId) {
  const doneBtn = findById(tree1, `done-toggle-${scenario.clickDoneTogglePlanId}`);
  if (!doneBtn || !doneBtn.clickHandler) {
    throw new Error("Missing done-toggle for plan " + scenario.clickDoneTogglePlanId);
  }
  doneBtn.clickHandler({ stop_propagation() {} }, makeCx());
  const expandedTree = view.render(cx);
  assertUniqueIds(expandedTree, "expandedDoneTree");
  results.expandedDoneText = collectText(expandedTree);
}

if (scenario.clickToggleAll) {
  const beforeExec = globalThis.__HERDR_TEST_STATE__.execCalls.length;
  const toggleBtn = findById(tree1, "filter-toggle");
  if (!toggleBtn || !toggleBtn.clickHandler) {
    throw new Error("Missing filter-toggle button");
  }
  toggleBtn.clickHandler({ stop_propagation() {} }, makeCx());
  await Promise.allSettled(spawnPromises);
  spawnPromises.length = 0;
  const allTree = view.render(cx);
  assertUniqueIds(allTree, "allTree");
  results.toggledAllText = collectText(allTree);
  results.toggledAllExecDelta = globalThis.__HERDR_TEST_STATE__.execCalls.length - beforeExec;

  if (scenario.clickClosedPlanId) {
    const beforeLazy = globalThis.__HERDR_TEST_STATE__.execCalls.length + fetchCalls.length;
    const row = findById(allTree, `plan-row-${scenario.clickClosedPlanId}`);
    if (!row || !row.clickHandler) {
      throw new Error("Missing closed plan row " + scenario.clickClosedPlanId);
    }
    row.clickHandler({ stop_propagation() {} }, makeCx());
    await Promise.allSettled(spawnPromises);
    spawnPromises.length = 0;
    const closedTree = view.render(cx);
    assertUniqueIds(closedTree, "closedTree");
    results.lazyClosedPlanText = collectText(closedTree);
    results.lazyClosedExecDelta =
      globalThis.__HERDR_TEST_STATE__.execCalls.length + fetchCalls.length - beforeLazy;
  }
}

if (scenario.clickManualRefresh) {
  const beforeFetch = fetchCalls.length;
  const refreshBtn = findById(tree1, "refresh-btn");
  refreshBtn.clickHandler({ stop_propagation() {} }, makeCx());
  await Promise.allSettled(spawnPromises);
  spawnPromises.length = 0;
  const refreshedTree = view.render(cx);
  assertUniqueIds(refreshedTree, "refreshedTree");
  results.manualRefreshFetchDelta = fetchCalls.length - beforeFetch;
}

if (scenario.clickSwitchId) {
  const beforeCount = globalThis.__HERDR_TEST_STATE__.execCalls.length;
  const switchBtn = findById(tree1, scenario.clickSwitchId);
  if (!switchBtn || !switchBtn.clickHandler) {
    throw new Error("Missing workspace switcher " + scenario.clickSwitchId);
  }
  switchBtn.clickHandler({ stop_propagation() {} }, makeCx());
  await Promise.allSettled(spawnPromises);
  spawnPromises.length = 0;
  const tree2 = view.render(cx);
  assertUniqueIds(tree2, "switchedTree");
  results.switchedWorkspaceText = collectText(tree2);
  results.switchedExecCalls = globalThis.__HERDR_TEST_STATE__.execCalls.slice(beforeCount);
}

console.log(JSON.stringify(results));
'''


def _run_node_scenario(main_js: Path, scenario: dict) -> dict:
    node = shutil.which('node')
    if not node:
        raise unittest.SkipTest('node is required for JS behavior tests')
    with tempfile.NamedTemporaryFile('w', suffix='.mjs', delete=False, encoding='utf-8') as f:
        f.write(_NODE_HARNESS)
        harness_path = Path(f.name)
    try:
        env = dict(os.environ, HERDR_SCENARIO_JSON=json.dumps(scenario))
        result = subprocess.run(
            [node, str(harness_path), str(main_js)],
            env=env, capture_output=True, text=True, timeout=20,
        )
        if result.returncode != 0:
            raise AssertionError(
                f'Node harness failed ({result.returncode}):\n{result.stdout}\n{result.stderr}'
            )
        return json.loads(result.stdout)
    finally:
        harness_path.unlink(missing_ok=True)


def _assert_max_columns(testcase: unittest.TestCase, path: Path, limit: int = 100) -> None:
    lines = path.read_text(encoding='utf-8').splitlines()
    too_long = [(idx, len(line), line) for idx, line in enumerate(lines, 1) if len(line) > limit]
    testcase.assertEqual(too_long, [], f'{path} has lines > {limit} chars: {too_long}')


class HerdrModAssetTests(unittest.TestCase):
    def test_bundled_and_documented_assets_exist_and_match_byte_for_byte(self):
        # Arrange
        expected_files = ('mod.json', 'main.js')

        # Act & Assert
        self.assertEqual(
            sorted(p.name for p in BUNDLED_MOD.iterdir()), ['main.js', 'mod.json'],
        )
        _assert_max_columns(self, BUNDLED_MOD / 'main.js', 100)
        has_docs = (ROOT / 'docs').is_dir()
        if has_docs:
            self.assertEqual(
                sorted(p.name for p in DOCS_MOD.iterdir()),
                ['RECIPE.md', 'main.js', 'mod.json'],
            )
        for filename in expected_files:
            bundled_file = BUNDLED_MOD / filename
            self.assertTrue(bundled_file.is_file(), f'Missing bundled {bundled_file}')
            if has_docs:
                docs_file = DOCS_MOD / filename
                self.assertTrue(docs_file.is_file(), f'Missing docs copy {docs_file}')
                self.assertEqual(bundled_file.read_bytes(), docs_file.read_bytes())

        if has_docs:
            recipe = DOCS_MOD / 'RECIPE.md'
            self.assertTrue(recipe.is_file(), f'Missing recipe {recipe}')
            _assert_max_columns(self, recipe, 100)
            self.assertIn('herdr-mod --export', recipe.read_text(encoding='utf-8'))

            self.assertTrue(MEMORY_ADR.is_file(), f'Missing ADR {MEMORY_ADR}')
            _assert_max_columns(self, MEMORY_ADR, 100)

    def test_mod_json_manifest_schema_is_valid(self):
        # Arrange
        manifest_path = BUNDLED_MOD / 'mod.json'

        # Act
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))

        # Assert
        self.assertEqual(manifest['id'], MOD_ID)
        self.assertEqual(manifest['name'], 'Forgetful Plans & Fleet')
        self.assertEqual(manifest['version'], '0.2.0')
        self.assertEqual(manifest['main'], 'main.js')
        self.assertEqual(manifest['overlay']['width'], 820)
        self.assertEqual(manifest['overlay']['height'], 580)
        self.assertTrue(isinstance(manifest.get('description'), str) and manifest['description'])
        self.assertEqual(manifest.get('place'), 'none')
        palette_cmds = [(item['command'], item['args']) for item in manifest['palette']]
        self.assertEqual(
            palette_cmds,
            [
                ('mod.open', {'name': MOD_ID}),
                ('pane.split', {'direction': 'right', 'mod': MOD_ID}),
                ('tab.new', {'name': 'Plans', 'mod': MOD_ID}),
            ],
        )

    def test_real_herdr_app_check_passes_when_installed(self):
        # Arrange: copy mod to a temp folder so `herdr-app check` never writes
        # auto-generated `gpui-kit.d.ts` / `jsconfig.json` into package resources!
        herdr_app = shutil.which('herdr-app')
        if not herdr_app:
            self.skipTest('herdr-app binary not installed')

        # Act
        with tempfile.TemporaryDirectory() as scratch:
            scratch_root = Path(scratch)
            mod_copy = scratch_root / MOD_ID
            shutil.copytree(BUNDLED_MOD, mod_copy)
            xdg = scratch_root / 'xdg'
            xdg.mkdir()
            env = dict(
                os.environ,
                HERDR_APP_HOME=str(scratch_root / 'home'),
                XDG_CONFIG_HOME=str(xdg / 'config'),
                XDG_DATA_HOME=str(xdg / 'data'),
                XDG_STATE_HOME=str(xdg / 'state'),
                XDG_CACHE_HOME=str(xdg / 'cache'),
            )
            result = subprocess.run(
                [herdr_app, 'check', str(mod_copy)],
                env=env, capture_output=True, text=True, timeout=20,
            )

        # Assert
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('check passed', result.stdout)
        self.assertEqual(
            sorted(p.name for p in BUNDLED_MOD.iterdir()), ['main.js', 'mod.json'],
        )


class HerdrModBehaviorTests(unittest.TestCase):
    def test_local_workspace_queries_plans_tasks_correlates_fleet_and_clicks_open(self):
        # Arrange: local Factory workspace with Foreman -> Feature Owner -> Research/Impl/Review.
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / 'alpha-ws'
            local_bin = ws / '.factory/runtime/forgetful/bin'
            local_bin.mkdir(parents=True)
            exe = local_bin / 'forgetful'
            exe.write_text('#!/bin/sh\n', encoding='utf-8')
            exe.chmod(0o755)
            db = ws / '.factory/data/forgetful.db'
            toml = (
                'watcher_label = ["factory"]\n'
                'foreman_agent_file = "agents/foreman/agent.json"\n'
                'execution_enabled = true\n\n'
                '[forgetful]\n'
                'method = "cli"\n'
                'instance = "local"\n'
                'executable = "forgetful"\n'
                f'database = "{db}"\n'
                'project_id = 7\n'
            )
            fo_uuid = 'ed9fbe39-59b7-48d7-b9e8-b51e2af608a0'
            stale_uuid = '01a2551a-ae9d-77b2-a723-1dc8e2d3c523'
            scenario = {
                'captureLoadingState': True,
                'props': {'overlay': 'ov-1'},
                'terminals': [
                    {
                        'address': 't1',
                        'name': 'foreman',
                        'state': 'live',
                        'status': 'idle',
                        'parent': None,
                        'labels': {'factory.workspace': str(ws), 'factory.role': 'foreman'},
                    },
                    {
                        'address': 't2',
                        'name': 'fo-42',
                        'state': 'live',
                        'status': 'working',
                        'created_ms': 1000,
                        'parent': 't1',
                        'labels': {'factory.role': 'feature-owner'},
                    },
                    {
                        'address': 't3',
                        'name': 'research-42',
                        'state': 'live',
                        'status': 'done',
                        'parent': 't2',
                        'labels': {'factory.role': 'research'},
                    },
                    {
                        'address': 't4',
                        'name': 'impl-42',
                        'state': 'live',
                        'status': 'blocked',
                        'parent': 't2',
                        'cwd': f'{ws}/repo/.factory/worktrees/org-repo-42',
                        'labels': {'factory.role': 'implementation'},
                    },
                    {
                        'address': 't5',
                        'name': 'review-42',
                        'state': 'live',
                        'status': 'error',
                        'parent': 't2',
                        'labels': {'factory.role': 'review'},
                    },
                ],
                'panes': [{'pane': 'p1', 'terminal': 't1'}],
                'agents': [{'address': 't1', 'pane': 'p1'}, {'address': 't2'}],
                'files': {
                    f'{ws}/.factory/factory.toml': toml,
                    f'{ws}/.factory/runtime/herdr/sessions/{fo_uuid}.json': json.dumps({
                        'agent_session_id': fo_uuid,
                        'hc_terminal_id': 't2',
                        'hc_created_ms': 1000,
                    }),
                },
                'plansResponse': {
                    'plans': [
                        {
                            'id': 101,
                            'title': 'Issue #42 Herdr adapter',
                            'project_id': 7,
                            'status': 'active',
                            'external_ref': 'github:org/repo#42',
                            'task_count': 4,
                        },
                        {
                            'id': 102,
                            'title': 'Old completed plan',
                            'project_id': 7,
                            'status': 'completed',
                            'external_ref': 'github:org/repo#41',
                            'task_count': 2,
                        },
                    ],
                    'total_count': 2,
                },
                'tasksByPlan': {
                    '101': {
                        'tasks': [
                            {'id': 1, 'title': 'Spec', 'state': 'done',
                             'assigned_agent': stale_uuid,
                             'criteria_met': 2, 'criteria_total': 2, 'blocked': False},
                            {'id': 2, 'title': 'Own', 'state': 'doing',
                             'assigned_agent': fo_uuid,
                             'criteria_met': 0, 'criteria_total': 2, 'blocked': False},
                            {'id': 3, 'title': 'Impl', 'state': 'in_progress',
                             'criteria_met': 1, 'criteria_total': 3, 'blocked': False},
                            {'id': 4, 'title': 'Review', 'state': 'todo',
                             'criteria_met': 0, 'criteria_total': 1, 'blocked': True},
                        ],
                        'total_count': 4,
                    },
                    '102': {
                        'tasks': [
                            {'id': 9, 'title': 'Closed work', 'state': 'done',
                             'criteria_met': 1, 'criteria_total': 1, 'blocked': False},
                        ],
                        'total_count': 1,
                    },
                },
                'clickTerminals': ['term-t1', 'term-t2', 'term-t4'],
                'clickDoneTogglePlanId': 101,
                'clickToggleAll': True,
                'clickClosedPlanId': 102,
            }

            # Act
            out = _run_node_scenario(BUNDLED_MOD / 'main.js', scenario)

        # Assert: loading state renders spinner + skeleton cards before data arrives.
        self.assertIn('skeleton-spinner', out['loadingIds'])
        self.assertIn('skeleton-card-0', out['loadingIds'])
        self.assertTrue(any('Loading' in item for item in out['loadingText']))

        # Assert: mouse-down stops propagation on controls and body (prevents window-drag hijack).
        self.assertEqual(out['mouseDownStops']['filter-toggle'], 1)
        self.assertEqual(out['mouseDownStops']['refresh-btn'], 1)
        self.assertEqual(out['mouseDownStops']['body'], 1)

        # Assert: safe argv array construction (never sh -c, uses bundled forgetful binary).
        env_calls = [c for c in out['execCalls'] if c['command'] == 'env']
        self.assertEqual(len(env_calls), 3)  # list_plans + open plan 101 + lazy closed plan 102
        list_call = env_calls[0]
        self.assertNotIn('sh', list_call['command'])
        self.assertIn('-u', list_call['args'])
        self.assertIn('FORGETFUL_TOKEN', list_call['args'])
        self.assertIn(f'SQLITE_PATH={db}', list_call['args'])
        self.assertIn(f'XDG_CONFIG_HOME={ws}/.factory/cli-config', list_call['args'])
        self.assertIn(str(exe), list_call['args'])
        self.assertIn('call', list_call['args'])
        self.assertIn('list_plans', list_call['args'])
        self.assertIn('--local', list_call['args'])
        self.assertIn('--json', list_call['args'])
        self.assertEqual(list_call['options']['cwd'], f'{ws}/.factory')

        task_call = env_calls[1]
        self.assertIn('query_tasks', task_call['args'])
        self.assertIn('{"plan_id":101}', task_call['args'])

        rendered = ' | '.join(out['workspaceText'])
        self.assertIn('Issue #42 Herdr adapter', rendered)
        self.assertNotIn('Old completed plan', rendered)
        self.assertIn('active', rendered)
        self.assertIn('1/4 tasks', rendered)
        self.assertIn('2 active', rendered)
        self.assertIn('queued', rendered)
        self.assertIn('Criteria 3/8', rendered)
        self.assertIn('foreman', rendered)
        self.assertIn('fo-42', rendered)
        self.assertIn('research-42', rendered)
        self.assertIn('impl-42', rendered)
        self.assertIn('review-42', rendered)
        self.assertIn('Needs you', rendered)
        self.assertIn('Error', rendered)

        # Assert: ZERO raw UUIDs appear anywhere in rendered text (initial or expanded Done).
        self.assertIsNone(UUID_PATTERN.search(rendered))
        expanded_done = ' | '.join(out['expandedDoneText'])
        self.assertIn('Spec', expanded_done)
        self.assertIsNone(UUID_PATTERN.search(expanded_done))

        # Assert: toggling Open -> All is client-side (0 extra execs); closed plan lazy-loads.
        self.assertEqual(out['toggledAllExecDelta'], 0)
        self.assertIn('Old completed plan', ' | '.join(out['toggledAllText']))
        self.assertEqual(out['lazyClosedExecDelta'], 1)
        self.assertIn('Closed work', ' | '.join(out['lazyClosedPlanText']))

        # Assert: click-to-open routes pane vs agent vs peek cleanly.
        self.assertEqual(
            out['clickedOpen'][0], {'command': 'pane.focus', 'args': {'terminal': 't1'}},
        )
        self.assertEqual(
            out['clickedOpen'][1], {'command': 'agent.focus', 'args': {'terminal': 't2'}},
        )
        self.assertEqual(
            out['clickedOpen'][2], {'command': 'terminal.peek', 'args': {'terminal': 't4'}},
        )

    def test_loopback_http_fast_path_fallback_to_cli_and_manual_retry(self):
        # Arrange: loopback server workspace uses /api/v1 REST; first test succeeds via HTTP
        ws = '/work/loopback-ws'
        toml = (
            '[forgetful]\n'
            'method = "cli"\n'
            'instance = "server"\n'
            'executable = "forgetful"\n'
            'server = "http://localhost:8022/mcp/"\n'
            'project_id = 2\n'
        )
        terminals = [{
            'address': 't15',
            'name': 'foreman',
            'state': 'live',
            'status': 'idle',
            'labels': {'factory.workspace': ws, 'factory.role': 'foreman'},
        }]
        http_responses = {
            'http://localhost:8022/api/v1/plans?project_id=2': {
                'plans': [
                    {'id': 39, 'title': 'Fast HTTP Plan', 'project_id': 2, 'status': 'active',
                     'external_ref': 'github:org/repo#98', 'task_count': 1},
                ],
            },
            'http://localhost:8022/api/v1/tasks?plan_id=39': {
                'tasks': [
                    {'id': 500, 'title': 'HTTP Task', 'state': 'doing', 'blocked': False},
                ],
            },
        }

        # Act 1: pure HTTP success -> 0 CLI exec calls, no Authorization header
        http_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'httpEnabled': True,
                'httpResponses': http_responses,
                'terminals': terminals,
                'files': {f'{ws}/.factory/factory.toml': toml},
            },
        )

        # Assert 1
        self.assertEqual(http_out['execCalls'], [])
        self.assertEqual(len(http_out['fetchCalls']), 2)
        for call in http_out['fetchCalls']:
            self.assertNotIn('Authorization', call['options'].get('headers', {}))
        self.assertIn('Fast HTTP Plan', ' | '.join(http_out['workspaceText']))
        self.assertIn('HTTP Task', ' | '.join(http_out['workspaceText']))

        # Act 2: HTTP fails on initial load -> falls back to CLI; manual Refresh retries HTTP!
        fallback_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'httpEnabled': True,
                'httpFailOnce': True,
                'httpResponses': http_responses,
                'terminals': terminals,
                'files': {f'{ws}/.factory/factory.toml': toml},
                'plansResponse': {
                    'plans': [
                        {'id': 39, 'title': 'CLI Fallback Plan', 'project_id': 2,
                         'status': 'active', 'task_count': 0},
                    ],
                },
                'tasksByPlan': {'39': {'tasks': []}},
                'clickManualRefresh': True,
            },
        )

        # Assert 2
        cli_calls = [c for c in fallback_out['execCalls'] if c['command'] == 'env']
        self.assertEqual(len(cli_calls), 2)
        self.assertIn('CLI Fallback Plan', ' | '.join(fallback_out['workspaceText']))
        self.assertEqual(fallback_out['manualRefreshFetchDelta'], 2)

    def test_live_dark_business_correlation_and_edge_cases(self):
        # Arrange: exact live dark-business structure + negative edge cases
        ws = '/home/scott/development/ai/dark-business'
        u_t16 = 'ed9fbe39-59b7-48d7-b9e8-b51e2af608a0'
        u_t1m = 'f5b4ef6a-f3a7-4c1f-b5b4-5df6ca49d01a'
        u_recycled = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee'
        out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'unitTestOnly': True,
                'testPickTransport': [
                    {'config': {'instance': 'server', 'server': 'http://127.0.0.1:8022/mcp'},
                     'machine': None, 'forceCli': False},
                    {'config': {'instance': 'server', 'server': 'http://[::1]:8080/mcp/'},
                     'machine': None, 'forceCli': False},
                    {'config': {'instance': 'server', 'server': 'http://localhost:8022'},
                     'machine': 'vps', 'forceCli': False},
                    {'config': {'instance': 'server', 'server': 'https://remote.example.com/mcp'},
                     'machine': None, 'forceCli': False},
                ],
                'testTickActions': [
                    {'now': 50000, 'state': {'hidden': True, 'loading': False}},
                    {'now': 50000, 'state': {'hidden': False, 'loading': True,
                                             'loadStartedAt': 25000}},
                    {'now': 50000, 'state': {'hidden': False, 'loading': False,
                                             'lastFetchAt': 44000, 'transport': 'http'}},
                    {'now': 50000, 'state': {'hidden': False, 'loading': False,
                                             'lastFetchAt': 44000, 'transport': 'cli'}},
                ],
                'testCorrelate': {
                    'terminals': [
                        {
                            'address': 't15',
                            'name': 'factory-foreman',
                            'state': 'live',
                            'status': {'app': 'antigravity', 'state': 'idle'},
                            'parent': None,
                            'labels': {'factory.workspace': ws, 'factory.role': 'foreman'},
                        },
                        {
                            'address': 't16',
                            'name': 'owner-orch-95',
                            'state': 'live',
                            'created_ms': 100,
                            'status': {'app': 'claude', 'state': 'working'},
                            'title': 'Dark-Orchestrator PR #100 review fixes',
                            'parent': 't15',
                            'cwd': f'{ws}/.factory/agents/foreman',
                        },
                        {
                            'address': 't1m',
                            'name': 'qa-orch-95-local',
                            'state': 'live',
                            'created_ms': 200,
                            'status': {'app': 'codex', 'state': 'idle'},
                            'parent': 't16',
                            'cwd': (f'{ws}/dark-orchestrator/.factory/worktrees/'
                                    'scottrbk-dark-orchestrator-95'),
                        },
                        {
                            'address': 't18',
                            'name': 'owner-leads-68',
                            'state': 'live',
                            'created_ms': 300,
                            'status': {'app': 'claude', 'state': 'working'},
                            'parent': 't15',
                            'cwd': f'{ws}/.factory/agents/foreman',
                        },
                        {
                            'address': 't1n',
                            'name': 'impl-458-transport',
                            'state': 'live',
                            'created_ms': 400,
                            'status': {'app': 'pi', 'state': 'working'},
                            'parent': 't18',
                            'cwd': f'{ws}/dark-leads/.factory/worktrees/scottrbk-dark-leads-68',
                        },
                        {
                            'address': 't1q',
                            'name': 'review-leads',
                            'state': 'live',
                            'created_ms': 500,
                            'status': {'app': 'claude', 'state': 'working'},
                            'parent': 't18',
                            'cwd': f'{ws}/dark-leads/.factory/worktrees/scottrbk-dark-leads-68',
                        },
                        {
                            'address': 't99',
                            'name': 'unlinked-helper',
                            'state': 'live',
                            'created_ms': 999,
                            'status': 'idle',
                            'title': 'PR #100 unrelated',
                            'parent': 't15',
                        },
                    ],
                    'sessions': {
                        u_t16: {'terminal': 't16', 'createdMs': 100},
                        u_t1m: {'terminal': 't1m', 'createdMs': 200},
                        u_recycled: {'terminal': 't99', 'createdMs': 111},  # mismatched created_ms!
                    },
                    'plans': [
                        {'id': 100, 'title': 'Unrelated Plan 100', 'project_id': 2,
                         'status': 'active', 'external_ref': 'github:scottrbk/other#100'},
                        {'id': 37, 'title': 'Sample-site variants', 'project_id': 2,
                         'status': 'active',
                         'external_ref': 'github:scottrbk/dark-orchestrator#95'},
                        {'id': 36, 'title': 'Cut web-search dependency', 'project_id': 2,
                         'status': 'active', 'external_ref': 'github:scottrbk/dark-leads#68'},
                    ],
                    'tasksByPlan': {
                        '100': [{'id': 100, 'title': 'T100', 'state': 'doing',
                                 'assigned_agent': u_recycled}],
                        '37': [
                            {'id': 434, 'title': 'Feature ownership', 'state': 'doing',
                             'assigned_agent': u_t16},
                            {'id': 447, 'title': 'Verify #95', 'state': 'doing',
                             'assigned_agent': u_t1m},
                        ],
                        '36': [
                            {'id': 458, 'title': 'Fix PublicTransport', 'state': 'doing',
                             'assigned_agent': None},
                        ],
                    },
                },
            },
        )

        # Assert: transport & REST URL normalization
        self.assertEqual(
            out['transports'],
            [
                {'rest': 'http://127.0.0.1:8022', 'picked': 'http'},
                {'rest': 'http://[::1]:8080', 'picked': 'http'},
                {'rest': 'http://localhost:8022', 'picked': 'cli'},
                {'rest': 'https://remote.example.com', 'picked': 'cli'},
            ],
        )
        # Assert: tick actions (hidden -> skip, >20s -> abandon, http -> refresh, cli -> repaint)
        self.assertEqual(out['ticks'], ['skip', 'abandon', 'refresh', 'repaint'])

        # Assert: live dark-business correlation
        self.assertEqual(
            [a['address'] for a in out['planAgents']['37']], ['t16', 't1m'],
        )
        self.assertEqual(
            [(a['address'], a['level'], a['taskId']) for a in out['planAgents']['36']],
            [('t18', 'sure', None), ('t1n', 'sure', 458), ('t1q', 'sure', None)],
        )
        # Recycled created_ms mismatch and "PR #100" title never link t99 to Plan 100!
        self.assertEqual(out['planAgents']['100'], [])
        self.assertEqual(out['stripAgents'], ['t15', 't99'])

    def test_stress_widths_cache_validation_and_ambiguous_correlation(self):
        # Arrange: malformed cache + 20 plans + 30 tasks + 200-char titles + ambiguous owner/slug
        ws = '/work/stress-ws'
        toml = (
            '[forgetful]\ninstance = "local"\n'
            f'database = "{ws}/.factory/data/f.db"\nproject_id = 3\n'
        )
        long_title = 'X' * 210
        long_agent = 'agent-' + ('y' * 40)
        plans = [
            {
                'id': idx,
                'title': f'Plan {idx} {long_title}',
                'project_id': 3,
                'status': 'active' if idx <= 5 else 'completed',
                # Plans 1 and 2 intentionally share the same slug -> must drop ambiguous slug!
                'external_ref': (
                    'github:org/repo#999' if idx in (1, 2) else f'github:org/repo#{100 + idx}'
                ),
                'task_count': 30,
            }
            for idx in range(1, 21)
        ]
        tasks_3 = [
            {
                'id': 300 + t_idx,
                'title': f'Task {t_idx} {long_title}',
                'state': 'doing' if t_idx < 3 else ('done' if t_idx < 10 else 'todo'),
                'blocked': t_idx >= 12,
                'criteria_met': 1,
                'criteria_total': 2,
            }
            for t_idx in range(30)
        ]
        terminals = [
            {
                'address': 'vps/t1',
                'name': 'foreman',
                'state': 'live',
                'status': 'idle',
                'parent': None,
                'labels': {'factory.workspace': ws, 'factory.role': 'foreman'},
            },
            # Owner with two children in DIFFERENT plans (3 and 4) -> must NOT get Up link!
            {
                'address': 'vps/t2',
                'name': 'split-owner',
                'state': 'live',
                'status': 'working',
                'parent': 'vps/t1',
            },
            {
                'address': 'vps/t3',
                'name': long_agent,
                'state': 'live',
                'status': 'working',
                'parent': 'vps/t2',
                'cwd': f'{ws}/repo/.factory/worktrees/org-repo-103',
            },
            {
                'address': 'vps/t4',
                'name': 'kid-plan-4',
                'state': 'live',
                'status': 'idle',
                'parent': 'vps/t2',
                'cwd': f'{ws}/repo/.factory/worktrees/org-repo-104',
            },
            # Worker in duplicate-slug worktree (org-repo-999) -> must NOT link!
            {
                'address': 'vps/t5',
                'name': 'ambiguous-slug-worker',
                'state': 'live',
                'status': 'idle',
                'parent': 'vps/t1',
                'cwd': f'{ws}/repo/.factory/worktrees/org-repo-999',
            },
        ]

        for width in (300, 620, 820):
            with self.subTest(width=width):
                out = _run_node_scenario(
                    BUNDLED_MOD / 'main.js',
                    {
                        'viewportWidth': width,
                        'initialStorage': {
                            f'forgetful.board.v2:vps|{ws}': '{bad-json',
                        },
                        'terminals': terminals,
                        'files': {f'{ws}/.factory/factory.toml': toml},
                        'plansResponse': {'plans': plans, 'total_count': 20},
                        'tasksByPlan': {'3': {'tasks': tasks_3, 'total_count': 30}},
                    },
                )
                rendered = ' | '.join(out['workspaceText'])
                self.assertIsNone(UUID_PATTERN.search(rendered))
                self.assertIn('+ 17 more', rendered)

        # Verify ambiguous owner & duplicate slug land in stripAgents while remote kid links!
        corr = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'unitTestOnly': True,
                'testCorrelate': {
                    'machine': 'vps',
                    'terminals': terminals,
                    'plans': plans,
                    'tasksByPlan': {'3': tasks_3},
                },
            },
        )
        self.assertEqual([a['address'] for a in corr['planAgents']['3']], ['vps/t3'])
        self.assertEqual([a['address'] for a in corr['planAgents']['4']], ['vps/t4'])
        self.assertIn('vps/t2', corr['stripAgents'])
        self.assertIn('vps/t5', corr['stripAgents'])

    def test_header_dock_right_open_tab_and_float_window_actions(self):
        # Arrange: workspace fixture shared across overlay -> dock/tab and docked -> float roundtrip
        ws = '/work/dock-ws'
        files = {
            f'{ws}/.factory/factory.toml': (
                f'[forgetful]\ninstance = "local"\ndatabase = "{ws}/.factory/data/f.db"\n'
            ),
        }
        terminals = [{
            'address': 't1',
            'name': 'foreman',
            'state': 'live',
            'status': 'idle',
            'labels': {'factory.workspace': ws, 'factory.role': 'foreman'},
        }]

        # Act 1: floating overlay clicks dock-right-btn and open-tab-btn
        overlay_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'props': {'overlay': 'ov-float'},
                'terminals': terminals,
                'spaces': [{'id': 'sp1', 'active': True, 'tabs': [{'id': 'tb1', 'active': True}]}],
                'panes': [{'pane': 'p-foreman', 'tab': 'tb1', 'terminal': 't1', 'focused': True}],
                'focused': {'space': 'sp1', 'tab': 'tb1', 'pane': 'p-foreman', 'terminal': 't1'},
                'files': files,
                'plansResponse': {'plans': [], 'total_count': 0},
                'clickTerminals': ['dock-right-btn', 'open-tab-btn'],
            },
        )
        self.assertEqual(
            overlay_out['clickedOpen'],
            [
                {'command': 'pane.split',
                 'args': {'direction': 'right', 'pane': 'p-foreman', 'mod': MOD_ID}},
                {'command': 'tab.new', 'args': {'name': 'Plans', 'mod': MOD_ID}},
            ],
        )
        self.assertEqual(overlay_out['closedOverlays'], ['ov-float', 'ov-float'])

        # Act 2: deduplicate when already docked in split pane and when Plans tab already exists
        dedup_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'props': {'overlay': 'ov-dup'},
                'terminals': terminals,
                'spaces': [{
                    'id': 'sp1',
                    'active': True,
                    'tabs': [
                        {'id': 'tb1', 'active': True},
                        {'id': 'tb-plans', 'active': False},
                    ],
                }],
                'panes': [
                    {'pane': 'p-foreman', 'tab': 'tb1', 'terminal': 't1', 'focused': True},
                    {'pane': 'p-mod-split', 'tab': 'tb1', 'terminal': None, 'mod': MOD_ID},
                    {'pane': 'p-mod-tab', 'tab': 'tb-plans', 'terminal': None, 'mod': MOD_ID},
                ],
                'focused': {'space': 'sp1', 'tab': 'tb1', 'pane': None, 'terminal': 't1'},
                'files': files,
                'plansResponse': {'plans': [], 'total_count': 0},
                'clickTerminals': ['dock-right-btn', 'open-tab-btn'],
            },
        )
        self.assertEqual(
            dedup_out['clickedOpen'],
            [
                {'command': 'pane.focus', 'args': {'pane': 'p-mod-split'}},
                {'command': 'tab.select', 'args': {'id': 'tb-plans'}},
            ],
        )

        # Act 3: docked split pane clicks float-window-btn -> closes split pane and opens overlay
        docked_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'props': {},
                'terminals': terminals,
                'spaces': [{'id': 'sp1', 'active': True, 'tabs': [{'id': 'tb1', 'active': True}]}],
                'panes': [
                    {'pane': 'p-foreman', 'tab': 'tb1', 'terminal': 't1', 'focused': False},
                    {'pane': 'p-mod', 'tab': 'tb1', 'terminal': None, 'mod': MOD_ID,
                     'focused': True},
                ],
                'focused': {'space': 'sp1', 'tab': 'tb1', 'pane': 'p-mod', 'terminal': None},
                'files': files,
                'plansResponse': {'plans': [], 'total_count': 0},
                'clickTerminals': ['float-window-btn'],
            },
        )
        self.assertEqual(
            docked_out['clickedOpen'],
            [
                {'command': 'pane.close', 'args': {'pane': 'p-mod'}},
                {'command': 'mod.open', 'args': {'name': MOD_ID}},
            ],
        )

    def test_server_mode_and_multi_workspace_switching_without_leaking_stale_plans(self):
        # Arrange: two active workspaces; switch from ws1 to server-configured ws2.
        ws1 = '/work/factory-one'
        ws2 = '/work/factory-two'
        toml1 = (
            '[forgetful]\n'
            'method = "cli"\n'
            'instance = "local"\n'
            'executable = "forgetful"\n'
            f'database = "{ws1}/.factory/data/forgetful.db"\n'
            'project_id = 1\n'
        )
        toml2 = (
            '[forgetful]\n'
            'method = "cli"\n'
            'instance = "server"\n'
            'executable = "forgetful"\n'
            'server = "https://forgetful.example.com/mcp"\n'
            'project_id = 9\n'
        )
        scenario = {
            'viewportWidth': 340,  # also exercises narrow accordion layout!
            'terminals': [
                {
                    'address': 't1',
                    'name': 'foreman-one',
                    'state': 'live',
                    'status': 'idle',
                    'labels': {'factory.workspace': ws1, 'factory.role': 'foreman'},
                },
                {
                    'address': 't9',
                    'name': 'foreman-two',
                    'state': 'live',
                    'status': 'working',
                    'labels': {'factory.workspace': ws2, 'factory.role': 'foreman'},
                },
            ],
            'files': {
                f'{ws1}/.factory/factory.toml': toml1,
                f'{ws2}/.factory/factory.toml': toml2,
            },
            'plansResponse': {
                'plans': [
                    {'id': 10, 'title': 'WS1 Plan', 'project_id': 1, 'status': 'active'},
                    {'id': 200, 'title': 'Server Plan', 'project_id': 9, 'status': 'draft'},
                ],
                'total_count': 2,
            },
            'tasksByPlan': {
                '10': {'tasks': [], 'total_count': 0},
                '200': {'tasks': [], 'total_count': 0},
            },
            'clickSwitchId': 'ws-1',
        }

        # Act
        out = _run_node_scenario(BUNDLED_MOD / 'main.js', scenario)

        # Assert
        ws1_text = ' | '.join(out['workspaceText'])
        self.assertIn('WS1 Plan', ws1_text)
        self.assertNotIn('Server Plan', ws1_text)
        self.assertTrue(any('factory-two' in text for text in out['workspaceText']))

        switched_env = [c for c in out['switchedExecCalls'] if c['command'] == 'env']
        self.assertGreaterEqual(len(switched_env), 1)
        server_call = switched_env[0]
        self.assertIn('--server', server_call['args'])
        self.assertIn('https://forgetful.example.com/mcp', server_call['args'])
        self.assertNotIn('--local', server_call['args'])
        self.assertIn('{"project_id":9}', server_call['args'])
        switched_text = ' | '.join(out['switchedWorkspaceText'])
        self.assertIn('Server Plan', switched_text)
        self.assertNotIn('WS1 Plan', switched_text)
        self.assertIn('foreman-two', switched_text)

    def test_checking_guard_and_invalid_toml_handling(self):
        # Arrange: checking() == True must skip exec, fetch, and readTextFile.
        checking_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'checking': True,
                'terminals': [{
                    'address': 't1',
                    'name': 'foreman',
                    'state': 'live',
                    'status': 'idle',
                    'labels': {'factory.workspace': '/work/demo', 'factory.role': 'foreman'},
                }],
            },
        )
        self.assertEqual(checking_out['execCalls'], [])
        self.assertEqual(checking_out['fetchCalls'], [])
        self.assertEqual(checking_out['reads'], [])

        # Arrange: unsafe executable starting with '-' in factory.toml is rejected cleanly.
        invalid_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'terminals': [{
                    'address': 't1',
                    'name': 'foreman',
                    'state': 'live',
                    'status': 'idle',
                    'labels': {'factory.workspace': '/work/bad', 'factory.role': 'foreman'},
                }],
                'files': {
                    '/work/bad/.factory/factory.toml': (
                        '[forgetful]\ninstance = "local"\n'
                        'executable = "-bad"\ndatabase = "/work/bad/f.db"\n'
                    ),
                },
                'plansResponse': {'plans': [], 'total_count': 0},
            },
        )

        # Assert
        self.assertEqual(invalid_out['execCalls'], [])
        self.assertIn("must not start with '-'", ' | '.join(invalid_out['workspaceText']))

        # Arrange: executable containing '=' or non-root child spoofing factory.workspace rejected.
        eq_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'terminals': [
                    {
                        'address': 't1',
                        'name': 'foreman',
                        'state': 'live',
                        'status': 'idle',
                        'labels': {'factory.workspace': '/work/eq', 'factory.role': 'foreman'},
                    },
                    {
                        'address': 't2',
                        'name': 'worker-spoof',
                        'state': 'live',
                        'status': 'idle',
                        'parent': 't99',
                        'labels': {'factory.workspace': '/work/spoofed', 'factory.role': 'worker'},
                    },
                ],
                'files': {
                    '/work/eq/.factory/factory.toml': (
                        '[forgetful]\ninstance = "local"\n'
                        'executable = "/tmp/a=b/forgetful"\ndatabase = "/work/eq/f.db"\n'
                    ),
                },
                'plansResponse': {'plans': [], 'total_count': 0},
            },
        )
        self.assertEqual(eq_out['execCalls'], [])
        eq_text = ' | '.join(eq_out['workspaceText'])
        self.assertIn("must not contain '='", eq_text)
        self.assertNotIn('spoofed', eq_text)

    def test_hardened_server_url_executable_and_trusted_workspaces_filters(self):
        # Arrange: reject remote plaintext HTTP, URL credentials/query, and non-forgetful bins
        bad_configs = [
            ('[forgetful]\ninstance = "server"\nserver = "http://remote.example.com/mcp"\n',
             'HTTPS'),
            ('[forgetful]\ninstance = "server"\nserver = "https://u:p@example.com/mcp"\n',
             'HTTP(S) URL'),
            ('[forgetful]\ninstance = "server"\nserver = "https://example.com/mcp?x=1"\n',
             'HTTP(S) URL'),
            ('[forgetful]\ninstance = "local"\nexecutable = "./pwn.sh"\n'
             'database = "/work/a/f.db"\n',
             'forgetful'),
            ('[forgetful]\ninstance = "local"\nexecutable = "/bin/sh"\n'
             'database = "/work/a/f.db"\n',
             'forgetful'),
            ('[forgetful]\ninstance = "local"\nexecutable = "/tmp/../bin/forgetful"\n'
             'database = "/work/a/f.db"\n',
             'forgetful'),
        ]
        for toml, expected_msg in bad_configs:
            with self.subTest(toml=toml):
                out = _run_node_scenario(
                    BUNDLED_MOD / 'main.js',
                    {
                        'terminals': [{
                            'address': 't1', 'name': 'foreman', 'state': 'live', 'status': 'idle',
                            'labels': {'factory.workspace': '/work/sec', 'factory.role': 'foreman'},
                        }],
                        'files': {'/work/sec/.factory/factory.toml': toml},
                        'plansResponse': {'plans': [], 'total_count': 0},
                    },
                )
                self.assertEqual(out['execCalls'], [])
                self.assertIn(expected_msg, ' | '.join(out['workspaceText']))

        # Act: loopback HTTP URL (falling back to CLI when fetch disabled) + ~/bin/forgetful
        ok_out = _run_node_scenario(
            BUNDLED_MOD / 'main.js',
            {
                'props': {'trustedWorkspaces': ['/work/trusted']},
                'terminals': [
                    {
                        'address': 't1', 'name': 'foreman-trusted', 'state': 'live',
                        'status': 'idle',
                        'labels': {'factory.workspace': '/work/trusted', 'factory.role': 'foreman'},
                    },
                    {
                        'address': 't2', 'name': 'foreman-untrusted', 'state': 'live',
                        'status': 'idle',
                        'labels': {
                            'factory.workspace': '/work/untrusted', 'factory.role': 'foreman',
                        },
                    },
                ],
                'files': {
                    '/work/trusted/.factory/factory.toml': (
                        '[forgetful]\ninstance = "server"\n'
                        'executable = "~/bin/forgetful"\n'
                        'server = "http://[::1]:8080/mcp"\n'
                    ),
                },
                'plansResponse': {'plans': [], 'total_count': 0},
            },
        )

        # Assert
        env_calls = [c for c in ok_out['execCalls'] if c['command'] == 'env']
        self.assertGreaterEqual(len(env_calls), 1)
        self.assertIn('/home/tester/bin/forgetful', env_calls[0]['args'])
        self.assertIn('http://[::1]:8080/mcp', env_calls[0]['args'])
        rendered = ' | '.join(ok_out['workspaceText'])
        self.assertIn('foreman-trusted', rendered)
        self.assertNotIn('foreman-untrusted', rendered)


class HerdrModExporterTests(unittest.TestCase):
    def test_exports_mod_idempotently_and_protects_modified_files(self):
        # Arrange
        from forgetful_factory.cli.herdr_mod import export_herdr_mod, main

        with tempfile.TemporaryDirectory() as tmp:
            fake_home = Path(tmp) / 'home'
            fake_home.mkdir()
            target = Path(tmp) / 'export' / MOD_ID
            old_home = os.environ.get('HOME')
            os.environ['HOME'] = str(fake_home)
            try:
                # Act 1: fresh export via CLI main
                rc = main(['--export', str(target)])
                self.assertEqual(rc, 0)
                self.assertEqual(
                    (target / 'mod.json').read_bytes(), (BUNDLED_MOD / 'mod.json').read_bytes(),
                )
                self.assertEqual(
                    (target / 'main.js').read_bytes(), (BUNDLED_MOD / 'main.js').read_bytes(),
                )
                # Ensure ~/.config/herdr-app was never created or touched
                self.assertFalse((fake_home / '.config/herdr-app').exists())

                # Act 2: idempotent re-export of unchanged files succeeds
                returned = export_herdr_mod(target)
                self.assertEqual(returned, target.absolute())

                # Act 3: modified file is refused without --force
                (target / 'main.js').write_text('// edited by user\n', encoding='utf-8')
                with self.assertRaises(FactoryError) as ctx:
                    export_herdr_mod(target)
                self.assertIn('main.js', str(ctx.exception))
                self.assertEqual(
                    (target / 'main.js').read_text(encoding='utf-8'), '// edited by user\n',
                )
                self.assertEqual(main(['--export', str(target)]), 1)

                # Act 4: --force overwrites modified file via top-level CLI subcommand
                cli_res = subprocess.run(
                    [sys.executable, '-m', 'forgetful_factory',
                     'herdr-mod', '--export', str(target), '--force'],
                    capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(cli_res.returncode, 0, cli_res.stderr)
                self.assertEqual(
                    (target / 'main.js').read_bytes(), (BUNDLED_MOD / 'main.js').read_bytes(),
                )
            finally:
                if old_home is None:
                    os.environ.pop('HOME', None)
                else:
                    os.environ['HOME'] = old_home

    def test_refuses_symlinks_in_destination_or_target_files(self):
        # Arrange
        from forgetful_factory.cli.herdr_mod import export_herdr_mod

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real_dir = root / 'real'
            real_dir.mkdir()
            sym_dir = root / 'sym-dir'
            sym_dir.symlink_to(real_dir, target_is_directory=True)

            # Act & Assert: symlinked destination directory
            with self.assertRaises(FactoryError):
                export_herdr_mod(sym_dir)
            self.assertFalse((real_dir / 'mod.json').exists())

            # Arrange: symlinked target file inside real directory
            target = root / 'target'
            target.mkdir()
            outside = root / 'outside.js'
            outside.write_text('keep', encoding='utf-8')
            (target / 'main.js').symlink_to(outside)

            # Act & Assert
            with self.assertRaises(FactoryError):
                export_herdr_mod(target, force=True)
            self.assertEqual(outside.read_text(encoding='utf-8'), 'keep')
