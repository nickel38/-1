import unittest
from pathlib import Path

from src.shell import Shell


class NavigationTests(unittest.TestCase):
    def setUp(self):
        self.shell = Shell({'vfs': Path('examples/tree.xml')})

    def test_listing(self):
        self.assertEqual(self.shell.execute('ls'), 'lab')
        self.assertEqual(self.shell.execute('ls -a'), '.hidden\nlab')
        result = self.shell.execute('ls -l "/lab/week/day/my notes"')
        self.assertIn('student:users 3 /lab/week/day/my notes', result)

    def test_paths(self):
        self.shell.execute('cd lab/week/day/../.')
        self.assertEqual(self.shell.cwd, '/lab/week')
        for line in ['cd "/lab/week/day/my notes"', 'cd missing/..']:
            with self.assertRaises(ValueError):
                self.shell.execute(line)
        self.assertEqual(self.shell.cwd, '/lab/week')
        self.shell.execute('cd')
        self.assertEqual(self.shell.cwd, '/')
