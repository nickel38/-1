from pathlib import Path
import unittest

from src.shell import Shell


class OwnerTests(unittest.TestCase):
    def test_metadata_is_local(self):
        config = {'vfs': Path('examples/tree.xml')}
        source = config['vfs'].read_bytes()
        shell = Shell(config)
        shell.execute('chown alice:staff /lab /.hidden')
        self.assertIn('alice:staff', shell.execute('ls -l'))
        shell.execute('chown :test /lab')
        shell.execute('chown bob /lab')
        self.assertIn('bob:test', shell.execute('ls -l'))
        with self.assertRaises(ValueError):
            shell.execute('chown eve /lab missing')
        self.assertIn('bob:test', shell.execute('ls -l'))
        self.assertNotIn('bob:test', Shell(config).execute('ls -l'))
        self.assertEqual(config['vfs'].read_bytes(), source)
