"""The watch log: each line the watch shows, with its time, and the trace of each error."""
import logging
import sys
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

from forgetful_factory.factory.adapters.watch_status import private_watch_directory
from forgetful_factory.shared.printable import printable

# A new file each day. Today's file and the 2 before it make 3 days.
KEPT_DAYS = 3


class _Handler(TimedRotatingFileHandler):
    def handleError(self, record: logging.LogRecord) -> None:
        # Logging calls this inside its `except`. Give the write error to the caller; logging
        # would print a trace for each line.
        raise sys.exception()


class _PrintableFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return printable(super().format(record))


class WatchLog:
    """Writes to `.factory/runtime/watch/watch.log`; only the owner can open that folder.

    A failed write raises OSError.
    """

    def __init__(self, workspace: Path):
        path = private_watch_directory(workspace) / 'watch.log'
        self._handler = _Handler(path, when='midnight', backupCount=KEPT_DAYS - 1,
                                 encoding='utf-8')
        self._handler.setFormatter(_PrintableFormatter('%(asctime)s %(levelname)s %(message)s'))

    def info(self, text: str) -> None:
        self._write(logging.INFO, text)

    def warning(self, text: str) -> None:
        self._write(logging.WARNING, text)

    def error(self, text: str, error: BaseException | None = None) -> None:
        self._write(logging.ERROR, text, error)

    def close(self) -> None:
        self._handler.close()

    def _write(self, level: int, text: str, error: BaseException | None = None) -> None:
        trace = None if error is None else (type(error), error, error.__traceback__)
        self._handler.handle(logging.makeLogRecord({
            'msg': text, 'levelno': level, 'levelname': logging.getLevelName(level),
            'exc_info': trace}))
