import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/skill_inventory.py"


class InventoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def add(self, folder, body="private text"):
        path = self.root / folder / "SKILL.md"
        path.parent.mkdir()
        path.write_text("---\nname: 'example'\n---\n" + body)
        return path

    def scan(self, expected, *extra):
        run = subprocess.run([sys.executable, SCRIPT, self.root, *extra],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, expected, run.stderr)
        self.assertNotIn(str(self.root), run.stdout)
        self.assertNotIn("private text", run.stdout)
        return json.loads(run.stdout)

    def test_aliases_and_drift(self):
        self.add("a")
        self.add("b")
        result = self.scan(0, self.root)
        self.assertEqual((result["logical_names"], result["copies"]), (1, 2))
        self.assertEqual(result["duplicates"]["example"]["status"], "identical")
        self.add("c", "edited")
        self.assertEqual(len(self.scan(1)["duplicates"]["example"]["variants"]), 2)

    def test_partial_inventory(self):
        original = self.add("a")
        self.add("bad").write_text("missing header")
        (self.root / "alias").symlink_to(original.parent)
        self.add("linked").unlink()
        (self.root / "linked/SKILL.md").symlink_to(original)
        result = self.scan(2, self.root / "missing")
        self.assertEqual(result["copies"], 1)
        self.assertEqual(len(result["skipped"]), 4)
