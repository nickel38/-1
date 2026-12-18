"""Разбор слов с кавычками и подстановкой переменных без запуска оболочки."""
import os
import re


VARIABLE = re.compile(r'\$(?:\{([A-Za-z_]\w*)\}|([A-Za-z_]\w*))')


def words(line):
    """Сохранить пустые аргументы и пробелы внутри подставленного значения."""
    result = []
    word = []
    quote = ''
    active = False
    pos = 0
    while pos < len(line):
        char = line[pos]
        pos += 1
        if char.isspace() and not quote:
            if active:
                result.append(''.join(word))
            word, active = [], False
            continue
        active = True
        if char in "'\"" and not quote:
            quote = char
        elif char == quote:
            quote = ''
        elif char == '\\' and quote != "'":
            if pos == len(line):
                raise ValueError('незавершённое экранирование')
            word.append(line[pos])
            pos += 1
        elif char == '$' and quote != "'" and (m := VARIABLE.match(
                line, pos - 1)):
            word.append(os.getenv(m.group(1) or m.group(2), ''))
            pos = m.end()
        else:
            word.append(char)
    if quote:
        raise ValueError('незакрытая кавычка')
    if active:
        result.append(''.join(word))
    return result
