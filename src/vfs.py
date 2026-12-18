"""Дерево XML в памяти; имена узлов являются компонентами UNIX-пути."""
import base64
import binascii
import getpass
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field


@dataclass
class Node:
    directory: bool = True
    owner: str = field(default_factory=getpass.getuser)
    group: str = 'users'
    content: bytes = b''
    children: dict = field(default_factory=dict)


def decode(element):
    directory = element.tag in ('vfs', 'dir')
    if not directory and element.tag != 'file':
        raise ValueError(f'неизвестный элемент: {element.tag}')
    node = Node(directory)
    node.owner = element.get('owner', node.owner)
    node.group = element.get('group', node.group)
    data = ''.join((element.text or '').split())
    if not directory:
        if len(element):
            raise ValueError('файл содержит вложенный элемент')
        try:
            node.content = base64.b64decode(data, validate=True)
        except (ValueError, binascii.Error) as exc:
            raise ValueError('неверный base64') from exc
        return node
    if data:
        raise ValueError('текст внутри каталога')
    for child in element:
        name = child.get('name', '')
        if name in ('', '.', '..') or '/' in name or name in node.children:
            raise ValueError(f'недопустимое или повторное имя: {name!r}')
        if child.tag == 'vfs' or (child.tail or '').strip():
            raise ValueError('неверное содержимое каталога')
        node.children[name] = decode(child)
    return node


def load(path):
    if path is None:
        return Node()
    try:
        element = ET.parse(path).getroot()
        if element.tag != 'vfs':
            raise ValueError('ожидается корень <vfs>')
        return decode(element)
    except (ET.ParseError, OSError, ValueError, RecursionError) as exc:
        raise ValueError(f'ошибка загрузки VFS {path}: {exc}') from exc


def resolve(root, cwd, path):
    """Проверить компоненты по порядку, включая каталог перед '..'."""
    if not path:
        raise ValueError('пустой путь')
    stack = [('', root)]
    parts = [] if path.startswith('/') else cwd.split('/')
    for part in parts + path.split('/'):
        parent = stack[-1][1]
        if not parent.directory:
            raise ValueError(f'не каталог: {stack[-1][0]}')
        if part in ('', '.'):
            continue
        if part == '..':
            if len(stack) > 1:
                stack.pop()
            continue
        if part not in parent.children:
            raise ValueError(f'нет такого файла или каталога: {part}')
        stack.append((part, parent.children[part]))
    return '/'.join(name for name, _ in stack) or '/', stack[-1][1]
