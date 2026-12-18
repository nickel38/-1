"""Команды эмулятора и состояние диалога."""
import getpass
import socket

from .parser import words


class Shell:
    def __init__(self):
        self.running = True
        self.cwd = '/'

    def prompt(self):
        path = '~' if self.cwd == '/' else self.cwd
        return f'{getpass.getuser()}@{socket.gethostname()}:{path}$ '

    def execute(self, line):
        tokens = words(line)
        if not tokens:
            return ''
        name, *args = tokens
        if name in ('ls', 'cd'):
            return repr([name, *args])
        if name == 'exit' and not args:
            self.running = False
            return ''
        raise ValueError(f'неизвестная команда или аргументы: {name}')
