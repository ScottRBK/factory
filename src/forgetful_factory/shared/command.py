import subprocess

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.watch_stop import check_watch_stop


class CommandFailed(FactoryError):
    """The command ran but failed or did not finish; callers can read what it wrote to stderr."""

    def __init__(self, message: str, *, stderr: str = '', timed_out: bool = False):
        super().__init__(message)
        self.stderr = stderr
        self.timed_out = timed_out


def run_command(arguments: list[str], *, timeout: float = 30,
                env: dict[str, str] | None = None, stdin: int | None = None) -> str:
    check_watch_stop()
    try:
        result = subprocess.run(arguments, capture_output=True, text=True, timeout=timeout,
                                env=env, stdin=stdin)
    except FileNotFoundError as error:
        raise FactoryError(f'{arguments[0]} is missing; install it and add it to PATH.') from error
    except OSError as error:
        raise FactoryError(f'Cannot run {arguments[0]}: {error}; check executable permissions '
                           'and installation.') from error
    except subprocess.TimeoutExpired as error:
        raise CommandFailed(f'{arguments[0]} timed out after {timeout:g} seconds; '
                            'check access and retry.', timed_out=True) from error
    check_watch_stop()
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip() or 'command failed'
        raise CommandFailed(f'{arguments[0]} failed: {detail}', stderr=result.stderr)
    return result.stdout.removesuffix('\n')
