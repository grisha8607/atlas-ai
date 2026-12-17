import sqlite3, unittest
from pathlib import Path
from atlas import run


class Atlas(unittest.TestCase):
    def test_memory(self):
        db = sqlite3.connect(":memory:")
        self.assertIn("release.md:2", run(Path("notes"), "risks", db, None))

        def fake(prompt):
            if prompt.startswith("Goal:"):
                self.assertIn("risks", prompt)
                return {"steps": ["unknown", "risks"]}
            return {"summary": "Device", "citations": ["bogus", "release.md:3"]}

        self.assertNotIn("bogus", run(Path("notes"), "next", db, fake))

    def test_bad_refs(self):
        with self.assertRaises(ValueError):
            run(Path("notes"), "x", sqlite3.connect(":memory:"), lambda p: {})
