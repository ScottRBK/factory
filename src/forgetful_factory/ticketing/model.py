"""Tickets: the work requests Factory watches, from any ticketing provider."""
from dataclasses import dataclass

from forgetful_factory.shared.errors import FactoryError

# Why a source could not be read. Each is a fixed word; it never carries provider text.
READ_FAILURE_REASONS = ('network', 'timeout', 'auth', 'server_error', 'malformed_response',
                        'unknown')


class SourceReadError(FactoryError):
    """A source could not be read; the message keeps the provider's full text for the operator."""

    def __init__(self, message: str, reason: str):
        super().__init__(message)
        if reason not in READ_FAILURE_REASONS:
            raise ValueError(f'Unknown read failure reason {reason!r}.')
        self.reason = reason


@dataclass(frozen=True)
class TicketSource:
    provider: str
    reference: str

    @property
    def id_prefix(self) -> str:
        """Every ticket id from this source starts with this text."""
        return f'{self.provider}:{self.reference.casefold()}#'


@dataclass(frozen=True)
class Label:
    name: str


@dataclass(frozen=True)
class Ticket:
    source: TicketSource
    key: str
    title: str
    url: str
    body: str = ''
    revision: str = ''
    epic: bool = False

    @property
    def id(self) -> str:
        return self.source.id_prefix + self.key
