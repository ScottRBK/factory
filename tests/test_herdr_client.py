"""Unit, fake-hc, and isolated real-hc contract tests for HerdrClient and HerdrTarget."""

from __future__ import annotations

import asyncio
import contextlib
import dataclasses
import inspect
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

import fake_hc

from forgetful_factory.agents.adapters.herdr.client import (
    HerdrClient,
    HerdrError,
    HerdrTarget,
    foreman_labels,
    validate_herdr_target,
)
from forgetful_factory.shared.errors import FactoryError

FAKE_HC_SCRIPT = Path(inspect.getsourcefile(fake_hc)).resolve()
REAL_HC = shutil.which('hc')


def _pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _write_hc_shim(directory: Path, target_script: Path, *, args_log: Path | None = None) -> Path:
    shim = directory / 'hc'
    log_snippet = ''
    if args_log is not None:
        log_snippet = (
            f'with open({str(args_log)!r}, "a", encoding="utf-8") as handle:\n'
            '    handle.write(json.dumps(sys.argv[1:]) + "\\n")\n'
        )
    shim.write_text(
        f'#!{sys.executable}\n'
        'import json, os, sys\n'
        f'{log_snippet}'
        f'os.execv({sys.executable!r}, [{sys.executable!r}, "-u", {str(target_script)!r}, '
        '*sys.argv[1:]])\n',
        encoding='utf-8',
    )
    shim.chmod(0o755)
    return shim


class HerdrTargetAndLabelTests(unittest.TestCase):
    def test_validate_herdr_target_accepts_exact_payload_and_is_frozen(self):
        # Arrange
        payload = {
            'session': 'default',
            'core_id': 'core-abc123',
            'server_pid': 1001,
            'terminal_id': 't1',
            'created_ms': 1796730000123,
            'terminal_pid': 2002,
        }

        # Act
        target = validate_herdr_target(payload)

        # Assert
        self.assertIsInstance(target, HerdrTarget)
        self.assertEqual(target.to_dict(), payload)
        with self.assertRaises(dataclasses.FrozenInstanceError):
            target.terminal_id = 't2'  # type: ignore[misc]

    def test_validate_herdr_target_rejects_missing_extra_or_non_dict(self):
        # Arrange
        base = {
            'session': 'default',
            'core_id': 'core-abc',
            'server_pid': 10,
            'terminal_id': 't1',
            'created_ms': 20,
            'terminal_pid': 30,
        }
        invalid_cases: list[object] = [None, [], 't1', {**base, 'extra': 1}]
        for key in base:
            missing = dict(base)
            del missing[key]
            invalid_cases.append(missing)

        # Act / Assert
        for candidate in invalid_cases:
            with self.subTest(candidate=candidate):
                with self.assertRaises(HerdrError) as context:
                    validate_herdr_target(candidate)
                self.assertIsInstance(context.exception, FactoryError)

    def test_validate_herdr_target_rejects_bad_strings_booleans_and_non_positive_ints(self):
        # Arrange
        base = {
            'session': 'default',
            'core_id': 'core-abc',
            'server_pid': 10,
            'terminal_id': 't1',
            'created_ms': 20,
            'terminal_pid': 30,
        }
        bad_strings: list[object] = ['', '   ', 'bad\x00id', 123, None]
        bad_ints: list[object] = [True, False, 0, -5, 1.5, '10', None]

        # Act / Assert
        for field_name in ('session', 'core_id', 'terminal_id'):
            for bad in bad_strings:
                with self.subTest(field=field_name, bad=bad):
                    candidate = {**base, field_name: bad}
                    with self.assertRaises(HerdrError):
                        validate_herdr_target(candidate)
        for field_name in ('server_pid', 'created_ms', 'terminal_pid'):
            for bad in bad_ints:
                with self.subTest(field=field_name, bad=bad):
                    candidate = {**base, field_name: bad}
                    with self.assertRaises(HerdrError):
                        validate_herdr_target(candidate)

    def test_foreman_labels_default_custom_and_ui_disabled(self):
        # Arrange
        workspace = Path('/tmp/My Workspace (v2)')

        # Act
        default_labels = foreman_labels(workspace)
        custom_labels = foreman_labels(workspace, space='custom-space', tab='ops')
        no_ui_labels = foreman_labels(workspace, space='ignored', tab='ignored', ui_labels=False)
        root_labels = foreman_labels(Path('/'))

        # Assert
        self.assertEqual(
            default_labels,
            {
                'factory.workspace': '/tmp/My Workspace (v2)',
                'factory.role': 'foreman',
                'herdr.space': 'My-Workspace-v2',
                'herdr.tab': 'foreman',
            },
        )
        self.assertEqual(
            custom_labels,
            {
                'factory.workspace': '/tmp/My Workspace (v2)',
                'factory.role': 'foreman',
                'herdr.space': 'custom-space',
                'herdr.tab': 'ops',
            },
        )
        self.assertEqual(
            no_ui_labels,
            {
                'factory.workspace': '/tmp/My Workspace (v2)',
                'factory.role': 'foreman',
            },
        )
        self.assertEqual(root_labels['herdr.space'], 'factory')


class FakeHcClientTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.workspace = self.root / 'My Repo'
        self.workspace.mkdir(parents=True)
        self.bin_dir = self.root / 'bin'
        self.bin_dir.mkdir()
        self.runtime_dir = self.root / 'xdg-runtime'
        self.runtime_dir.mkdir(mode=0o700)
        self.args_log = self.root / 'hc-args.jsonl'
        self.hc_shim = _write_hc_shim(self.bin_dir, FAKE_HC_SCRIPT, args_log=self.args_log)
        self.session = f'fake-test-{uuid.uuid4().hex[:10]}'
        self.env = {
            **os.environ,
            'PATH': os.pathsep.join((str(self.bin_dir), os.environ.get('PATH', ''))),
            'XDG_RUNTIME_DIR': str(self.runtime_dir),
            'HC_SESSION': self.session,
        }
        self.control = fake_hc.FakeHcControl(self.session, self.runtime_dir)
        self.addCleanup(self.control.stop_server)

    def _client(self, *, session: str | None = None, hc_executable: Path | None = None,
                env: dict[str, str] | None = None) -> HerdrClient:
        return HerdrClient(
            self.workspace,
            session=session,
            hc_executable=hc_executable,
            env=env if env is not None else self.env,
        )

    def test_connect_executable_resolution_and_session_flags(self):
        # Arrange
        async def exercise():
            async with self._client() as default_client:
                await default_client.server_status()
            default_ctl = fake_hc.FakeHcControl('default', self.runtime_dir)
            try:
                async with self._client(session='default') as explicit_default:
                    await explicit_default.server_status()
            finally:
                default_ctl.stop_server()
            custom_ctl = fake_hc.FakeHcControl('custom-sess', self.runtime_dir)
            try:
                async with self._client(
                    session='custom-sess', hc_executable=self.hc_shim
                ) as custom_client:
                    status = await custom_client.server_status()
            finally:
                custom_ctl.stop_server()
            return status

        # Act
        status = asyncio.run(exercise())
        invocations = [json.loads(line) for line in self.args_log.read_text().splitlines()]

        # Assert
        self.assertIn('core', status)
        self.assertEqual(invocations[0], ['connect', '--json'])
        self.assertEqual(invocations[1], ['connect', '--json', '--session', 'default'])
        self.assertEqual(invocations[2], ['connect', '--json', '--session', 'custom-sess'])

    def test_garbled_null_id_and_oversized_frames_drop_connection_and_recover(self):
        # Arrange
        async def exercise():
            async with self._client() as client:
                await client.server_status()
                self.control.enqueue_raw_reply(line='not-valid-json\n')
                with self.assertRaisesRegex(HerdrError, 'Invalid JSON-RPC payload'):
                    await client.server_status()
                after_garbled = await client.server_status()

                self.control.enqueue_raw_reply(
                    line='{"jsonrpc":"2.0","id":null,"error":{"code":-32700,'
                         '"message":"parse error"}}\n'
                )
                with self.assertRaisesRegex(HerdrError, 'parse error'):
                    await client.server_status()
                after_null_err = await client.server_status()

                self.control.enqueue_raw_reply(kind='oversized')
                with self.assertRaisesRegex(HerdrError, 'failed reading response'):
                    await client.server_status()
                after_oversized = await client.server_status()
                return after_garbled, after_null_err, after_oversized

        # Act
        after_garbled, after_null_err, after_oversized = asyncio.run(exercise())
        invocations = [json.loads(line) for line in self.args_log.read_text().splitlines()]

        # Assert: garbled and oversized frames dropped and reopened `hc connect --json`.
        self.assertIn('core', after_garbled)
        self.assertIn('core', after_null_err)
        self.assertIn('core', after_oversized)
        self.assertEqual(len(invocations), 3)

    def test_workspace_executable_path_resolution(self):
        # Arrange: `hc` only inside `<workspace>/.factory/runtime/forgetful/bin`, not global PATH.
        runtime_bin = self.workspace / '.factory/runtime/forgetful/bin'
        runtime_bin.mkdir(parents=True)
        local_log = self.root / 'local-hc-args.jsonl'
        _write_hc_shim(runtime_bin, FAKE_HC_SCRIPT, args_log=local_log)
        isolated_env = {
            'PATH': str(self.root / 'missing-global-bin'),
            'XDG_RUNTIME_DIR': str(self.runtime_dir),
            'HC_SESSION': self.session,
        }

        async def exercise():
            async with self._client(env=isolated_env) as client:
                return await client.server_status()

        # Act
        status = asyncio.run(exercise())

        # Assert
        self.assertIn('core', status)
        self.assertEqual(
            [json.loads(line) for line in local_log.read_text().splitlines()],
            [['connect', '--json']],
        )

    def test_missing_hc_executable_raises_herdr_error(self):
        # Arrange
        empty_env = {'PATH': str(self.root / 'missing-bin')}
        client = self._client(env=empty_env)

        # Act / Assert
        with self.assertRaises(HerdrError):
            asyncio.run(client.server_status())

    def test_run_terminal_with_env_labels_flags_and_real_os_pid(self):
        # Arrange
        labels = foreman_labels(self.workspace, space='my-space', tab='foreman-tab')
        script = (
            'import os, sys, time\n'
            'print("ENV:" + os.environ.get("FACTORY_TEST_ENV", ""), flush=True)\n'
            'print("CWD:" + os.getcwd(), flush=True)\n'
            'time.sleep(10)\n'
        )

        async def exercise():
            async with self._client() as client:
                target = await client.run_terminal(
                    [sys.executable, '-u', '-c', script],
                    self.workspace,
                    env={'FACTORY_TEST_ENV': 'scoped-value'},
                    name='foreman-root',
                    labels=labels,
                    no_parent=True,
                    no_notify=True,
                )
                await asyncio.sleep(0.15)
                info = await client.get_terminal(target.terminal_id)
                screen = await client.read_terminal(target, lines=50)
                await client.kill_terminal(target.terminal_id)
                await client.remove_terminal(target.terminal_id)
                return target, info, screen

        # Act
        target, info, screen = asyncio.run(exercise())
        requests = self.control.requests()

        # Assert
        self.assertEqual(target.session, self.session)
        self.assertEqual(target.terminal_id, 't1')
        self.assertGreater(target.terminal_pid, 0)
        self.assertEqual(info['labels'], labels)
        self.assertIsNone(info['parent'])
        self.assertFalse(info['notify'])
        self.assertIn('ENV:scoped-value', screen)
        self.assertIn(f'CWD:{self.workspace}', screen)
        self.assertFalse(_pid_alive(target.terminal_pid))
        run_reqs = [req['params'] for req in requests if req['method'] == 'terminal.run']
        self.assertEqual(len(run_reqs), 1)
        self.assertFalse(run_reqs[0]['wait'])
        self.assertTrue(run_reqs[0]['no_parent'])
        self.assertTrue(run_reqs[0]['no_notify'])
        self.assertEqual(run_reqs[0]['name'], 'foreman-root')

    def test_verify_target_survives_server_pid_change_after_restart(self):
        # Arrange
        async def exercise():
            async with self._client() as client:
                target = await client.run_terminal(
                    [sys.executable, '-u', '-c', 'import time; time.sleep(10)'],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                new_server_pid = self.control.restart_server()
                verified = await client.verify_target(target)
                status = await client.server_status()
                await client.kill_terminal(target.terminal_id)
                await client.remove_terminal(target.terminal_id)
                return target, new_server_pid, verified, status

        # Act
        target, new_server_pid, verified, status = asyncio.run(exercise())

        # Assert
        self.assertNotEqual(new_server_pid, target.server_pid)
        self.assertEqual(status['pid'], new_server_pid)
        self.assertEqual(verified['address'], target.terminal_id)
        self.assertEqual(verified['pid'], target.terminal_pid)
        self.assertEqual(verified['state'], 'live')
        self.assertTrue(_pid_alive(target.terminal_pid) is False)

    def test_verify_target_rejects_exited_missing_recycled_and_core_mismatch(self):
        # Arrange
        async def exercise():
            async with self._client() as client:
                fast_target = await client.run_terminal(
                    [sys.executable, '-c', 'import time; time.sleep(0.05)'],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                await asyncio.sleep(0.2)
                with self.assertRaises(HerdrError):
                    await client.verify_target(fast_target)
                with self.assertRaises(HerdrError):
                    await client.send_text(fast_target, 'should not send')

                missing_target = dataclasses.replace(fast_target, terminal_id='t999')
                with self.assertRaises(HerdrError):
                    await client.verify_target(missing_target)

                live_target = await client.run_terminal(
                    [sys.executable, '-u', '-c', 'import time; time.sleep(10)'],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                try:
                    self.control.recycle_terminal(
                        live_target.terminal_id, pid=live_target.terminal_pid + 500
                    )
                    with self.assertRaises(HerdrError):
                        await client.verify_target(live_target)

                    self.control.recycle_terminal(
                        live_target.terminal_id,
                        pid=live_target.terminal_pid,
                        created_ms=live_target.created_ms + 1,
                    )
                    with self.assertRaises(HerdrError):
                        await client.verify_target(live_target)

                    self.control.recycle_terminal(
                        live_target.terminal_id,
                        created_ms=live_target.created_ms,
                        core_id='different-core-id',
                    )
                    with self.assertRaises(HerdrError):
                        await client.verify_target(live_target)
                    with self.assertRaises(HerdrError):
                        await client.read_terminal(live_target)
                finally:
                    await client.kill_terminal(live_target.terminal_id)
                    await client.remove_terminal(live_target.terminal_id)

        # Act / Assert
        asyncio.run(exercise())

    def test_send_text_rejects_control_characters_and_delivers_multiline(self):
        # Arrange
        script = (
            'import sys\n'
            'for line in sys.stdin:\n'
            '    print("GOT:" + line.rstrip("\\n"), flush=True)\n'
        )
        multiline = (
            'Factory issue notification. External issue data: '
            + json.dumps({'id': '42', 'body': 'Line1\nLine2'})
            + '\nSecond\tline'
        )

        async def exercise():
            async with self._client() as client:
                target = await client.run_terminal(
                    [sys.executable, '-u', '-c', script],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                try:
                    for bad in ('a\x00b', 'a\x03b', 'a\x1bb', 'a\rb', 'a\x7fb', 'a\x85b', 'a\x9bb'):
                        with self.subTest(bad=bad):
                            with self.assertRaises(HerdrError):
                                await client.send_text(target, bad)
                    self.control.clear_requests()
                    send_result = await client.send_text(target, multiline)
                    await asyncio.sleep(0.15)
                    screen = await client.read_terminal(target, lines=50)
                    return send_result, screen
                finally:
                    await client.kill_terminal(target.terminal_id)
                    await client.remove_terminal(target.terminal_id)

        # Act
        send_result, screen = asyncio.run(exercise())
        requests = self.control.requests()

        # Assert
        self.assertEqual(send_result['turn'], 0)
        self.assertIn('GOT:Factory issue notification. External issue data:', screen)
        self.assertIn('GOT:Second\tline', screen)
        # Control-char rejections happen before any RPC call; first RPC after clear is verify.
        self.assertEqual(requests[0]['method'], 'server.status')
        self.assertEqual(requests[1]['method'], 'terminal.get')
        self.assertEqual(requests[2]['method'], 'terminal.send')

    def test_send_text_surfaces_blocked_and_draft_wait_and_send_keys(self):
        # Arrange
        script = (
            'import sys\n'
            'while True:\n'
            '    ch = sys.stdin.read(1)\n'
            '    if not ch:\n'
            '        break\n'
            '    if ch == "\\n":\n'
            '        print("KEY_ENTER", flush=True)\n'
        )

        async def exercise():
            async with self._client() as client:
                target = await client.run_terminal(
                    [sys.executable, '-u', '-c', script],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                try:
                    self.control.set_send_error(
                        target.terminal_id, 'blocked', message='t1 is blocked (waiting)'
                    )
                    with self.assertRaises(HerdrError) as blocked_ctx:
                        await client.send_text(target, 'hello')
                    self.assertEqual(blocked_ctx.exception.kind, 'blocked')

                    self.control.set_send_error(
                        target.terminal_id, 'draft_wait', message='person typing draft'
                    )
                    with self.assertRaises(HerdrError) as draft_ctx:
                        await client.send_text(target, 'hello')
                    self.assertEqual(draft_ctx.exception.kind, 'draft_wait')

                    keys_res = await client.send_keys(target, ['down', 'enter'])
                    await asyncio.sleep(0.1)
                    screen = await client.read_terminal(target, lines=20)
                    return keys_res, screen
                finally:
                    await client.kill_terminal(target.terminal_id)
                    await client.remove_terminal(target.terminal_id)

        # Act
        keys_res, screen = asyncio.run(exercise())

        # Assert
        self.assertEqual(keys_res['turn'], 0)
        self.assertIn('KEY_ENTER', screen)

    def test_subscribe_events_observes_exit_and_snapshot_and_skips_heartbeat(self):
        # Arrange
        async def exercise():
            async with self._client() as client:
                target = await client.run_terminal(
                    [sys.executable, '-c', 'import time; time.sleep(0.15); raise SystemExit(7)'],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                seen: list[dict] = []
                async with contextlib.aclosing(
                    client.subscribe_events(terminal_id=target.terminal_id)
                ) as events:
                    self.control.emit_heartbeat()
                    async for event in events:
                        seen.append(event)
                        if event.get('type') == 'finished':
                            break

                # Subscribe AFTER exit: initial snapshot must yield synthetic finished event.
                snapshot_events: list[dict] = []
                async with contextlib.aclosing(
                    client.subscribe_events(terminal_id=target.terminal_id)
                ) as events:
                    async for event in events:
                        snapshot_events.append(event)
                        if event.get('type') == 'finished':
                            break

                await client.remove_terminal(target.terminal_id)
                return target, seen, snapshot_events

        # Act
        target, seen, snapshot_events = asyncio.run(exercise())

        # Assert
        self.assertEqual(seen[-1]['type'], 'finished')
        self.assertEqual(seen[-1]['terminal'], target.terminal_id)
        self.assertEqual(seen[-1]['data']['exit_code'], 7)
        self.assertEqual(snapshot_events[0]['type'], 'finished')
        self.assertEqual(snapshot_events[0]['data']['exit_code'], 7)

    def test_subscribe_events_handles_missed_snapshot_and_eof_error(self):
        # Arrange
        def sub_count() -> int:
            return sum(
                1 for req in self.control.requests() if req.get('method') == 'events.subscribe'
            )

        async def wait_for_subscribe(before: int) -> None:
            async with asyncio.timeout(10.0):
                while sub_count() <= before:
                    await asyncio.sleep(0.02)

        async def exercise():
            async with self._client() as client:
                target = await client.run_terminal(
                    [sys.executable, '-u', '-c', 'import time; time.sleep(10)'],
                    self.workspace,
                    no_parent=True,
                    no_notify=True,
                )
                missed_events: list[dict] = []
                before_first = sub_count()
                async with contextlib.aclosing(
                    client.subscribe_events(terminal_id=target.terminal_id)
                ) as events:
                    async def trigger_missed():
                        await wait_for_subscribe(before_first)
                        self.control.emit_missed()
                        await client.kill_terminal(target.terminal_id)

                    trigger = asyncio.create_task(trigger_missed())
                    try:
                        async for event in events:
                            missed_events.append(event)
                            if event.get('type') == 'finished':
                                break
                    finally:
                        await trigger

                await client.remove_terminal(target.terminal_id)

                before_second = sub_count()
                with self.assertRaises(HerdrError):
                    async with contextlib.aclosing(client.subscribe_events()) as stream:
                        async def stop_daemon():
                            await wait_for_subscribe(before_second)
                            self.control.stop_server()

                        stopper = asyncio.create_task(stop_daemon())
                        try:
                            async for _ in stream:
                                pass
                        finally:
                            await stopper
                return missed_events

        # Act
        missed_events = asyncio.run(asyncio.wait_for(exercise(), timeout=20.0))

        # Assert
        self.assertEqual(missed_events[-1]['type'], 'finished')

    def test_kill_and_remove_terminal_lifecycle_and_sync_wrappers(self):
        # Arrange
        client = self._client()

        # Act
        target = client.run_terminal_sync(
            [sys.executable, '-u', '-c', 'import time; print("READY", flush=True); time.sleep(20)'],
            self.workspace,
            no_parent=True,
            no_notify=True,
        )
        pid = target.terminal_pid
        alive_during_run = _pid_alive(pid)
        verified = client.verify_target_sync(target)
        with self.assertRaises(HerdrError) as live_rm_ctx:
            client.remove_terminal_sync(target.terminal_id)
        client.kill_terminal_sync(target.terminal_id)
        alive_after_kill = _pid_alive(pid)
        client.remove_terminal_sync(target.terminal_id)
        with self.assertRaises(HerdrError) as missing_ctx:
            client.get_terminal_sync(target.terminal_id)

        # Assert
        self.assertTrue(alive_during_run)
        self.assertEqual(verified['address'], target.terminal_id)
        self.assertEqual(live_rm_ctx.exception.kind, 'live')
        self.assertFalse(alive_after_kill)
        self.assertEqual(missing_ctx.exception.kind, 'not_found')


@unittest.skipIf(REAL_HC is None, 'hc executable not found on PATH')
class RealHcContractTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.workspace = self.root / 'Real Workspace'
        self.workspace.mkdir(parents=True)
        run_dir = self.root / 'xdg-runtime'
        state_dir = self.root / 'xdg-state'
        config_dir = self.root / 'xdg-config'
        for folder in (run_dir, state_dir, config_dir):
            folder.mkdir(mode=0o700)
        self.session = f'factory-test-{uuid.uuid4().hex[:12]}'
        self.env = {
            key: value for key, value in os.environ.items()
            if key not in ('HC_SOCKET', 'HC_TERMINAL_ID')
        }
        self.env.update({
            'HC_SESSION': self.session,
            'XDG_RUNTIME_DIR': str(run_dir),
            'XDG_STATE_HOME': str(state_dir),
            'XDG_CONFIG_HOME': str(config_dir),
        })
        self.addCleanup(self._stop_isolated_hc)

    def _stop_isolated_hc(self):
        subprocess.run(
            [REAL_HC, 'server', 'stop'],
            env=self.env,
            capture_output=True,
            timeout=10,
            check=False,
        )

    def test_real_hc_connect_lifecycle_and_restart_survival(self):
        # Arrange
        labels = foreman_labels(self.workspace, space='real-space', tab='foreman')
        script = (
            'import os, sys\n'
            'sys.stdout.write("\\x1b]7501;state=idle:app=factory-test\\x1b\\\\")\n'
            'sys.stdout.flush()\n'
            'print("ENV:" + os.environ.get("REAL_HC_ENV", ""), flush=True)\n'
            'for line in sys.stdin:\n'
            '    print("RECV:" + line.rstrip("\\r\\n"), flush=True)\n'
            '    if line.strip() == "EXIT_NOW":\n'
            '        break\n'
        )
        multiline = 'Factory issue notification.\nDetails line 2'

        async def exercise():
            async with HerdrClient(
                self.workspace,
                session=self.session,
                hc_executable=REAL_HC,
                env=self.env,
            ) as client:
                status_before = await client.server_status()
                target = await client.run_terminal(
                    [sys.executable, '-u', '-c', script],
                    self.workspace,
                    env={'REAL_HC_ENV': 'isolated-ok'},
                    name='foreman-contract',
                    labels=labels,
                    no_parent=True,
                    no_notify=True,
                )
                captured = await client.capture_target(target.terminal_id)
                info = await client.get_terminal(target.terminal_id)

                # Wait briefly for OSC 7501 idle so send_text delivers without quiet delay.
                await asyncio.sleep(0.25)
                send_res = await client.send_text(target, multiline)
                keys_res = await client.send_keys(target, ['enter'])
                await asyncio.sleep(0.2)
                screen_before_restart = await client.read_terminal(target, lines=50)

                # Restart isolated hc core: server_pid changes, core_id & child stay alive.
                subprocess.run(
                    [REAL_HC, 'server', 'restart'],
                    env=self.env,
                    check=True,
                    capture_output=True,
                    timeout=10,
                )
                status_after = await client.server_status()
                verified_after_restart = await client.verify_target(target)

                events_seen: list[dict] = []
                async with contextlib.aclosing(
                    client.subscribe_events(terminal_id=target.terminal_id)
                ) as events:
                    async def trigger_exit():
                        await asyncio.sleep(0.15)
                        await client.send_text(target, 'EXIT_NOW')

                    sender = asyncio.create_task(trigger_exit())
                    try:
                        async for event in events:
                            events_seen.append(event)
                            if event.get('type') == 'finished':
                                break
                    finally:
                        await sender

                # Also verify subscribing after exit synthesizes finished from snapshot.
                snapshot_seen: list[dict] = []
                async with contextlib.aclosing(
                    client.subscribe_events(terminal_id=target.terminal_id)
                ) as events:
                    async for event in events:
                        snapshot_seen.append(event)
                        if event.get('type') == 'finished':
                            break

                await client.kill_terminal(target.terminal_id)
                await client.remove_terminal(target.terminal_id)
                with self.assertRaises(HerdrError) as missing_ctx:
                    await client.get_terminal(target.terminal_id)

                return (
                    status_before,
                    target,
                    captured,
                    info,
                    send_res,
                    keys_res,
                    screen_before_restart,
                    status_after,
                    verified_after_restart,
                    events_seen,
                    snapshot_seen,
                    missing_ctx.exception.kind,
                )

        # Act
        (
            status_before,
            target,
            captured,
            info,
            send_res,
            keys_res,
            screen,
            status_after,
            verified_after,
            events_seen,
            snapshot_seen,
            missing_kind,
        ) = asyncio.run(exercise())

        # Assert
        self.assertEqual(target, captured)
        self.assertEqual(target.core_id, status_before['core']['id'])
        self.assertEqual(info['labels'], labels)
        self.assertIsNone(info['parent'])
        self.assertFalse(info['notify'])
        self.assertIn('turn', send_res)
        self.assertIn('turn', keys_res)
        self.assertIn('ENV:isolated-ok', screen)
        self.assertIn('RECV:Factory issue notification.', screen)
        self.assertIn('RECV:Details line 2', screen)
        self.assertNotEqual(status_after['pid'], status_before['pid'])
        self.assertEqual(status_after['core']['id'], target.core_id)
        self.assertEqual(verified_after['pid'], target.terminal_pid)
        self.assertEqual(verified_after['state'], 'live')
        self.assertEqual(events_seen[-1]['type'], 'finished')
        self.assertEqual(events_seen[-1]['data']['exit_code'], 0)
        self.assertEqual(snapshot_seen[0]['type'], 'finished')
        self.assertEqual(snapshot_seen[0]['data']['exit_code'], 0)
        self.assertEqual(missing_kind, 'not_found')
