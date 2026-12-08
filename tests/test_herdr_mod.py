"""Tests for the bundled herdr-app mod, CLI exporter, recipe, and memory ADR."""
import json
import os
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

_NODE_HARNESS = r'''
import { existsSync } from "node:fs";
import { registerHooks } from "node:module";
import { pathToFileURL } from "node:url";

const state = globalThis.__HERDR_TEST_STATE__;

const GPUI_KIT_SRC = `
  export class View {}
  function makeEl(kind) {
    const node = {
      kind,
      idValue: null,
      _children: [],
      clickHandler: null,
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

const spawnPromises = [];
function makeCx() {
  return {
    notifyCount: 0,
    notify() { this.notifyCount += 1; },
    stop_propagation() {},
    timer: { every() {} },
    spawn(fn) {
      const p = Promise.resolve(fn(makeCx()));
      spawnPromises.push(p);
      return p;
    },
  };
}

globalThis.__HERDR_TEST_STATE__ = {
  terminals: scenario.terminals,
  agents: scenario.agents || [],
  panes: scenario.panes || [],
  spaces: scenario.spaces || [],
  focused: scenario.focused || null,
  props: scenario.props || {},
  checking: Boolean(scenario.checking),
  files: scenario.files || {},
  home: scenario.home || "/home/tester",
  reads: [],
  execCalls: [],
  runCalls: [],
  closedOverlays: [],
  execHandler(command, args, options) {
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
const ViewClass = mod.default;
const view = new ViewClass();
const cx = makeCx();
view.init({}, cx);
await Promise.allSettled(spawnPromises);
spawnPromises.length = 0;

const tree1 = view.render(cx);
const text1 = collectText(tree1);

const results = {
  workspaceText: text1,
  execCalls: globalThis.__HERDR_TEST_STATE__.execCalls,
  reads: globalThis.__HERDR_TEST_STATE__.reads,
  clickedOpen: [],
  switchedWorkspaceText: null,
  switchedExecCalls: [],
  toggledAllText: null,
};

for (const termId of scenario.clickTerminals || []) {
  const btn = findById(tree1, termId);
  if (!btn || !btn.clickHandler) {
    throw new Error("Missing clickable element for " + termId);
  }
  btn.clickHandler({ stop_propagation() {} }, makeCx());
}
results.clickedOpen = [...globalThis.__HERDR_TEST_STATE__.runCalls];

if (scenario.clickToggleAll) {
  const toggleBtn = findById(tree1, "filter-toggle");
  if (!toggleBtn || !toggleBtn.clickHandler) {
    throw new Error("Missing filter-toggle button");
  }
  toggleBtn.clickHandler({ stop_propagation() {} }, makeCx());
  await Promise.allSettled(spawnPromises);
  spawnPromises.length = 0;
  results.toggledAllText = collectText(view.render(cx));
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
        self.assertEqual(manifest['version'], '0.1.0')
        self.assertEqual(manifest['main'], 'main.js')
        self.assertTrue(isinstance(manifest.get('description'), str) and manifest['description'])
        self.assertEqual(manifest.get('place'), 'none')
        self.assertTrue(isinstance(manifest.get('palette'), list) and len(manifest['palette']) >= 1)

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
    def test_local_workspace_queries_plans_tasks_and_renders_fleet_and_click_open(self):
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
            scenario = {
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
                'files': {f'{ws}/.factory/factory.toml': toml},
                'plansResponse': {
                    'plans': [
                        {
                            'id': 101,
                            'title': 'Issue #42 Herdr adapter',
                            'project_id': 7,
                            'status': 'active',
                            'external_ref': 'github:org/repo#42',
                        },
                        {
                            'id': 102,
                            'title': 'Old completed plan',
                            'project_id': 7,
                            'status': 'completed',
                            'external_ref': 'github:org/repo#41',
                        },
                    ],
                    'total_count': 2,
                },
                'tasksByPlan': {
                    '101': {
                        'tasks': [
                            {'id': 1, 'title': 'Spec', 'state': 'done',
                             'criteria_met': 2, 'criteria_total': 2, 'blocked': False},
                            {'id': 2, 'title': 'Own', 'state': 'doing',
                             'assigned_agent': 'sess-fo-42',
                             'criteria_met': 0, 'criteria_total': 2, 'blocked': False},
                            {'id': 3, 'title': 'Impl', 'state': 'in_progress',
                             'criteria_met': 1, 'criteria_total': 3, 'blocked': False},
                            {'id': 4, 'title': 'Review', 'state': 'todo',
                             'criteria_met': 0, 'criteria_total': 1, 'blocked': True},
                        ],
                        'total_count': 4,
                    },
                },
                'clickTerminals': ['term-t1', 'term-t2', 'term-t4'],
                'clickToggleAll': True,
            }

            # Act
            out = _run_node_scenario(BUNDLED_MOD / 'main.js', scenario)

        # Assert: safe argv array construction (never sh -c, uses bundled forgetful binary).
        env_calls = [c for c in out['execCalls'] if c['command'] == 'env']
        self.assertGreaterEqual(len(env_calls), 2)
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
        self.assertIn('Old completed plan', ' | '.join(out['toggledAllText']))
        self.assertIn('active', rendered)
        self.assertIn('todo:1', rendered)
        self.assertIn('doing:2', rendered)
        self.assertIn('done:1', rendered)
        self.assertIn('blocked:1', rendered)
        self.assertIn('sess-fo-42', rendered)
        self.assertIn('foreman', rendered)
        self.assertIn('fo-42', rendered)
        self.assertIn('research-42', rendered)
        self.assertIn('impl-42', rendered)
        self.assertIn('review-42', rendered)
        self.assertIn('working', rendered)
        self.assertIn('blocked', rendered)
        self.assertIn('error', rendered)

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

    def test_server_mode_and_multi_workspace_switching(self):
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
                    {'id': 200, 'title': 'Server Plan', 'project_id': 9, 'status': 'draft'},
                ],
                'total_count': 1,
            },
            'tasksByPlan': {'200': {'tasks': [], 'total_count': 0}},
            'clickSwitchId': 'ws-1',
        }

        # Act
        out = _run_node_scenario(BUNDLED_MOD / 'main.js', scenario)

        # Assert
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
        self.assertIn('foreman-two', switched_text)

    def test_checking_guard_and_invalid_toml_handling(self):
        # Arrange: checking() == True must skip exec and readTextFile.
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

        # Act: loopback HTTP URL + ~/bin/forgetful + trustedWorkspaces filter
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
