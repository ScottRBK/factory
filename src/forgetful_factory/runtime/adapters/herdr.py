"""herdr-core (hc): session host specification, terminal entry, and CLI presence check."""
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

from forgetful_factory.runtime.model import RuntimeSettings
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.executables import executable_path
from forgetful_factory.shared.installation import no_installer


def _attach_command(target_id: str, session: str | None) -> str:
    command = f'hc attach {shlex.quote(target_id)}'
    if session and session != 'default':
        return f'HC_SESSION={shlex.quote(session)} {command}'
    return command


class HerdrHost:
    """Session host backed by herdr-core (hc) terminals."""

    def __init__(self, settings: RuntimeSettings | None = None):
        self.settings = settings

    def spec(self) -> dict:
        """Return plain launch host specification."""
        settings = self.settings
        return {
            'kind': 'herdr',
            'session': settings.session if settings is not None else None,
            'space': settings.space if settings is not None else None,
            'tab': settings.tab if settings is not None else None,
            'ui_labels': settings.ui_labels if settings is not None else True,
        }

    def how_to_attach(self, session_name: str) -> str:
        """Return the shell command a person runs to attach to the session."""
        session = self.settings.session if self.settings is not None else None
        return _attach_command(session_name, session)

    def enter(self, target: dict) -> None:
        """Attach the current interactive terminal to the target, or print how to enter it."""
        terminal_id = target['terminal_id']
        session = target.get('session')
        print(f'Enter Foreman: {_attach_command(terminal_id, session)} '
              '(detach with Ctrl+\\)', flush=True)
        if not sys.stdin.isatty():
            return
        current_session = os.environ.get('HC_SESSION') or 'default'
        target_session = session or 'default'
        if (os.environ.get('HC_TERMINAL_ID') == terminal_id
                and current_session == target_session):
            print('This terminal is already Foreman.')
            return
        env = dict(os.environ)
        if session and session != 'default':
            env['HC_SESSION'] = session
        else:
            env.pop('HC_SESSION', None)
        result = subprocess.run(['hc', 'attach', terminal_id], env=env, check=False)
        if result.returncode:
            raise FactoryError('Could not enter Foreman; it remains alive. '
                               'Use the printed command.')


class HerdrInstall:
    """Tool installer check for the herdr-core (hc) CLI."""

    def __init__(self, workspace: Path, term_grace: float = 3):
        self.workspace = workspace
        self.term_grace = term_grace

    def absent(self) -> list[str]:
        """Return ['hc'] if hc is not found on the workspace executable PATH."""
        found = shutil.which('hc', path=executable_path(self.workspace))
        return ['hc'] if found is None else []

    def unready(self) -> list[str]:
        """hc requires no managed environment beyond PATH presence."""
        return []

    def describe(self, _name: str) -> str | None:
        """hc relies on reviewed manual installation."""
        return None

    def install(self, _name: str) -> None:
        """Refuse automatic installation; hc must be installed manually."""
        raise no_installer()
