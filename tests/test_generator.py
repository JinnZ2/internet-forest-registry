"""Generator determinism, refuse-to-overwrite, and fixture shape (PR-1_A1 A1.4)."""
import hashlib
import json
import math
import random
import tempfile
import unittest
from pathlib import Path

from ifr import expected as X
from ifr.fixtures import gen_rare_edges as G


def tree_hash(root):
    h = hashlib.sha256()
    for p in sorted(Path(root).rglob("*")):
        if p.is_file():
            h.update(str(p.relative_to(root)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()


class Generator(unittest.TestCase):
    def test_deterministic_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            G.generate(a, [3, 7])
            G.generate(b, [3, 7])
            self.assertEqual(tree_hash(a), tree_hash(b))
            with self.assertRaises(SystemExit):
                G.generate(a, [3])

    def test_shape(self):
        edges = G.build_structure(5)
        self.assertEqual(len(edges), 660)
        self.assertEqual(len({(e["src"], e["dst"]) for e in edges}), 660)
        counts = {}
        for e in edges:
            counts[e["cls"]] = counts.get(e["cls"], 0) + 1
        self.assertEqual(counts, {**{c: 100 for c in X.CLASSES}, "vestigial": 60})
        self.assertTrue(all(e["src"] != e["dst"] for e in edges))

    def test_observable_files_carry_no_class(self):
        with tempfile.TemporaryDirectory() as a:
            G.generate(a, [1])
            for fam in ("forest_rare_edges", "forest_rare_edges_vestigial"):
                g = json.loads((Path(a) / fam / "seed_01" / "graph.json").read_text())
                self.assertTrue(all(set(e) == {"id", "src", "dst"} for e in g["edges"]))

    def test_poisson_count_mean(self):
        r = random.Random(0)
        xs = [G.poisson_count(r, 3.0) for _ in range(20000)]
        m = sum(xs) / len(xs)
        self.assertLess(abs(m - 3.0), 4 * math.sqrt(3.0 / len(xs)))


class Expected(unittest.TestCase):
    def test_failover_exact_matches_monte_carlo(self):
        r = random.Random(12345)
        for w, n in ((7, 1000), (90, 100)):
            p_ov, p_det = X.failover_exact(w, n, grid=20000)
            rate = X.FAIL_RATE * X.q_of(n)
            M, ov, det = 200000, 0, 0.0
            for _ in range(M):
                s = r.uniform(0, X.DAYS - w)
                ds = [r.uniform(y0, y1 - X.H) for y0, y1 in X.YEARS]
                L = X.overlap_length(s, w, ds)
                ov += L > 0
                det += 1 - math.exp(-rate * L)
            self.assertLess(abs(ov / M - p_ov), 4 * math.sqrt(p_ov * (1 - p_ov) / M) + 1e-4)
            self.assertLess(abs(det / M - p_det), 4 * math.sqrt(p_det / M) + 1e-4)


if __name__ == "__main__":
    unittest.main()
