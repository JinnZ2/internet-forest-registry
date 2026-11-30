"""ADDENDUM P15: the registry rebuild never assumes the default state.

Implementation test on the PR-8 fixtures. Not a pre-registered result: it checks that
rebuild_default() is never wrong for any combination of preserved records.
"""
import itertools
import json
import unittest
from pathlib import Path

from ifr.analysis.history_rebuild import SET_RECORDS, rebuild, rebuild_default

FX = Path(__file__).resolve().parents[1] / "fixtures" / "history_dependence"
OPTIONAL = list(SET_RECORDS) + ["obs"]


class P15(unittest.TestCase):
    def test_never_wrong_and_never_default_guess(self):
        cases = sorted(FX.glob("*/seed_*"))
        self.assertEqual(len(cases), 150)
        for case in cases:
            truth = tuple(json.loads((case / ("_" + "truth") / "truth.json").read_text())["function"])
            none_set = rebuild(case, "none_set")[0]
            self.assertEqual(rebuild_default(case, []), none_set, case)
            for n in range(len(OPTIONAL) + 1):
                for combo in itertools.combinations(OPTIONAL, n):
                    for extra in ((), ("state",), ("full",)):
                        got = rebuild_default(case, combo + extra)
                        self.assertIn(truth, got, f"{case} {combo + extra}")
                        if extra:
                            self.assertEqual(len(got), 1)

    def test_rejects_unknown_record(self):
        with self.assertRaises(ValueError):
            rebuild_default(next(FX.glob("*/seed_*")), ["none_default"])


if __name__ == "__main__":
    unittest.main()
