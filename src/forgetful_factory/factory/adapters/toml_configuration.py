import json
import os
import stat
import tomllib
from dataclasses import asdict, replace
from pathlib import Path
from uuid import uuid4

from forgetful_factory.factory.model.configuration import (
    ALERT_AFTER_FAILED_POLLS,
    FactoryConfiguration,
    from_mapping,
)
from forgetful_factory.shared.errors import FactoryError


def quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False).replace('\x7f', '\\u007f')


def _append_runtime_section(lines: list[str], runtime) -> None:
    lines.extend(['', '[runtime]', 'kind = ' + quote(runtime.kind)])
    for field in ('session', 'space', 'tab'):
        value = getattr(runtime, field)
        if value is not None:
            lines.append(f'{field} = ' + quote(value))
    if not runtime.ui_labels:
        lines.append('ui_labels = false')


def _append_optional_sections(lines: list[str], configuration: FactoryConfiguration) -> None:
    if configuration.forgetful is not None:
        lines.extend(['', '[forgetful]'])
        lines.extend(f'{key} = {value if type(value) is int else quote(value)}'
                     for key, value in asdict(configuration.forgetful).items()
                     if value is not None)
    if configuration.discord is not None:
        discord = configuration.discord
        lines.extend(['', '[discord]', 'channel_id = ' + quote(discord.channel_id),
                      'allowed_users = [' + ', '.join(map(quote, discord.allowed_users)) + ']',
                      'token_variable = ' + quote(discord.token_variable)])
    if configuration.runtime is not None:
        _append_runtime_section(lines, configuration.runtime)


def _render_toml_lines(configuration: FactoryConfiguration, config_dir: Path) -> list[str]:
    definition = Path(configuration.foreman_agent_file)
    try:
        definition = definition.relative_to(config_dir.absolute())
    except ValueError:
        pass
    lines = [
        'watcher_label = [' + ', '.join(map(quote, configuration.watcher_label)) + ']',
        'foreman_agent_file = ' + quote(str(definition)),
        'execution_enabled = ' + ('true' if configuration.execution_enabled else 'false'),
    ]
    if configuration.env_file is not None:
        lines.append('env_file = ' + quote(configuration.env_file))
    if configuration.alert_after_failed_polls != ALERT_AFTER_FAILED_POLLS:
        lines.append(f'alert_after_failed_polls = {configuration.alert_after_failed_polls}')
    for repository in configuration.repository:
        lines.extend(['', '[[repository]]',
                      'local_dir = ' + quote(repository.local_dir),
                      'remote = ' + quote(repository.remote),
                      'provider = ' + quote(repository.work_source.provider),
                      'source = ' + quote(repository.work_source.reference)])
    _append_optional_sections(lines, configuration)
    return lines


class TomlConfigurationStore:
    def __init__(self, workspace: Path):
        self.path = workspace / '.factory' / 'factory.toml'

    def load(self) -> FactoryConfiguration | None:
        try:
            directory = os.open(self.path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        except FileNotFoundError:
            return None
        except OSError as error:
            raise FactoryError(f'Cannot open {self.path.parent}; use a real directory: {error}') \
                from error
        try:
            try:
                descriptor = os.open(self.path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                                     dir_fd=directory)
            except FileNotFoundError:
                return None
            with os.fdopen(descriptor, 'rb') as file:
                if not stat.S_ISREG(os.fstat(file.fileno()).st_mode):
                    raise FactoryError(f'Configuration must be a regular file: {self.path}')
                data = tomllib.load(file)
            configuration = from_mapping(data)
            configuration = replace(configuration, foreman_agent_file=os.path.abspath(
                self.path.parent / configuration.foreman_agent_file))
            connection = configuration.forgetful
            if connection and ('/' in connection.executable
                               or connection.executable.startswith('~')):
                executable = Path(connection.executable).expanduser()
                if not Path(connection.executable).is_absolute():
                    executable = (self.path.parent.parent / executable).resolve()
                    configuration = replace(configuration, forgetful=replace(
                        connection, executable=str(executable)))
            if configuration.env_file is not None:
                # ~ is the user's home; a relative path is relative to the workspace.
                env_file = self.path.parent.parent / Path(configuration.env_file).expanduser()
                configuration = replace(configuration, env_file=os.path.abspath(env_file))
            return configuration
        except (OSError, ValueError) as error:
            raise FactoryError(f'Cannot load {self.path}: {error}') from error
        finally:
            os.close(directory)

    def save(self, configuration: FactoryConfiguration) -> None:
        lines = _render_toml_lines(configuration, self.path.parent)
        self.path.parent.mkdir(exist_ok=True)
        directory = os.open(self.path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        temporary = f'.factory-{uuid4().hex}.tmp'
        created = False
        try:
            descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                                 0o600, dir_fd=directory)
            created = True
            with os.fdopen(descriptor, 'w', encoding='utf-8') as file:
                file.write('\n'.join(lines) + '\n')
                file.flush()
                os.fsync(file.fileno())
            # Linking a complete file is atomic and fails if another init saved first.
            os.link(temporary, self.path.name, src_dir_fd=directory, dst_dir_fd=directory,
                    follow_symlinks=False)
        except FileExistsError as error:
            raise FactoryError(f'Configuration appeared concurrently at {self.path}; '
                               'it was preserved. Inspect it and rerun init.') from error
        except OSError as error:
            raise FactoryError(f'Cannot save {self.path}: {error}') from error
        finally:
            if created:
                os.unlink(temporary, dir_fd=directory)
            os.close(directory)
