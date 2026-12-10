"""Checks for the small first version of Asset Audit."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from asset_audit import audit_folder


class AssetAuditTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.folder = Path(self.temporary.name)

    def output_for(self, folder):
        output = io.StringIO()
        with redirect_stdout(output):
            audit_folder(folder)
        return output.getvalue()

    def test_counts_sizes_and_largest_file(self):
        (self.folder / "scene.BLEND").write_bytes(b"model")
        (self.folder / "color.PNG").write_bytes(b"texture")
        (self.folder / "notes.txt").write_bytes(b"hi")
        output = self.output_for(self.folder)
        self.assertIn("Files: 3\n", output)
        self.assertIn("Models: 1\n", output)
        self.assertIn("Textures: 1\n", output)
        self.assertIn("Other files: 1\n", output)
        self.assertIn("Total size: 14 bytes\n", output)
        self.assertIn("Largest file: color.PNG\n", output)
        self.assertIn("Largest file size: 7 bytes\n", output)

    def test_hidden_files_links_and_nested_files_are_skipped(self):
        model = self.folder / "cube.obj"
        model.write_bytes(b"cube")
        (self.folder / ".hidden.obj").write_bytes(b"hidden")
        (self.folder / "link.obj").symlink_to(model)
        nested = self.folder / "nested"
        nested.mkdir()
        (nested / "inside.png").write_bytes(b"nested")
        output = self.output_for(self.folder)
        self.assertIn("Files: 1\n", output)
        self.assertIn("Total size: 4 bytes\n", output)
        self.assertEqual(model.read_bytes(), b"cube")

    def test_empty_folder(self):
        output = self.output_for(self.folder)
        self.assertIn("Files: 0\n", output)
        self.assertIn("Total size: 0 bytes\n", output)
        self.assertIn("Largest file: None\n", output)

    def test_zero_byte_file_can_be_the_largest_file(self):
        (self.folder / "empty.obj").touch()
        output = self.output_for(self.folder)
        self.assertIn("Files: 1\n", output)
        self.assertIn("Largest file: empty.obj\n", output)
        self.assertIn("Largest file size: 0 bytes\n", output)

    def test_missing_folder_has_a_clear_message(self):
        output = self.output_for(self.folder / "missing")
        self.assertIn("Folder not found:", output)


if __name__ == "__main__":
    unittest.main()
