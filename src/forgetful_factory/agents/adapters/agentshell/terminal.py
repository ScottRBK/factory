import json
import os
import selectors
import subprocess
import threading
import time
import uuid
from collections.abc import Callable
from dataclasses import asdict

from forgetful_factory.agents.adapters.agentshell.launch import CONTROLLER
from forgetful_factory.agents.model import AgentShellLifecycleDeadlines, ForemanReply
from forgetful_factory.channels.ports import Channel
from forgetful_factory.runtime.ports import SessionHost
from forgetful_factory.shared.errors import FactoryError
from forgetful_factory.shared.watch_stop import check_watch_stop


class AgentShellTerminal:
    """Keep AgentShell in its own installed interpreter, including inside uvx isolation."""

    def __init__(self, python: str, environment: dict[str, str] | None = None,
                 resources: dict | None = None, prompt: str | None = None,
                 cwd: str | None = None, model: str | None = None, effort: str | None = None,
                 deadlines: AgentShellLifecycleDeadlines = AgentShellLifecycleDeadlines(), *,
                 host: SessionHost, channel: Channel, replies: bool = False,
                 output: Callable[[str], None] | None = None):
        self.python = python
        # Receives a copy of each line AgentShell writes to stderr, which stays on the screen.
        self.output = output
        self.output_reader: threading.Thread | None = None
        # Ask the controller for the Foreman's replies; they wait here until wait() returns them.
        self.replies = replies
        self.received: list[ForemanReply] = []
        self.host = host
        self.channel = channel
        self.environment = environment
        self.resources = resources
        self.prompt = prompt
        self.cwd = cwd
        self.model = model
        self.effort = effort
        self.deadlines = deadlines
        self.process: subprocess.Popen | None = None
        self.buffer = b''
        self.session_name = f'factory-foreman-{uuid.uuid4().hex[:12]}'

    def startup_hint(self) -> str:
        return ('Watcher owns Pi and closes it on stop. '
                f'Attach during startup: {self.channel.how_to_reach(self.session_name)}')

    def _write(self, value: dict, timeout: float) -> None:
        check_watch_stop()
        data = memoryview((json.dumps(value) + '\n').encode())
        deadline = time.monotonic() + timeout
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdin, selectors.EVENT_WRITE)
            while data:
                check_watch_stop()
                if not selector.select(max(0, deadline - time.monotonic())):
                    raise FactoryError('AgentShell send timed out; delivery may be incomplete.')
                try:
                    data = data[os.write(self.process.stdin.fileno(), data):]
                except BlockingIOError:
                    continue
                except OSError as error:
                    raise FactoryError('AgentShell input closed; Pi delivery failed.') from error

    def _receive(self) -> None:
        chunk = os.read(self.process.stdout.fileno(), 65536)
        if not chunk:
            raise FactoryError('AgentShell controller exited; check its error output.')
        self.buffer += chunk

    def _take(self) -> dict | None:
        """The next buffered controller message. Foreman replies are kept for wait()."""
        while b'\n' in self.buffer:
            line, self.buffer = self.buffer.split(b'\n', 1)
            try:
                reply = json.loads(line)
                if not isinstance(reply, dict):
                    raise ValueError('Expected an object')
            except ValueError as error:
                raise FactoryError('Invalid AgentShell controller response.') from error
            if reply.get('kind') != 'reply':
                return reply
            text, error = reply.get('text'), reply.get('error')
            if not isinstance(text, str) or not isinstance(error, (str, type(None))):
                raise FactoryError('Invalid AgentShell controller response.')
            self.received.append(ForemanReply(text, error))
        return None

    @staticmethod
    def _expect(reply: dict, expected: str) -> dict:
        if reply.get('kind') == 'error':
            raise FactoryError(f'AgentShell: {reply.get("message", "terminal failed")}')
        if reply.get('kind') != expected:
            raise FactoryError(f'AgentShell stopped before {expected} acknowledgement; '
                               'watcher stopped without assuming success.')
        return reply

    def _read(self, timeout: float, expected: str) -> dict:
        deadline = time.monotonic() + timeout
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdout, selectors.EVENT_READ)
            while (reply := self._take()) is None:
                check_watch_stop()
                if not selector.select(max(0, deadline - time.monotonic())):
                    if expected == 'ready':
                        raise FactoryError(
                            'Pi did not become ready before the startup deadline '
                            f'({self.session_name}). Watcher is stopping. '
                            'Check any cleanup errors before retrying. Restart watch, then '
                            'promptly use the new tmux attach-session command shown at startup '
                            'to resolve any trust dialog.')
                    raise FactoryError('Pi send response timed out; submission is uncertain. '
                                       'Check the Pi terminal before restarting watch.')
                self._receive()
        return self._expect(reply, expected)

    def start(self) -> None:
        helper = CONTROLLER.resolve()
        reader, writer = os.pipe() if self.output is not None else (None, None)
        # Only the copy uses a pipe. Stderr itself stays this process's stderr, so AgentShell and
        # its child processes can still write to it if this process is killed.
        copy = () if writer is None else ('--copy-diagnostics', str(writer))
        try:
            self.process = subprocess.Popen(
                [self.python, '-u', str(helper), *copy], stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                # Library diagnostics stay on stderr, separate from the protocol and user stdin.
                stderr=None, start_new_session=True, env=self.environment,
                pass_fds=() if writer is None else (writer,),
            )
        except OSError as error:
            if reader is not None:
                os.close(reader)
            raise FactoryError('Cannot run AgentShell Python; check --agentshell-python: '
                               f'{error}') from error
        finally:
            if writer is not None:
                os.close(writer)
        if reader is not None:
            self.output_reader = threading.Thread(target=self._pass_output, args=(reader,),
                                                  daemon=True, name='agentshell-output')
            self.output_reader.start()
        os.set_blocking(self.process.stdin.fileno(), False)
        self._write({'cwd': self.cwd, 'model': self.model, 'effort': self.effort,
                     'session_name': self.session_name, 'resources': self.resources,
                     'prompt': self.prompt, 'deadlines': asdict(self.deadlines),
                     'host': self.host.spec(), **({'replies': True} if self.replies else {})},
                    10)
        self._read(self.deadlines.parent_ready, 'ready')

    def _pass_output(self, descriptor: int) -> None:
        with open(descriptor, 'rb') as stream:
            for line in stream:
                self.output(line.decode(errors='replace').rstrip('\r\n'))

    def send(self, message: str) -> None:
        self._write({'text': message}, 10)
        self._read(20, 'sent')

    def wait(self, interval: float) -> list[ForemanReply]:
        check_watch_stop()
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdout, selectors.EVENT_READ)
            deadline = time.monotonic() + interval
            while True:
                # Between sends the controller sends only replies, or an error when Pi stops.
                if (reply := self._take()) is not None:
                    self._expect(reply, 'error')
                if (remaining := deadline - time.monotonic()) <= 0:
                    break
                check_watch_stop()
                if selector.select(min(remaining, 60)):
                    self._receive()
        received, self.received = self.received, []
        return received

    def close(self) -> None:
        if self.process is None:
            return
        process, self.process = self.process, None
        process.stdin.close()
        process.stdin = None
        try:
            output, _ = process.communicate(timeout=10)
        except subprocess.TimeoutExpired as error:
            process.terminate()
            try:
                process.communicate(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.communicate()
            raise FactoryError(f'Pi cleanup timed out; check session {self.session_name}.') \
                from error
        finally:
            process.stdout.close()
            if self.output_reader is not None:
                # The last lines reach the log before it closes. A process that AgentShell
                # started may keep the pipe open; the reader then ends with this process.
                self.output_reader.join(timeout=5)
        for line in (self.buffer + output).splitlines():
            try:
                reply = json.loads(line)
            except ValueError as error:
                raise FactoryError('Invalid AgentShell cleanup response.') from error
            if reply.get('kind') == 'error':
                raise FactoryError(f'AgentShell: {reply.get("message", "failed")}')
