"""PR-1 H decision function: the H.5 controls, plus refusal on an incomplete table."""
import unittest

from ifr.checks import pr1_hypotheses as H


class Controls(unittest.TestCase):
    def test_controls_give_stated_verdicts(self):
        ok, res = H.controls()
        self.assertTrue(ok, res)
        self.assertEqual(res["h11_at_0.95"]["H1.1"], "DOES_NOT_HOLD")
        self.assertEqual(res["h12_at_0.9499"]["H1.2"], "DOES_NOT_HOLD")
        self.assertEqual(res["both_hold"], {"H1.1": "HOLDS", "H1.2": "HOLDS"})

    def test_incomplete_table_refused(self):
        with self.assertRaises(ValueError):
            H.decide([{"class": "continuous", "N": 1, "W": 7, "recall": 1.0}])


if __name__ == "__main__":
    unittest.main()
