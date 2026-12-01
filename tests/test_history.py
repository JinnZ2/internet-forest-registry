"""PR-8 support tests: multiset rebuild equals brute force; generator refuses overwrite."""
import itertools
import tempfile
import unittest
from pathlib import Path

from ifr.analysis.history_rebuild import Model
from ifr.fixtures import gen_history as G


class History(unittest.TestCase):
    def test_multiset_matches_brute_force(self):
        with tempfile.TemporaryDirectory() as d:
            G.main(["--out", d])
            root = Path(d) / "history_dependence"
            for cls in G.CLASSES:
                for seed in range(3):
                    m = Model(root / cls / f"seed_{seed:02d}")
                    counts = {"F": 2, "R": 1, "X": 2}
                    events = "".join(e * n for e, n in counts.items())
                    brute = {m.replay(m.s0, p) for p in set(itertools.permutations(events))}
                    self.assertEqual(set(m.end_states_multiset(counts)), brute, f"{cls} seed {seed}")

    def test_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "history_dependence").mkdir()
            with self.assertRaises(SystemExit):
                G.main(["--out", d])


if __name__ == "__main__":
    unittest.main()
