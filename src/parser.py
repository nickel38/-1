"""Разбор слов с кавычками и переменными без запуска оболочки."""
import os
import re


PART = re.compile(r"""\s+|'[^']*'|"(?:\\.|[^"\\])*"|\\.|[^\s'"\\]+""")
EXPANSION = re.compile(r'\\(.)|\$\{([A-Za-z_]\w*)\}|\$([A-Za-z_]\w*)')


def expand(text):
    """Раскрыть переменные и экранированные символы за один проход."""
    def value(match):
        if match[1] is not None:
            return match[1]
        return os.getenv(match[2] or match[3], '')

    return EXPANSION.sub(value, text)


def fragment(token):
    if token.startswith("'"):
        return token[1:-1]
    if token.startswith('"'):
        return expand(token[1:-1])
    return expand(token)


def words(line):
    """Сохранить пустые аргументы и пробелы в подставленном значении."""
    result = []
    word = []
    pos = 0
    while pos < len(line):
        match = PART.match(line, pos)
        if match is None:
            raise ValueError('незакрытая кавычка или обратная косая черта')
        token = match[0]
        if token.isspace():
            if word:
                result.append(''.join(word))
            word = []
        else:
            word.append(fragment(token))
        pos = match.end()
    if word:
        result.append(''.join(word))
    return result
