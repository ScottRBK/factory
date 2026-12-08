"""Runtime host settings: provider-neutral session runtime configuration."""
from dataclasses import dataclass

from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.validation import nonblank

_ALLOWED_KEYS = frozenset({'kind', 'session', 'space', 'tab', 'ui_labels'})


@dataclass(frozen=True)
class RuntimeSettings:
    """Configured session runtime host and optional workspace UI grouping labels."""

    kind: str
    session: str | None = None
    space: str | None = None
    tab: str | None = None
    ui_labels: bool = True

    def validate(self) -> None:
        """Validate runtime kind, optional string labels, and ui_labels flag."""
        nonblank(self.kind, 'runtime.kind')
        for field in ('session', 'space', 'tab'):
            value = getattr(self, field)
            if value is not None:
                nonblank(value, f'runtime.{field}')
        if type(self.ui_labels) is not bool:
            raise FactoryError('runtime.ui_labels must be a boolean.')


def runtime_from_mapping(value: object) -> RuntimeSettings | None:
    """Parse optional runtime configuration from a string shorthand or table."""
    if value is None:
        return None
    if isinstance(value, str):
        settings = RuntimeSettings(kind=value)
        settings.validate()
        return settings
    if not isinstance(value, dict):
        raise FactoryError('runtime must be a string or a [runtime] table.')
    unknown = sorted(set(value) - _ALLOWED_KEYS)
    if unknown:
        raise FactoryError(
            f'Unknown [runtime] settings: {", ".join(unknown)}. '
            'Allowed: kind, session, space, tab and ui_labels.'
        )
    settings = RuntimeSettings(
        kind=value.get('kind'),
        session=value.get('session'),
        space=value.get('space'),
        tab=value.get('tab'),
        ui_labels=value.get('ui_labels', True),
    )
    settings.validate()
    return settings
