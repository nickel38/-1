"""Консольная точка входа."""
import sys

from .config import settings, startup
from .shell import Shell


def display(shell, line):
    output = shell.execute(line)
    if output:
        print(output)


def main():
    config = settings()
    try:
        shell = Shell(config)
        print(shell.dump(), flush=True)
        if config['startup']:
            startup(shell, config['startup'], display)
    except (OSError, ValueError) as exc:
        print(f'Ошибка: {exc}', file=sys.stderr)
        return 1
    while shell.running:
        try:
            display(shell, input(shell.prompt()))
        except EOFError:
            print()
            break
        except ValueError as exc:
            print(f'Ошибка: {exc}', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
