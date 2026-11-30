"""PREREG/README.md rule 4: analyzer code never reads ground truth."""
import ast
import tempfile
import unittest
from pathlib import Path

from ifr.observable import TRUTH_DIR, TruthAccessError, open_observable

ANALYSIS = Path(__file__).resolve().parents[1] / "ifr" / "analysis"


class TruthGuard(unittest.TestCase):
    def test_refuses_truth_path(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / TRUTH_DIR / "truth.json"
            p.parent.mkdir()
            p.write_text("{}")
            with self.assertRaises(TruthAccessError):
                open_observable(p)

    def test_analysis_modules_do_not_open_directly_or_name_truth(self):
        files = sorted(ANALYSIS.glob("*.py"))
        self.assertTrue(files)
        for f in files:
            src = f.read_text()
            self.assertNotIn(TRUTH_DIR, src, f"{f.name} names the ground-truth directory")
            for node in ast.walk(ast.parse(src)):
                if isinstance(node, ast.Call):
                    fn = node.func
                    name = fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", None)
                    self.assertNotIn(name, {"open", "read_text", "read_bytes", "load_json"},
                                     f"{f.name} calls {name}() directly; use open_observable")


if __name__ == "__main__":
    unittest.main()
