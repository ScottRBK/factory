"""GitHub Issues as a ticketing provider, through the GitHub CLI."""
import hashlib
import json
import re

from forgetful_factory.shared.command import CommandFailed, run_command
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.ticketing.model import Label, SourceReadError, Ticket, TicketSource

_SOURCE = re.compile(r'[A-Za-z0-9-]+/[A-Za-z0-9_.-]+')
# Issue numbers as GitHub writes them: ASCII digits, no leading zero.
_KEY = re.compile(r'[1-9]\d*', re.ASCII)
# What cleanup took as an issue number before keys were text: any digits, any length.
_KEY_SHAPE = re.compile(r'[1-9]\d*')
# gh api writes an HTTP failure as "gh: <message> (HTTP <code>)" or "gh: HTTP <code>".
_HTTP_STATUS = re.compile(r'(?m)^gh: .*\bHTTP (\d{3})\b')
# gh writes "error connecting to <host>" when the host name cannot be found. The other texts
# are from real failures.
_NETWORK = ('error connecting to ', 'TLS handshake timeout')
_INCOMPLETE = 'unexpected end of JSON input'


def _reason(error: Exception) -> str:
    """A fixed word for why gh failed; the caller keeps gh's text for the operator."""
    if isinstance(error, ValueError):
        return 'malformed_response'
    if not isinstance(error, CommandFailed):
        return 'unknown'
    if error.timed_out:
        return 'timeout'
    if status := _HTTP_STATUS.search(error.stderr):
        code = int(status.group(1))
        if code == 401:
            return 'auth'
        if 500 <= code <= 599:
            return 'server_error'
        return 'unknown'
    if any(text in error.stderr for text in _NETWORK):
        return 'network'
    if _INCOMPLETE in error.stderr:
        return 'malformed_response'
    return 'unknown'


def _malformed(source: TicketSource, what: str) -> SourceReadError:
    return SourceReadError(f'GitHub {source.reference}: malformed {what}.', 'malformed_response')


class GitHubTicketing:
    def __init__(self, command_timeout: float = 30):
        self.command_timeout = command_timeout

    def check_ready(self) -> None:
        """Check local pagination support without authentication or an API request."""
        try:
            help_text = run_command(['gh', 'api', '--help'], timeout=self.command_timeout)
        except FactoryError as error:
            raise FactoryError(f'GitHub CLI readiness check failed: {error}') from error
        if re.search(r'(?m)^[ \t]+--slurp(?:[ \t]|$)', help_text) is None:
            raise FactoryError('GitHub CLI must support gh api --paginate --slurp. '
                               'Install or upgrade gh on PATH, then restart watch.')

    def validate_source(self, source: TicketSource) -> None:
        if source.provider != 'github':
            raise FactoryError(f'Unsupported work-tracking provider {source.provider!r}; '
                               "this integration supports 'github'.")
        reference = source.reference
        if (_SOURCE.fullmatch(reference) is None or reference.endswith('.git')
                or reference.split('/')[-1] in ('.', '..')):
            raise FactoryError(f'Invalid GitHub work source {reference!r}.')

    def is_key(self, text: str) -> bool:
        if _KEY.fullmatch(text) is None:
            return False
        try:
            # Saved numbers were integers, so one longer than Python reads was never valid.
            int(text)
        except ValueError:
            return False
        return True

    def could_be_key(self, text: str) -> bool:
        return _KEY_SHAPE.fullmatch(text) is not None

    def _api(self, source: TicketSource, suffix: str = '', *arguments: str) -> object:
        try:
            output = run_command(['gh', 'api', f'repos/{source.reference}{suffix}',
                                  '--hostname', 'github.com', *arguments],
                                 timeout=self.command_timeout)
            return json.loads(output)
        except (FactoryError, ValueError) as error:
            reason = _reason(error)
            # A refused login, or a failure such as HTTP 404 that can mean missing access.
            check = ' Check gh auth status and access.' if reason in ('auth', 'unknown') else ''
            raise SourceReadError(f'GitHub {source.reference}{suffix}: {error}.{check}',
                                  reason) from error

    def check_access(self, source: TicketSource) -> None:
        result = self._api(source)
        if not isinstance(result, dict) or not isinstance(result.get('full_name'), str):
            raise _malformed(source, 'repository JSON response')

    def list_labels(self, source: TicketSource) -> tuple[Label, ...]:
        pages = self._api(source, '/labels?per_page=100', '--paginate', '--slurp')
        if not isinstance(pages, list) or any(not isinstance(page, list) for page in pages):
            raise _malformed(source, 'label pages JSON')
        result = [item for page in pages for item in page]
        if not isinstance(result, list) or any(
            not isinstance(item, dict) or not isinstance(item.get('name'), str)
            for item in result
        ):
            raise _malformed(source, 'label JSON response')
        return tuple(Label(item['name']) for item in result)

    def create_label(self, source: TicketSource, label: Label) -> None:
        result = self._api(source, '/labels', '--method', 'POST',
                  '-f', f'name={label.name}', '-f', 'color=ededed',
                  '-f', 'description=Factory work')
        if not isinstance(result, dict) or not isinstance(result.get('name'), str):
            raise _malformed(source, 'label creation JSON response')
        if result['name'].casefold() != label.name.casefold():
            raise FactoryError(f'GitHub {source.reference}: unexpected created label name.')

    def list_open(self, source: TicketSource, labels: tuple[str, ...]) -> tuple[Ticket, ...]:
        pages = self._api(source, '/issues?state=open&per_page=100', '--paginate', '--slurp')
        if not isinstance(pages, list) or any(not isinstance(page, list) for page in pages):
            raise _malformed(source, 'issue pages JSON')
        watched = {name.casefold() for name in labels}
        eligible = []
        items = [item for page in pages for item in page]
        for item in items:
            if not isinstance(item, dict):
                raise _malformed(source, 'issue JSON')
            if 'pull_request' in item:
                continue
            self._validate_issue(source, item)
            matches = '*' in watched or any(label['name'].casefold() in watched
                                            for label in item['labels'])
            if item['state'] == 'open' and matches:
                eligible.append(item)
        return tuple(self._ticket(source, item) for item in eligible)

    def _ticket(self, source: TicketSource, item: dict) -> Ticket:
        fields = {
            'title': item['title'], 'body': item.get('body') or '',
            'state': item['state'], 'state_reason': item.get('state_reason'),
            'labels': sorted(label['name'] for label in item['labels']),
            'assignees': sorted(assignee['login'] for assignee in item.get('assignees', [])),
            'milestone': self._milestone(item.get('milestone')),
            'type': (item.get('type') or {}).get('name'),
            'comments': self._comments(source, item['number']),
        }
        data = json.dumps(fields, sort_keys=True, ensure_ascii=True, separators=(',', ':'))
        revision = hashlib.sha256(data.encode()).hexdigest()
        return Ticket(source, str(item['number']), item['title'], item['html_url'],
                     item.get('body') or '', revision,
                     any(label['name'].casefold() == 'epic' for label in item['labels']))

    def _comments(self, source: TicketSource, number: int) -> list[tuple[int, str, str]]:
        pages = self._api(source, f'/issues/{number}/comments?per_page=100',
                          '--paginate', '--slurp')
        if not isinstance(pages, list) or not pages or any(
            not isinstance(page, list) for page in pages
        ):
            raise _malformed(source, 'comment pages JSON')
        result: list[tuple[int, str, str]] = []
        seen: set[int] = set()
        expected_url = f'https://api.github.com/repos/{source.reference}/issues/{number}'
        for page in pages:
            for item in page:
                if not isinstance(item, dict):
                    raise _malformed(source, 'comment JSON')
                url = item.get('issue_url')
                if (not isinstance(url, str) or url.casefold() != expected_url.casefold()
                        or type(item.get('id')) is not int or item['id'] < 1
                        or item['id'] in seen or not isinstance(item.get('body'), str)
                        or not isinstance(item.get('updated_at'), str)
                        or not item['updated_at']):
                    raise _malformed(source, 'comment JSON')
                seen.add(item['id'])
                result.append((item['id'], item['body'], item['updated_at']))
        result.sort()
        return result

    @staticmethod
    def _milestone(item: object) -> object:
        if item is None:
            return None
        return {key: item.get(key) for key in ('number', 'title', 'description', 'due_on', 'state')}

    @staticmethod
    def _validate_issue(source: TicketSource, item: dict) -> None:
        valid = (type(item.get('number')) is int and item['number'] > 0
                 and isinstance(item.get('title'), str)
                 and isinstance(item.get('html_url'), str)
                 and item.get('state') in ('open', 'closed')
                 and isinstance(item.get('labels'), list)
                 and (item.get('body') is None or isinstance(item.get('body'), str))
                 and isinstance(item.get('assignees', []), list)
                 and all(isinstance(assignee, dict) and isinstance(assignee.get('login'), str)
                         for assignee in item.get('assignees', []))
                 and (item.get('milestone') is None or isinstance(item['milestone'], dict))
                 and (item.get('type') is None or isinstance(item['type'], dict))
                 and all(isinstance(label, dict) and isinstance(label.get('name'), str)
                         for label in item['labels']))
        if not valid:
            raise _malformed(source, 'issue JSON')
