"""PATH presence checks for selected non-Pi agent CLIs on Herdr."""
import shutil
from collections.abc import Iterable
from pathlib import Path

from forgetful_factory.agents.model import FOREMAN_HARNESSES
from forgetful_factory.shared.executables import executable_path
from forgetful_factory.shared.installation import no_installer

FOREMAN_HERDR_HARNESSES = FOREMAN_HARNESSES
HARNESS_BINARIES = {
    'claude_code': 'claude',
    'codex': 'codex',
    'opencode': 'opencode',
    'antigravity': 'agy',
}


def required_harness_executables(harnesses: Iterable[str | None]) -> list[str]:
    """Return unique non-Pi CLI executable names required by selected harnesses."""
    names: list[str] = []
    for harness in harnesses:
        binary = HARNESS_BINARIES.get(harness) if harness is not None else None
        if binary and binary not in names:
            names.append(binary)
    return names


class HarnessCliInstall:
    """ToolInstaller check verifying selected non-Pi agent executables exist on PATH."""

    def __init__(
        self,
        workspace: Path,
        harnesses: Iterable[str | None] = tuple(HARNESS_BINARIES),
    ) -> None:
        self.workspace = workspace
        self.executables = tuple(required_harness_executables(harnesses))

    def absent(self) -> list[str]:
        """Return missing non-Pi CLI executables from the workspace PATH."""
        search_path = executable_path(self.workspace)
        return [
            name for name in self.executables
            if shutil.which(name, path=search_path) is None
        ]

    def unready(self) -> list[str]:
        """Non-Pi CLIs require no managed factory runtime beyond PATH presence."""
        return []

    def describe(self, name: str) -> str | None:
        """Non-Pi agent CLIs rely on reviewed manual installation."""
        del name
        return None

    def install(self, name: str) -> None:
        """Refuse automatic unreviewed installation of agent CLIs."""
        del name
        raise no_installer()
