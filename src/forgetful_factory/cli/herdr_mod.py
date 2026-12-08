"""Export the optional Forgetful Plans & Fleet herdr-app mod on explicit user request."""

from __future__ import annotations

import argparse
import os
import stat
import sys
import uuid
from pathlib import Path

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.printable import printable
from forgetful_factory.shared.resource_files import check_real_path
from forgetful_factory.shared.resources import resource_root

MOD_RESOURCE_SUBPATH = Path('herdr/mod/forgetful-factory')
MOD_FILES = ('mod.json', 'main.js')


def _read_bundled_mod_files() -> dict[str, bytes]:
    source_dir = resource_root() / MOD_RESOURCE_SUBPATH
    bundled: dict[str, bytes] = {}
    for name in MOD_FILES:
        source_file = source_dir / name
        if not source_file.is_file():
            raise FactoryError(f'Bundled herdr-app mod file is missing: {source_file}')
        bundled[name] = source_file.read_bytes()
    return bundled


def _ensure_safe_target_dir(target_dir: Path) -> None:
    check_real_path(target_dir)
    if target_dir.exists() and not target_dir.is_dir():
        raise FactoryError(f'Export destination must be a directory: {target_dir}')
    for name in MOD_FILES:
        file_path = target_dir / name
        check_real_path(file_path)
        if file_path.exists() and not file_path.is_file():
            raise FactoryError(f'Export target must be a regular file: {file_path}')


def _read_existing_file(path: Path) -> bytes | None:
    if not path.exists():
        return None
    descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(descriptor, 'rb') as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise FactoryError(f'Export target must be a regular file: {path}')
        return stream.read()


def _write_atomic(directory_fd: int, filename: str, payload: bytes) -> None:
    temporary = f'.{filename}.{uuid.uuid4().hex}.tmp'
    descriptor = os.open(
        temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644,
        dir_fd=directory_fd,
    )
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, filename, src_dir_fd=directory_fd, dst_dir_fd=directory_fd)
        os.fsync(directory_fd)
    finally:
        try:
            os.unlink(temporary, dir_fd=directory_fd)
        except FileNotFoundError:
            pass


def export_herdr_mod(destination: Path, *, force: bool = False) -> Path:
    """Export the bundled herdr-app mod files into an explicit destination directory."""
    target_dir = Path(destination).absolute()
    _ensure_safe_target_dir(target_dir)
    bundled = _read_bundled_mod_files()

    modified: list[str] = []
    pending_writes: dict[str, bytes] = {}
    for name, payload in bundled.items():
        existing = _read_existing_file(target_dir / name)
        if existing is None:
            pending_writes[name] = payload
        elif existing != payload:
            if not force:
                modified.append(name)
            else:
                pending_writes[name] = payload
    if modified:
        raise FactoryError(
            'Refusing to overwrite modified herdr-app mod files in '
            f'{target_dir}: {", ".join(modified)}. Rerun with --force to overwrite.'
        )

    target_dir.mkdir(parents=True, exist_ok=True, mode=0o755)
    check_real_path(target_dir)
    directory_fd = os.open(target_dir, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for name, payload in pending_writes.items():
            check_real_path(target_dir / name)
            _write_atomic(directory_fd, name, payload)
    finally:
        os.close(directory_fd)
    return target_dir


def run_herdr_mod_command(export_dir: Path, *, force: bool = False) -> int:
    """Export the herdr-app mod and report the destination path."""
    exported = export_herdr_mod(export_dir.expanduser(), force=force)
    print(f'Exported herdr-app mod to {exported}')
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='forgetful-factory herdr-mod',
        description='Export the optional Forgetful Plans & Fleet mod for herdr-app.',
    )
    parser.add_argument(
        '--export', type=Path, required=True, metavar='DIR',
        help='Explicit destination directory for the herdr-app mod files',
    )
    parser.add_argument(
        '--force', action='store_true',
        help='Overwrite existing modified mod files in the export directory',
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for exporting the optional herdr-app mod."""
    args = _build_parser().parse_args(argv)
    try:
        return run_herdr_mod_command(args.export, force=args.force)
    except (FactoryError, OSError) as error:
        print(f'Error: {printable(str(error))}', file=sys.stderr)
        return 1
