import unittest
from pathlib import Path

from src.vfs import load


class ImageTests(unittest.TestCase):
    def test_bytes(self):
        image = load(Path('examples/files.xml'))
        self.assertEqual(image.children['binary'].content, bytes([0, 255]))

    def test_deep(self):
        node = load(Path('examples/tree.xml'))
        for name in ('lab', 'week', 'day', 'my notes'):
            node = node.children[name]
        self.assertEqual(node.content, b'ok\n')

    def test_no_image(self):
        self.assertFalse(load(None).children)
        with self.assertRaisesRegex(ValueError, 'VFS'):
            load(Path('examples/missing.xml'))
