"""Tests for Slice 3.1: forgetful-memory skill, AGENTS.md memory rules, and CLI integration."""
import http.server
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path

from forgetful_factory.shared.resources import resource_root

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = resource_root()
SKILL_PATH = RESOURCES / 'herdr' / 'skills' / 'forgetful-memory' / 'SKILL.md'
FOREMAN_AGENTS = RESOURCES / 'foreman' / 'AGENTS.md'
OWNER_AGENTS = RESOURCES / 'feature-owner' / 'AGENTS.md'
MEMORY_ADR = ROOT / 'docs' / 'adrs' / 'herdr-forgetful-memory.md'
MAX_COLUMNS = 100

FAKE_FORGETFUL = r'''#!/usr/bin/env python3
import json
import os
import sys
import urllib.request
from pathlib import Path

log_path = Path(os.environ['FAKE_FORGETFUL_LOG'])
state_path = Path(os.environ['FAKE_FORGETFUL_STATE'])
args = sys.argv[1:]

if '--json' not in args:
    sys.stderr.write('Missing --json flag\n')
    sys.exit(2)

mode = 'server' if '--server' in args else ('local' if '--local' in args else 'missing')
if mode == 'missing':
    sys.stderr.write(json.dumps({'error': 'Target flag (--local or --server) required'}) + '\n')
    sys.exit(1)

server_url = args[args.index('--server') + 1] if mode == 'server' else None

xdg = Path(os.environ['XDG_CONFIG_HOME'])
cache_dir = xdg / 'forgetful'
cache_dir.mkdir(parents=True, exist_ok=True)
(cache_dir / 'last_target.txt').write_text(server_url or 'local', encoding='utf-8')

log_entry = {
    'args': args,
    'cwd': os.getcwd(),
    'xdg_config_home': str(xdg),
    'mode': mode,
    'server': server_url,
    'project_id_env': os.environ.get('FACTORY_FORGETFUL_PROJECT_ID', ''),
    'sqlite_path': os.environ.get('SQLITE_PATH', ''),
    'sqlite_memory': os.environ.get('SQLITE_MEMORY', ''),
    'database': os.environ.get('DATABASE', ''),
    'planning_enabled': os.environ.get('PLANNING_ENABLED', ''),
}
with log_path.open('a', encoding='utf-8') as stream:
    stream.write(json.dumps(log_entry) + '\n')

state = (
    json.loads(state_path.read_text(encoding='utf-8'))
    if state_path.exists()
    else {'memories': [], 'links': []}
)


def save_state():
    state_path.write_text(json.dumps(state), encoding='utf-8')


if args[:2] == ['tools', 'list']:
    cat = args[args.index('--category') + 1] if '--category' in args else None
    tools = [
        {'name': 'query_memory', 'category': 'memory'},
        {'name': 'get_memory', 'category': 'memory'},
        {'name': 'create_memory', 'category': 'memory'},
        {'name': 'update_memory', 'category': 'memory'},
        {'name': 'link_memories', 'category': 'memory'},
    ]
    if cat not in (None, 'memory'):
        tools = []
    payload = {'tools_by_category': {'memory': tools}, 'total_count': len(tools)}
    if server_url:
        req = urllib.request.Request(
            f'{server_url.rstrip("/")}/mcp',
            data=json.dumps({'method': 'tools/list', 'category': cat}).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            payload = json.loads(resp.read().decode('utf-8'))
    print(json.dumps(payload))
    sys.exit(0)

if args[:2] == ['tools', 'info']:
    tool = args[2]
    print(json.dumps({
        'name': tool,
        'category': 'memory',
        'parameters': [
            {'name': 'query', 'required': True},
            {'name': 'query_context', 'required': True},
            {'name': 'project_ids', 'required': False},
        ],
    }))
    sys.exit(0)

if args[:1] == ['call']:
    tool = args[1]
    tool_args = json.loads(args[args.index('--args') + 1])
    if server_url:
        req = urllib.request.Request(
            f'{server_url.rstrip("/")}/mcp',
            data=json.dumps({'method': 'call', 'tool': tool, 'args': tool_args}).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            print(resp.read().decode('utf-8'))
        sys.exit(0)

    if tool == 'create_memory':
        for req_key in ('title', 'content', 'context', 'keywords', 'tags', 'importance'):
            if req_key not in tool_args:
                sys.stderr.write(json.dumps({'error': f'Missing {req_key}'}) + '\n')
                sys.exit(1)
        mem = dict(tool_args, id=len(state['memories']) + 1, linked_memory_ids=[])
        state['memories'].append(mem)
        save_state()
        print(json.dumps({
            'id': mem['id'],
            'title': mem['title'],
            'project_ids': mem.get('project_ids', []),
            'linked_memory_ids': [],
            'similar_memories': [],
            'obsolete_matches': [],
        }))
        sys.exit(0)

    if tool == 'query_memory':
        pids = set(tool_args.get('project_ids') or [])
        tokens = [
            tok for tok in tool_args['query'].lower().replace('-', ' ').split() if len(tok) >= 2
        ]
        hits = []
        for mem in state['memories']:
            if pids and not pids.intersection(mem.get('project_ids') or []):
                continue
            haystack = ' '.join([
                mem['title'],
                mem['content'],
                mem.get('context', ''),
                ' '.join(mem.get('keywords') or []),
            ]).lower()
            if any(tok in haystack for tok in tokens):
                hits.append(mem)
        print(json.dumps({
            'query': tool_args['query'],
            'primary_memories': hits,
            'linked_memories': [],
            'total_count': len(hits),
        }))
        sys.exit(0)

    if tool == 'get_memory':
        mem = next(
            (m for m in state['memories'] if m['id'] == tool_args['memory_id']), None,
        )
        if mem is None:
            sys.stderr.write(json.dumps({'error': 'Not found'}) + '\n')
            sys.exit(1)
        print(json.dumps(mem))
        sys.exit(0)

    if tool == 'update_memory':
        mem = next(
            (m for m in state['memories'] if m['id'] == tool_args['memory_id']), None,
        )
        if mem is None:
            sys.stderr.write(json.dumps({'error': 'Not found'}) + '\n')
            sys.exit(1)
        for key, value in tool_args.items():
            if key != 'memory_id':
                mem[key] = value
        save_state()
        print(json.dumps(mem))
        sys.exit(0)

    if tool == 'link_memories':
        src = tool_args['memory_id']
        targets = list(tool_args['related_ids'])
        for mem in state['memories']:
            if mem['id'] == src:
                mem['linked_memory_ids'] = sorted(set(mem['linked_memory_ids']) | set(targets))
            elif mem['id'] in targets:
                mem['linked_memory_ids'] = sorted(set(mem['linked_memory_ids']) | {src})
        save_state()
        print(json.dumps(targets))
        sys.exit(0)

sys.stderr.write(json.dumps({'error': f'Unsupported command: {args}'}) + '\n')
sys.exit(1)
'''


def _long_lines(path: Path) -> list[tuple[int, int, str]]:
    lines = path.read_text(encoding='utf-8').splitlines()
    return [
        (idx, len(line), line)
        for idx, line in enumerate(lines, 1)
        if len(line) > MAX_COLUMNS
    ]


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r'^---\n(.*?)\n---\n', text, re.DOTALL)
    if not match:
        raise AssertionError('SKILL.md missing YAML frontmatter block')
    parsed: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ':' not in line or line.startswith(' '):
            continue
        key, value = line.split(':', 1)
        parsed[key.strip()] = value.strip()
    return parsed


def _run_scoped_forgetful(
    cmd_args: list[str],
    *,
    env: dict[str, str],
) -> subprocess.CompletedProcess[str]:
    script = (
        'cd "$FACTORY_FORGETFUL_DIR" || exit 1\n'
        'XDG_CONFIG_HOME="$FACTORY_FORGETFUL_CONFIG_DIR" '
        '"$FACTORY_FORGETFUL_EXECUTABLE" "$@"\n'
    )
    return subprocess.run(
        ['bash', '-c', script, 'forgetful-wrapper', *cmd_args],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )


class ForgetfulMemorySkillTests(unittest.TestCase):
    def test_skill_exists_with_valid_frontmatter_and_column_limit(self):
        # Arrange / Act
        self.assertTrue(SKILL_PATH.is_file(), f'Missing {SKILL_PATH}')
        text = SKILL_PATH.read_text(encoding='utf-8')
        frontmatter = _parse_frontmatter(text)

        # Assert
        self.assertEqual(_long_lines(SKILL_PATH), [])
        self.assertEqual(frontmatter.get('name'), 'forgetful-memory')
        self.assertTrue(frontmatter.get('description'))

    def test_skill_documents_cli_scope_targets_memory_tools_and_guardrails(self):
        # Arrange
        text = SKILL_PATH.read_text(encoding='utf-8')

        # Assert: environment and dual-target invocation
        for token in (
            'FACTORY_FORGETFUL_DIR',
            'FACTORY_FORGETFUL_CONFIG_DIR',
            'FACTORY_FORGETFUL_EXECUTABLE',
            'FACTORY_FORGETFUL_PROJECT_ID',
            'XDG_CONFIG_HOME',
            'FORGETFUL_SERVER',
            '--local',
            '--server',
            '--json',
            'project_ids',
            'tools list --category memory',
            'tools info',
            'query_memory',
            'get_memory',
            'create_memory',
            'update_memory',
            'link_memories',
        ):
            self.assertIn(token, text)

        # Assert: non-secret, non-ephemeral, and non-ADR capture rules
        lowered = text.lower()
        self.assertIn('secret', lowered)
        self.assertIn('token', lowered)
        self.assertIn('docs/adrs/', lowered)
        self.assertNotIn('PI_CODING_AGENT_DIR', text)
        self.assertNotIn('/mcp login', text)

    def test_skill_fenced_bash_blocks_are_valid_syntax_and_executable(self):
        # Arrange: extract every fenced bash snippet directly from SKILL.md.
        text = SKILL_PATH.read_text(encoding='utf-8')
        blocks = re.findall(r'```bash\n(.*?)```', text, re.DOTALL)
        self.assertGreaterEqual(len(blocks), 7)

        for index, block in enumerate(blocks):
            with self.subTest(block=index):
                # Act
                syntax = subprocess.run(
                    ['bash', '-n'],
                    input=block,
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                # Assert
                self.assertEqual(syntax.returncode, 0, syntax.stderr)

        # Arrange: execute the local SKILL.md blocks verbatim against the fake CLI.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            factory_dir = root / '.factory'
            config_dir = factory_dir / 'cli-config'
            home_dir = root / 'home'
            factory_dir.mkdir(parents=True)
            config_dir.mkdir(parents=True)
            home_dir.mkdir(parents=True)
            exe = root / 'bin' / 'forgetful'
            exe.parent.mkdir()
            exe.write_text(FAKE_FORGETFUL, encoding='utf-8')
            exe.chmod(0o755)
            log_path = root / 'skill-calls.jsonl'
            state_path = root / 'skill-state.json'
            env = {
                'PATH': os.environ.get('PATH', '/usr/bin:/bin'),
                'HOME': str(home_dir),
                'FACTORY_FORGETFUL_DIR': str(factory_dir),
                'FACTORY_FORGETFUL_CONFIG_DIR': str(config_dir),
                'FACTORY_FORGETFUL_EXECUTABLE': str(exe),
                'FACTORY_FORGETFUL_PROJECT_ID': '42',
                'FAKE_FORGETFUL_LOG': str(log_path),
                'FAKE_FORGETFUL_STATE': str(state_path),
            }
            local_blocks = [b for b in blocks if '--local' in b and 'memory_id":42' not in b]
            self.assertEqual(len(local_blocks), 4)
            # Run tools list, tools info, create_memory first, then query_memory.
            ordered = [local_blocks[0], local_blocks[1], local_blocks[3], local_blocks[2]]
            outputs = []
            for snippet in ordered:
                proc = subprocess.run(
                    ['bash', '-e'],
                    input=snippet,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=20,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                outputs.append(json.loads(proc.stdout))

            self.assertEqual(outputs[2]['project_ids'], [42])
            self.assertEqual(outputs[3]['total_count'], 1)
            self.assertEqual(
                outputs[3]['primary_memories'][0]['title'],
                'Run lint-imports with --no-cache in CI',
            )


class RoleAgentsMemoryGuidanceTests(unittest.TestCase):
    def test_foreman_and_owner_agents_stay_within_columns_and_keep_contracts(self):
        # Arrange / Act
        foreman_text = FOREMAN_AGENTS.read_text(encoding='utf-8')
        owner_text = OWNER_AGENTS.read_text(encoding='utf-8')

        # Assert: column limits and preserved existing paragraphs/placeholders
        self.assertEqual(_long_lines(FOREMAN_AGENTS), [])
        self.assertEqual(_long_lines(OWNER_AGENTS), [])
        setup_paragraph = foreman_text.split('\n\n')[1]
        self.assertIn('Setup is incomplete until first init validation', setup_paragraph)
        self.assertIn('@GRILL_ME@', owner_text)

    def test_foreman_and_owner_agents_specify_recall_and_capture_triggers(self):
        # Arrange
        for path in (FOREMAN_AGENTS, OWNER_AGENTS):
            with self.subTest(path=path.name):
                text = path.read_text(encoding='utf-8')
                lowered = text.lower()

                # Assert: skill reference, recall triggers, capture triggers, and guardrails
                self.assertIn('forgetful-memory', text)
                self.assertIn('grill-me', lowered)
                self.assertIn('ci', lowered)
                self.assertIn('cross-repository', lowered)
                self.assertIn('preference', lowered)
                self.assertIn('secret', lowered)
                self.assertIn('token', lowered)
                self.assertIn('docs/adrs/', lowered)
                self.assertRegex(lowered, r'when to recall|recall')
                self.assertRegex(lowered, r'when to capture|capture')


class ForgetfulMemoryAdrTests(unittest.TestCase):
    def test_adr_marks_slice_3_1_implemented_and_matches_cli_syntax(self):
        # Arrange / Act
        text = MEMORY_ADR.read_text(encoding='utf-8')

        # Assert
        self.assertEqual(_long_lines(MEMORY_ADR), [])
        self.assertIn('(Implemented — Slice 3.1)', text)
        self.assertNotIn('(Proposed — Slice 3.1)', text)
        for token in (
            'tools list --category memory',
            'tools info',
            'call TOOL --args JSON',
            '--local',
            '--server "$FORGETFUL_SERVER"',
            '--json',
            'query_memory',
            'get_memory',
            'create_memory',
            'update_memory',
            'link_memories',
        ):
            self.assertIn(token, text)


class ForgetfulMemoryCliContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.factory_dir = self.root / 'workspace' / '.factory'
        self.config_dir = self.factory_dir / 'cli-config'
        self.home_dir = self.root / 'home'
        self.factory_dir.mkdir(parents=True)
        self.config_dir.mkdir(parents=True)
        self.home_dir.mkdir(parents=True)

    def test_documented_local_memory_commands_with_fake_cli(self):
        # Arrange
        exe = self.root / 'bin' / 'forgetful'
        exe.parent.mkdir()
        exe.write_text(FAKE_FORGETFUL, encoding='utf-8')
        exe.chmod(0o755)
        log_path = self.root / 'calls.jsonl'
        state_path = self.root / 'state.json'
        db_path = self.factory_dir / 'data' / 'forgetful.db'
        env = {
            'PATH': os.environ.get('PATH', '/usr/bin:/bin'),
            'HOME': str(self.home_dir),
            'FACTORY_FORGETFUL_DIR': str(self.factory_dir),
            'FACTORY_FORGETFUL_CONFIG_DIR': str(self.config_dir),
            'FACTORY_FORGETFUL_EXECUTABLE': str(exe),
            'FACTORY_FORGETFUL_PROJECT_ID': '42',
            'DATABASE': 'SQLite',
            'SQLITE_PATH': str(db_path),
            'SQLITE_MEMORY': 'false',
            'PLANNING_ENABLED': 'true',
            'FAKE_FORGETFUL_LOG': str(log_path),
            'FAKE_FORGETFUL_STATE': str(state_path),
        }

        # Act
        listed = _run_scoped_forgetful(
            ['tools', 'list', '--category', 'memory', '--local', '--json'], env=env,
        )
        info = _run_scoped_forgetful(
            ['tools', 'info', 'query_memory', '--local', '--json'], env=env,
        )
        created_1 = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'Worktree lint rule',
                    'content': 'Run lint-imports with --no-cache after rebase.',
                    'context': 'Prevents stale graph cache failures in CI',
                    'keywords': ['lint-imports', 'ci'],
                    'tags': ['ci', 'gotcha'],
                    'importance': 8,
                    'project_ids': [int(env['FACTORY_FORGETFUL_PROJECT_ID'])],
                }),
                '--local', '--json',
            ],
            env=env,
        )
        created_2 = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'SQLite test isolation',
                    'content': 'Always set SQLITE_MEMORY=false with a temp SQLITE_PATH.',
                    'context': 'Avoids polluting personal DBs in tests',
                    'keywords': ['sqlite', 'testing'],
                    'tags': ['testing'],
                    'importance': 8,
                    'project_ids': [int(env['FACTORY_FORGETFUL_PROJECT_ID'])],
                }),
                '--local', '--json',
            ],
            env=env,
        )
        other_project = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'Other project lint-imports note',
                    'content': 'Should be filtered out when strict_project_filter is true.',
                    'context': 'Cross-project isolation check',
                    'keywords': ['lint-imports'],
                    'tags': ['other'],
                    'importance': 8,
                    'project_ids': [999],
                }),
                '--local', '--json',
            ],
            env=env,
        )
        recalled = _run_scoped_forgetful(
            [
                'call', 'query_memory', '--args',
                json.dumps({
                    'query': 'lint-imports',
                    'query_context': 'Diagnosing recurring CI import-linter failure',
                    'k': 5,
                    'project_ids': [int(env['FACTORY_FORGETFUL_PROJECT_ID'])],
                    'strict_project_filter': True,
                }),
                '--local', '--json',
            ],
            env=env,
        )
        fetched = _run_scoped_forgetful(
            ['call', 'get_memory', '--args', json.dumps({'memory_id': 1}), '--local', '--json'],
            env=env,
        )
        updated = _run_scoped_forgetful(
            [
                'call', 'update_memory', '--args',
                json.dumps({'memory_id': 1, 'importance': 9}),
                '--local', '--json',
            ],
            env=env,
        )
        linked = _run_scoped_forgetful(
            [
                'call', 'link_memories', '--args',
                json.dumps({'memory_id': 1, 'related_ids': [2]}),
                '--local', '--json',
            ],
            env=env,
        )

        # Assert
        for proc in (
            listed, info, created_1, created_2, other_project, recalled, fetched, updated, linked,
        ):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        tool_names = [
            entry['name'] for entry in json.loads(listed.stdout)['tools_by_category']['memory']
        ]
        self.assertEqual(
            set(tool_names),
            {'query_memory', 'get_memory', 'create_memory', 'update_memory', 'link_memories'},
        )
        self.assertEqual(json.loads(info.stdout)['name'], 'query_memory')
        self.assertEqual(json.loads(created_1.stdout)['project_ids'], [42])
        recalled_payload = json.loads(recalled.stdout)
        self.assertEqual(recalled_payload['total_count'], 1)
        self.assertEqual(
            [m['project_ids'] for m in recalled_payload['primary_memories']], [[42]],
        )
        self.assertEqual(json.loads(fetched.stdout)['title'], 'Worktree lint rule')
        self.assertEqual(json.loads(updated.stdout)['importance'], 9)
        self.assertEqual(json.loads(linked.stdout), [2])

        calls = [json.loads(line) for line in log_path.read_text(encoding='utf-8').splitlines()]
        self.assertTrue(all(call['cwd'] == str(self.factory_dir) for call in calls))
        self.assertTrue(all(call['xdg_config_home'] == str(self.config_dir) for call in calls))
        self.assertTrue(all(call['mode'] == 'local' for call in calls))
        self.assertFalse((self.home_dir / '.config' / 'forgetful').exists())

    def test_server_flag_routing_and_xdg_config_isolation_against_http_server(self):
        # Arrange: lightweight loopback HTTP server recording --server requests.
        recorded: list[dict] = []

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):  # noqa: N802
                length = int(self.headers.get('Content-Length', '0'))
                body = json.loads(self.rfile.read(length).decode('utf-8'))
                recorded.append({'path': self.path, 'body': body})
                if body.get('method') == 'tools/list':
                    resp = {
                        'tools_by_category': {
                            'memory': [{'name': 'query_memory', 'category': 'memory'}],
                        },
                        'total_count': 1,
                    }
                elif body.get('tool') == 'create_memory':
                    resp = {'id': 7, 'title': body['args']['title'], 'project_ids': [42]}
                else:
                    resp = {
                        'query': body['args']['query'],
                        'primary_memories': [],
                        'total_count': 0,
                    }
                encoded = json.dumps(resp).encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(encoded)))
                self.end_headers()
                self.wfile.write(encoded)

            def log_message(self, format, *args):
                return

        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.addCleanup(server.server_close)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.shutdown)

        exe = self.root / 'bin' / 'forgetful'
        exe.parent.mkdir()
        exe.write_text(FAKE_FORGETFUL, encoding='utf-8')
        exe.chmod(0o755)
        log_path = self.root / 'server-calls.jsonl'
        state_path = self.root / 'server-state.json'
        personal_xdg = self.home_dir / '.config' / 'forgetful'
        personal_xdg.mkdir(parents=True)
        (personal_xdg / 'sentinel.txt').write_text('do-not-touch', encoding='utf-8')

        server_url = f'http://127.0.0.1:{server.server_port}'
        env = {
            'PATH': os.environ.get('PATH', '/usr/bin:/bin'),
            'HOME': str(self.home_dir),
            'FACTORY_FORGETFUL_DIR': str(self.factory_dir),
            'FACTORY_FORGETFUL_CONFIG_DIR': str(self.config_dir),
            'FACTORY_FORGETFUL_EXECUTABLE': str(exe),
            'FACTORY_FORGETFUL_PROJECT_ID': '42',
            'FORGETFUL_SERVER': server_url,
            'FAKE_FORGETFUL_LOG': str(log_path),
            'FAKE_FORGETFUL_STATE': str(state_path),
        }

        # Act
        listed = _run_scoped_forgetful(
            ['tools', 'list', '--category', 'memory', '--server', server_url, '--json'], env=env,
        )
        created = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'Server memory',
                    'content': 'Routed via --server URL.',
                    'context': 'Server parity test',
                    'keywords': ['server'],
                    'tags': ['parity'],
                    'importance': 7,
                    'project_ids': [42],
                }),
                '--server', server_url, '--json',
            ],
            env=env,
        )
        server_blocks = [
            b for b in re.findall(r'```bash\n(.*?)```', SKILL_PATH.read_text('utf-8'), re.DOTALL)
            if '--server' in b
        ]
        self.assertEqual(len(server_blocks), 2)
        recalled = subprocess.run(
            ['bash', '-e'],
            input=server_blocks[1],
            env=env,
            capture_output=True,
            text=True,
            timeout=20,
        )

        # Assert
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(created.returncode, 0, created.stderr)
        self.assertEqual(recalled.returncode, 0, recalled.stderr)
        self.assertEqual(json.loads(created.stdout)['id'], 7)
        self.assertEqual(json.loads(recalled.stdout)['query'], 'CI import-linter cache')
        self.assertEqual([item['path'] for item in recorded], ['/mcp', '/mcp', '/mcp'])
        self.assertEqual(recorded[1]['body']['tool'], 'create_memory')
        self.assertEqual(recorded[2]['body']['tool'], 'query_memory')
        self.assertEqual(recorded[2]['body']['args']['project_ids'], [42])
        self.assertEqual(
            (self.config_dir / 'forgetful' / 'last_target.txt').read_text(encoding='utf-8'),
            server_url,
        )
        self.assertFalse((personal_xdg / 'last_target.txt').exists())
        self.assertEqual(
            (personal_xdg / 'sentinel.txt').read_text(encoding='utf-8'), 'do-not-touch',
        )

    def test_real_forgetful_cli_local_sqlite_memory_roundtrip(self):
        # Arrange
        real_exe = shutil.which('forgetful')
        if not real_exe:
            self.skipTest('forgetful binary not installed')

        db_path = self.factory_dir / 'data' / 'forgetful.db'
        env = dict(
            os.environ,
            FACTORY_FORGETFUL_DIR=str(self.factory_dir),
            FACTORY_FORGETFUL_CONFIG_DIR=str(self.config_dir),
            FACTORY_FORGETFUL_EXECUTABLE=real_exe,
            DATABASE='SQLite',
            SQLITE_PATH=str(db_path),
            SQLITE_MEMORY='false',
            PLANNING_ENABLED='true',
            HF_HUB_OFFLINE='1',
        )
        env.pop('FORGETFUL_SERVER', None)
        env.pop('FORGETFUL_TOKEN', None)

        project = _run_scoped_forgetful(
            [
                'call', 'create_project', '--args',
                json.dumps({
                    'name': 'slice31-memory-test',
                    'description': 'Isolated Slice 3.1 test project',
                    'project_type': 'development',
                }),
                '--local', '--json',
            ],
            env=env,
        )
        self.assertEqual(project.returncode, 0, project.stderr)
        project_id = json.loads(project.stdout)['id']
        env['FACTORY_FORGETFUL_PROJECT_ID'] = str(project_id)

        other_project = _run_scoped_forgetful(
            [
                'call', 'create_project', '--args',
                json.dumps({
                    'name': 'slice31-other-project',
                    'description': 'Second project for scope isolation test',
                    'project_type': 'development',
                }),
                '--local', '--json',
            ],
            env=env,
        )
        self.assertEqual(other_project.returncode, 0, other_project.stderr)
        other_project_id = json.loads(other_project.stdout)['id']

        # Act
        listed = _run_scoped_forgetful(
            ['tools', 'list', '--category', 'memory', '--local', '--json'], env=env,
        )
        info = _run_scoped_forgetful(
            ['tools', 'info', 'query_memory', '--local', '--json'], env=env,
        )
        m1 = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'Herdr CLI memory convention',
                    'content': 'Always pass project_ids from FACTORY_FORGETFUL_PROJECT_ID.',
                    'context': 'Keeps local SQLite and server recall scoped to one Factory.',
                    'keywords': ['herdr', 'project_ids', 'forgetful'],
                    'tags': ['convention', 'herdr'],
                    'importance': 8,
                    'project_ids': [int(env['FACTORY_FORGETFUL_PROJECT_ID'])],
                }),
                '--local', '--json',
            ],
            env=env,
        )
        m2 = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'Deployment freeze window',
                    'content': 'Skip production releases during Friday maintenance windows.',
                    'context': 'Prevents weekend rollback incidents across repositories.',
                    'keywords': ['deployment', 'release', 'window'],
                    'tags': ['deployment', 'policy'],
                    'importance': 8,
                    'project_ids': [int(env['FACTORY_FORGETFUL_PROJECT_ID'])],
                }),
                '--local', '--json',
            ],
            env=env,
        )
        m_other = _run_scoped_forgetful(
            [
                'call', 'create_memory', '--args',
                json.dumps({
                    'title': 'Unrelated project memory convention',
                    'content': 'Other project FACTORY_FORGETFUL_PROJECT_ID note.',
                    'context': 'Must be excluded by project_ids filter.',
                    'keywords': ['herdr', 'project_ids'],
                    'tags': ['other'],
                    'importance': 8,
                    'project_ids': [other_project_id],
                }),
                '--local', '--json',
            ],
            env=env,
        )

        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(info.returncode, 0, info.stderr)
        self.assertEqual(m1.returncode, 0, m1.stderr)
        self.assertEqual(m2.returncode, 0, m2.stderr)
        self.assertEqual(m_other.returncode, 0, m_other.stderr)

        id_1 = json.loads(m1.stdout)['id']
        id_2 = json.loads(m2.stdout)['id']
        id_other = json.loads(m_other.stdout)['id']

        recalled = _run_scoped_forgetful(
            [
                'call', 'query_memory', '--args',
                json.dumps({
                    'query': 'FACTORY_FORGETFUL_PROJECT_ID convention',
                    'query_context': 'Planning new feature with scoped memory recall',
                    'k': 5,
                    'project_ids': [int(env['FACTORY_FORGETFUL_PROJECT_ID'])],
                    'strict_project_filter': True,
                }),
                '--local', '--json',
            ],
            env=env,
        )
        fetched = _run_scoped_forgetful(
            ['call', 'get_memory', '--args', json.dumps({'memory_id': id_1}), '--local', '--json'],
            env=env,
        )
        updated = _run_scoped_forgetful(
            [
                'call', 'update_memory', '--args',
                json.dumps({'memory_id': id_1, 'importance': 9}),
                '--local', '--json',
            ],
            env=env,
        )
        linked = _run_scoped_forgetful(
            [
                'call', 'link_memories', '--args',
                json.dumps({'memory_id': id_1, 'related_ids': [id_2]}),
                '--local', '--json',
            ],
            env=env,
        )
        fetched_after_link = _run_scoped_forgetful(
            ['call', 'get_memory', '--args', json.dumps({'memory_id': id_1}), '--local', '--json'],
            env=env,
        )

        # Assert
        for proc in (recalled, fetched, updated, linked, fetched_after_link):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        names = {
            item['name'] for item in json.loads(listed.stdout)['tools_by_category']['memory']
        }
        self.assertTrue(
            {'query_memory', 'get_memory', 'create_memory', 'update_memory', 'link_memories'}
            <= names,
        )
        self.assertEqual(json.loads(info.stdout)['name'], 'query_memory')
        recalled_ids = [item['id'] for item in json.loads(recalled.stdout)['primary_memories']]
        self.assertIn(id_1, recalled_ids)
        self.assertNotIn(id_other, recalled_ids)
        self.assertEqual(json.loads(fetched.stdout)['project_ids'], [project_id])
        self.assertEqual(json.loads(updated.stdout)['importance'], 9)
        self.assertIn(id_2, json.loads(fetched_after_link.stdout)['linked_memory_ids'])


if __name__ == '__main__':
    unittest.main()
