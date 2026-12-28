import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.render import ROOT, render

plans = json.loads((ROOT / "plans.json").read_text())


def run(folder):
    return subprocess.check_output([sys.executable, "-I", "app.py"], cwd=folder,
                                   timeout=5, text=True).strip()


class RunbookTests(unittest.TestCase):
    def replay(self, name, edits, expected):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / name
            shutil.copytree(ROOT / "examples" / name, folder)
            self.assertEqual(run(folder), plans[name]["symptom"])
            backup = {}
            for filename, value in edits.items():
                path = folder / filename
                self.assertEqual(path.resolve().parent, folder.resolve())
                self.assertEqual(path.suffix, ".txt")
                backup[path] = path.read_bytes()
                path.write_text(value + "\n")
            self.assertEqual(run(folder), expected)
            for path, data in backup.items():
                path.write_bytes(data)
            self.assertEqual(run(folder), plans[name]["symptom"])

    def test_clean_replay(self):
        for name, expected in {"greeting":"Welcome", "invoice":"30", "shipping":"US-express"}.items():
            with self.subTest(name=name):
                self.assertEqual(plans[name]["expected"], expected)
                self.replay(name, plans[name]["edits"], expected)

    def test_theme_alone(self):
        self.replay("greeting", {"theme.txt":"dark"}, "Hello")
        self.assertEqual(set(plans["greeting"]["edits"]), {"config.txt"})

    def test_wrong_price(self):
        self.replay("invoice", {"units.txt":"3", "price.txt":"15"}, "45")
        self.assertEqual(set(plans["invoice"]["edits"]), {"units.txt"})

    def test_region_only(self):
        self.replay("shipping", {"region.txt":"US"}, "US-basic")

    def test_tier_only(self):
        self.replay("shipping", {"tier.txt":"express"}, "EU-express")

    def test_markdown(self):
        for name, plan in plans.items():
            self.assertEqual((ROOT / (name + ".md")).read_text(), render(name, plan))
