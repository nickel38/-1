"""Команды чтения VFS и получения сведений о текущей системе."""
import subprocess

from .vfs import resolve


def listing(shell, args):
    flags = set()
    paths = []
    options = True
    for arg in args:
        if options and arg == '--':
            options = False
        elif options and arg.startswith('-') and arg != '-':
            flags.update(arg[1:])
        else:
            paths.append(arg)
    if flags - {'a', 'l'}:
        raise ValueError('ls [-al] [--] [путь ...]')
    sections = []
    for path in paths or ['.']:
        _, node = resolve(shell.root, shell.cwd, path)
        entries = node.children if node.directory else {path: node}
        rows = [describe(name, child, flags) for name, child
                in sorted(entries.items()) if 'a' in flags
                or not node.directory or not name.startswith('.')]
        if len(paths) > 1:
            rows.insert(0, path + ':')
        sections.append('\n'.join(rows))
    return '\n\n'.join(sections)


def describe(name, node, flags):
    if 'l' not in flags:
        return name
    kind = 'd' if node.directory else '-'
    return f'{kind} {node.owner}:{node.group} {len(node.content)} {name}'


def change_directory(shell, args):
    if len(args) > 1:
        raise ValueError('cd [путь]')
    path, node = resolve(shell.root, shell.cwd, args[0] if args else '/')
    if not node.directory:
        raise ValueError(f'не каталог: {path}')
    shell.cwd = path
    return ''


def system_info(name, args):
    if args:
        raise ValueError(f'{name}: аргументы не поддерживаются')
    try:
        result = subprocess.run([name], check=True, capture_output=True,
                                text=True)
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ValueError(f'{name}: {exc}') from exc
    return result.stdout.rstrip('\n')


def change_owner(shell, args):
    """Проверить все цели, затем изменить метаданные узлов."""
    if len(args) < 2:
        raise ValueError('chown владелец[:группа] путь ...')
    spec, *paths = args
    owner, _, group = spec.partition(':')
    if not (owner or group) or ':' in group:
        raise ValueError('некорректный владелец или группа')
    targets = [resolve(shell.root, shell.cwd, path)[1] for path in paths]
    for node in targets:
        node.owner = owner or node.owner
        node.group = group or node.group
    return ''
