"""What a watch shows: each line goes to the screen and, when it can be opened, the watch log."""
import sys
from collections.abc import Callable
from contextlib import suppress
from pathlib import Path

from forgetful_factory.factory.adapters.watch_log import WatchLog
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.printable import printable


class WatchOutput:
    """The screen keeps its short text. Only the log gets times and error traces."""

    def __init__(self, workspace: Path):
        self.log: WatchLog | None = None
        try:
            self.log = WatchLog(workspace)
        except (FactoryError, OSError) as error:
            self.warn(f'watch log unavailable: {error}; watching continues without a log.')

    def say(self, message: str) -> None:
        print(message, flush=True)
        self._log(lambda log: log.info(message))

    def warn(self, message: str) -> None:
        text = 'Warning: ' + printable(message)
        print(text, file=sys.stderr, flush=True)
        self._log(lambda log: log.warning(text))

    def complain(self, message: str, error: BaseException | None = None) -> None:
        text = printable(message)
        print(text, file=sys.stderr, flush=True)
        self._log(lambda log: log.error(text, error))

    def pi(self, line: str) -> None:
        """A copy of a line AgentShell showed on the screen, such as a library warning."""
        self._log(lambda log: log.warning(line))

    def stopped(self, error: BaseException) -> None:
        """The command shows why the watch stopped; the log keeps it with its trace."""
        if isinstance(error, KeyboardInterrupt):
            self._log(lambda log: log.info(f'Watch interrupted. {error}'.strip()))
        else:
            self._log(lambda log: log.error(f'Watch stopped: {error}', error))

    def close(self) -> None:
        # Lines that come after this, such as a late AgentShell line, go to the screen only.
        log, self.log = self.log, None
        if log is not None:
            try:
                log.close()
            except OSError as error:
                self.warn(f'watch log failed: {error}; its last lines can be lost.')

    def _log(self, write: Callable[[WatchLog], None]) -> None:
        log = self.log
        if log is None:
            return
        try:
            write(log)
        except OSError as error:
            # The log must not stop the watch, for example when the disk is full.
            self.log = None
            with suppress(OSError):
                log.close()
            self.warn(f'watch log failed: {error}; watching continues without a log.')
