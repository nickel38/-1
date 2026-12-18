"""Команды эмулятора и состояние диалога."""
import getpass
import socket

from .vfs import load
from .parser import words


class Shell:
    def __init__(self, config=None):
        self.config = config or {}
        self.root = load(self.config.get('vfs'))
        self.running = True
        self.cwd = '/'

    def dump(self):
        return "\n".join(f"{key}={value or chr(45)}"
                         for key, value in self.config.items())

    def prompt(self):
        path = '~' if self.cwd == '/' else self.cwd
        return f'{getpass.getuser()}@{socket.gethostname()}:{path}$ '

    def execute(self, line):
        tokens = words(line)
        if not tokens:
            return ''
        name, *args = tokens
        if name == 'conf-dump' and not args:
            return self.dump()
        if name in ('ls', 'cd'):
            return repr([name, *args])
        if name == 'exit' and not args:
            self.running = False
            return ''
        raise ValueError(f'неизвестная команда или аргументы: {name}')
