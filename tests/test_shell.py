import os
import unittest
from unittest.mock import patch

from src.parser import words
from src.shell import Shell


class DialogTests(unittest.TestCase):
    @patch.dict(os.environ, {'DEMO': 'a b'})
    def test_expansion(self):
        self.assertEqual(words("""ls "$DEMO" '${DEMO}' "" """),
                         ['ls', 'a b', '${DEMO}', ''])

    def test_errors_and_exit(self):
        shell = Shell()
        for line in ['unknown', 'ls "', 'exit extra']:
            with self.assertRaises(ValueError):
                shell.execute(line)
        shell.execute('exit')
        self.assertFalse(shell.running)
