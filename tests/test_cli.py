import os
import subprocess
import tempfile
import unittest
from pathlib import Path


class CliTests(unittest.TestCase):
    def invoke(self, *args, input_text=''):
        return subprocess.run(['./run.sh', *args], input=input_text,
                              capture_output=True, text=True, timeout=5)

    def test_startup_error_stops_before_next_command(self):
        result = self.invoke('--startup', 'examples/error.cmd')
        self.assertEqual(result.returncode, 1)
        self.assertIn('error.cmd:2', result.stderr)
        self.assertNotIn('$ exit', result.stdout)

    def test_invalid_images(self):
        for xml in ['<broken', '<other/>', '<vfs><file name="f">!'
                    '</file></vfs>', '<vfs><dir name=".."/></vfs>']:
            with tempfile.TemporaryDirectory() as temp:
                path = Path(temp, 'bad.xml')
                path.write_text(xml)
                result = self.invoke('--vfs', str(path))
                self.assertEqual(result.returncode, 1)
                self.assertIn('ошибка загрузки VFS', result.stderr)

    def test_real_session(self):
        result = self.invoke('--vfs', 'examples/tree.xml',
                             input_text='ls\nuptime\nwho\nexit\n')
        self.assertEqual(result.returncode, 0)
        self.assertFalse(result.stderr)
        self.assertIn('lab\n', result.stdout)
        self.assertIn(os.uname().nodename, result.stdout)
