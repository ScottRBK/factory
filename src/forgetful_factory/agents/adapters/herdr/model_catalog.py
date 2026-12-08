"""Discover native models directly from supported agent CLIs without AgentShell."""
import argparse
import contextlib
import json
import os
import re
import signal
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.watch_stop import check_watch_stop

_PI_HEADER = ['provider', 'model', 'context', 'max-out', 'thinking', 'images']
_AGY_MODEL_ROW = re.compile(r'([a-z0-9][a-z0-9._-]*)\t+\S.*')
_AGY_EFFORTS = frozenset({'low', 'medium', 'high', 'xhigh', 'max'})
_CLAUDE_REQUEST_ID = 'factory-models'


def _terminate_group(process: subprocess.Popen, term_grace: float) -> None:
    with contextlib.suppress(ProcessLookupError):
        os.killpg(process.pid, signal.SIGTERM)
    try:
        process.wait(timeout=term_grace)
    except subprocess.TimeoutExpired:
        with contextlib.suppress(ProcessLookupError):
            os.killpg(process.pid, signal.SIGKILL)
        process.wait()
    for stream in (process.stdin, process.stdout, process.stderr):
        if stream is not None:
            with contextlib.suppress(OSError):
                stream.close()


def _run_discovery(
    command: list[str],
    cwd: Path,
    environment: Mapping[str, str],
    *,
    harness: str,
    term_grace: float,
    input_data: str | None = None,
    timeout: float = 30.0,
) -> tuple[int, str, str]:
    check_watch_stop()
    try:
        process = subprocess.Popen(
            command,
            cwd=os.path.abspath(cwd),
            env=dict(environment),
            text=True,
            stdin=subprocess.PIPE if input_data is not None else subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True,
        )
    except OSError as error:
        raise FactoryError(
            f'Cannot start {command[0]} for {harness} model discovery; '
            'check the configured executable.'
        ) from error
    try:
        stdout, stderr = process.communicate(input=input_data, timeout=timeout)
    except (subprocess.TimeoutExpired, KeyboardInterrupt) as error:
        _terminate_group(process, term_grace)
        if isinstance(error, KeyboardInterrupt):
            raise
        raise FactoryError(
            f'{harness} model discovery timed out after {timeout:g} seconds.'
        ) from error
    check_watch_stop()
    return process.returncode or 0, stdout or '', stderr or ''


def _parse_pi(stdout: str, stderr: str, returncode: int) -> list[str]:
    if returncode != 0 or stderr.strip():
        raise FactoryError(f'pi model discovery failed (exit {returncode}).')
    if stdout.startswith('No models available'):
        return []
    lines = [line for line in stdout.splitlines() if line]
    if not lines or re.split(r'\s{2,}', lines[0].strip()) != _PI_HEADER:
        raise FactoryError('Unexpected `pi --list-models` output.')
    models: list[str] = []
    for line in lines[1:]:
        columns = re.split(r'\s{2,}', line.strip())
        if len(columns) != len(_PI_HEADER):
            raise FactoryError('Unexpected `pi --list-models` output.')
        models.append(f'{columns[0]}/{columns[1]}')
    return list(dict.fromkeys(models))


def _extract_claude_model_values(models: object) -> list[str]:
    if not isinstance(models, list):
        raise FactoryError('Claude model discovery returned no model list.')
    values: list[str] = []
    for entry in models:
        value = entry.get('value') if isinstance(entry, dict) else None
        if not isinstance(value, str) or not value:
            raise FactoryError('Claude model discovery returned an invalid model entry.')
        values.append(value)
    return list(dict.fromkeys(values))


def _extract_claude_models(event: object) -> list[str] | None:
    if not isinstance(event, dict) or event.get('type') != 'control_response':
        return None
    response = event.get('response')
    if not isinstance(response, dict):
        raise FactoryError('Claude model discovery returned an invalid response.')
    if response.get('request_id') != _CLAUDE_REQUEST_ID:
        return None
    if response.get('subtype') != 'success':
        raise FactoryError('Claude model discovery request failed.')
    payload = response.get('response')
    models = payload.get('models', []) if isinstance(payload, dict) else None
    return _extract_claude_model_values(models)


def _parse_claude_code(stdout: str, _stderr: str, returncode: int) -> list[str]:
    if returncode != 0:
        raise FactoryError(f'claude_code model discovery failed (exit {returncode}).')
    for line in stdout.splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as error:
            raise FactoryError('Claude model discovery returned invalid JSON.') from error
        models = _extract_claude_models(event)
        if models is not None:
            return models
    raise FactoryError('Claude model discovery returned no initialization response.')


def _parse_codex(stdout: str, _stderr: str, returncode: int) -> list[str]:
    if returncode != 0:
        raise FactoryError(f'codex model discovery failed (exit {returncode}).')
    try:
        catalog = json.loads(stdout)
    except json.JSONDecodeError as error:
        raise FactoryError('Codex model discovery returned invalid JSON.') from error
    models = catalog.get('models') if isinstance(catalog, dict) else None
    if not isinstance(models, list):
        raise FactoryError('Codex model discovery returned no model catalog.')
    visible: list[str] = []
    for entry in models:
        if not isinstance(entry, dict):
            raise FactoryError('Codex model discovery returned an invalid model entry.')
        if entry.get('visibility') != 'list':
            continue
        slug = entry.get('slug')
        if not isinstance(slug, str) or not slug:
            raise FactoryError('Codex model discovery returned an invalid model entry.')
        visible.append(slug)
    return list(dict.fromkeys(visible))


def _parse_opencode(stdout: str, _stderr: str, returncode: int) -> list[str]:
    if returncode != 0:
        raise FactoryError(f'opencode model discovery failed (exit {returncode}).')
    return list(dict.fromkeys(line.strip() for line in stdout.splitlines() if line.strip()))


def _split_agy_effort(slug: str) -> str:
    base, _, suffix = slug.rpartition('-')
    return base if base and suffix in _AGY_EFFORTS else slug


def _parse_antigravity(stdout: str, _stderr: str, returncode: int) -> list[str]:
    if returncode != 0:
        raise FactoryError(f'antigravity model discovery failed (exit {returncode}).')
    slugs: list[str] = []
    for line in stdout.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        match = _AGY_MODEL_ROW.fullmatch(stripped)
        if match is None:
            raise FactoryError('Unexpected `agy models` output.')
        slugs.append(_split_agy_effort(match.group(1)))
    return list(dict.fromkeys(slugs))


_SPECS = {
    'pi': (['pi', '--no-approve', '--list-models'], None, _parse_pi),
    'claude_code': (
        [
            'claude', '--print', '--no-session-persistence',
            '--output-format', 'stream-json', '--verbose',
            '--input-format', 'stream-json', '--tools', '',
            '--permission-mode', 'dontAsk',
        ],
        json.dumps({
            'request_id': _CLAUDE_REQUEST_ID,
            'type': 'control_request',
            'request': {'subtype': 'initialize'},
        }) + '\n',
        _parse_claude_code,
    ),
    'codex': (['codex', 'debug', 'models'], None, _parse_codex),
    'opencode': (['opencode', 'models'], None, _parse_opencode),
    'antigravity': (['agy', 'models'], None, _parse_antigravity),
}


def list_native_models(
    harness: str,
    cwd: Path,
    environment: Mapping[str, str],
    *,
    term_grace: float = 3,
) -> list[str]:
    """List selectable native models for one harness using its own CLI."""
    spec = _SPECS.get(harness)
    if spec is None:
        raise FactoryError(f'Unsupported harness for native model catalog: {harness}')
    command, input_data, parser = spec
    env = dict(environment)
    if harness == 'opencode':
        env['PWD'] = os.path.abspath(cwd)
    returncode, stdout, stderr = _run_discovery(
        command, cwd, env, harness=harness, term_grace=term_grace, input_data=input_data,
    )
    return parser(stdout, stderr, returncode)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('harness', nargs='?', default='pi')
    parser.add_argument('--cwd', default='.')
    args = parser.parse_args(argv)
    try:
        models = list_native_models(args.harness, Path(os.path.abspath(args.cwd)), os.environ)
    except FactoryError as error:
        print(str(error), file=sys.stderr)
        return 1
    print(json.dumps(models))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
