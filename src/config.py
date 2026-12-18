"""Параметры эмулятора и исполнение стартового сценария."""
import argparse
from pathlib import Path


def settings():
    parser = argparse.ArgumentParser(description='Эмулятор UNIX, вариант 22')
    parser.add_argument('--vfs', type=Path, help='XML-образ VFS')
    parser.add_argument('--startup', type=Path, help='сценарий UTF-8')
    return vars(parser.parse_args())


def startup(shell, path, display):
    for number, line in enumerate(path.read_text('utf-8').splitlines(), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        print(shell.prompt() + line, flush=True)
        try:
            display(shell, line)
        except ValueError as exc:
            raise ValueError(f'{path}:{number}: {exc}') from exc
        if not shell.running:
            break
