"""PR-1 hypothesis assessment H1.1 / H1.2 (PREREG/amendments/PR-1_H_2026-11-30.md).

Evaluator: it may read ground truth (edge classes) to form denominators. Detection
comes only from the analyzer, ifr.analysis.flow_detect, which reads observable files.
The decision uses pooled point-estimate recall against 0.95, exactly as PR-1 states.
Intervals, robustness, text-scope and per-fixture spread are reported, not decided on.

Usage: python3 -m ifr.checks.pr1_hypotheses --fixtures fixtures/forest_rare_edges --out RESULTS/<dir>/h.json
"""
import argparse
import json
import math
import statistics
import sys
from pathlib import Path

from ifr import expected as X
from ifr.analysis.flow_detect import detected_edges

THRESH = 0.95
Z95 = 1.959963984540054
H11_CLASSES = ("quarterly", "yearly", "failover_only")
H11_NS = (100, 1000)
TEXT_SCOPE_EXTRA = [("monthly", 7)]          # H.4: mean gap 30 d > W = 7 d; not in the filed rule


def wilson(k, n, z=Z95):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def decide(cells):
    """cells: list of {class, N, W, recall}. Returns the two filed verdicts. Point estimates only."""
    h11 = [c for c in cells if c["class"] in H11_CLASSES and c["N"] in H11_NS]
    h12 = [c for c in cells if c["class"] == "continuous"]
    if len(h11) != 18 or len(h12) != 9:
        raise ValueError("decision cells missing: H1.1 %d/18, H1.2 %d/9" % (len(h11), len(h12)))
    h11_bad = [c for c in h11 if not c["recall"] < THRESH]
    h12_bad = [c for c in h12 if not c["recall"] >= THRESH]
    return {
        "H1.1": {"verdict": "HOLDS" if not h11_bad else "DOES_NOT_HOLD", "cells": 18,
                 "cells_against": [(c["class"], c["N"], c["W"], c["recall"]) for c in h11_bad],
                 "max_recall": max(c["recall"] for c in h11)},
        "H1.2": {"verdict": "HOLDS" if not h12_bad else "DOES_NOT_HOLD", "cells": 9,
                 "cells_against": [(c["class"], c["N"], c["W"], c["recall"]) for c in h12_bad],
                 "min_recall": min(c["recall"] for c in h12)},
    }


def controls():
    """H.5: the decision function on constructed tables; each must give the stated verdict."""
    def table(h11_val=0.1, h12_val=1.0):
        out = []
        for c in X.CLASSES:
            for n in X.NS:
                for w in X.WS:
                    r = 0.5
                    if c in H11_CLASSES and n in H11_NS:
                        r = h11_val
                    if c == "continuous":
                        r = h12_val
                    out.append({"class": c, "N": n, "W": w, "recall": r})
        return out
    res = {}
    t = table()
    res["both_hold"] = decide(t)
    t = table()
    next(c for c in t if c["class"] == "yearly" and c["N"] == 1000)["recall"] = 0.95
    res["h11_at_0.95"] = decide(t)
    t = table()
    next(c for c in t if c["class"] == "continuous")["recall"] = 0.9499
    res["h12_at_0.9499"] = decide(t)
    ok = (res["both_hold"]["H1.1"]["verdict"] == "HOLDS" and res["both_hold"]["H1.2"]["verdict"] == "HOLDS"
          and res["h11_at_0.95"]["H1.1"]["verdict"] == "DOES_NOT_HOLD"
          and res["h12_at_0.9499"]["H1.2"]["verdict"] == "DOES_NOT_HOLD")
    return ok, {k: {h: v[h]["verdict"] for h in ("H1.1", "H1.2")} for k, v in res.items()}


def run(fix_root):
    fix_root = Path(fix_root)
    exp = json.loads((fix_root / "_truth" / "expected.json").read_text())
    params = json.loads((fix_root / "_truth" / "params.json").read_text())
    seeds = params["seeds"]
    if seeds != list(range(30)):
        raise ValueError("PR-1 H uses seeds 0-29 only; got %s" % seeds)
    pexact = {(r["class"], r["N"], r["W"]): r["p_exact"] for r in exp["rows"]}
    per_fixture = {}     # (cls, N, W) -> [recall per seed]
    tally = {}
    for seed in seeds:
        d = fix_root / f"seed_{seed:02d}"
        cls = json.loads((d / "_truth" / "truth.json").read_text())["edge_class"]
        counts = {}
        for c in cls.values():
            counts[c] = counts.get(c, 0) + 1
        if sorted(counts.values()) != [100] * 6:
            raise ValueError("seed %d: class sizes %s, PR-1 requires 100 each" % (seed, counts))
        for w in X.WS:
            for n in X.NS:
                det = detected_edges(d / f"flows_W{w}_N{n}.csv")
                per = {}
                for eid, c in cls.items():
                    per[c] = per.get(c, 0) + (eid in det)
                for c, k in per.items():
                    per_fixture.setdefault((c, n, w), []).append(k / 100)
                    t = tally.setdefault((c, n, w), [0, 0])
                    t[0] += k
                    t[1] += 100
    cells = []
    for c in X.CLASSES:
        for n in X.NS:
            for w in X.WS:
                k, tot = tally[(c, n, w)]
                fr = per_fixture[(c, n, w)]
                mean_fix = statistics.fmean(fr)
                lo, hi = wilson(k, tot)
                cell = {"class": c, "N": n, "W": w, "detected": k, "trials": tot, "recall": k / tot,
                        "recall_mean_of_fixtures": mean_fix, "p_exact": pexact[(c, n, w)],
                        "support": "recall>=0.95" if k / tot >= THRESH else "recall<0.95",
                        "wilson95_pooled": [lo, hi],
                        "fixture_min": min(fr), "fixture_max": max(fr)}
                if c == "failover_only":
                    sd = statistics.stdev(fr)
                    h = Z95 * sd / math.sqrt(len(fr))
                    cell["fixture_level_95"] = [max(0.0, mean_fix - h), min(1.0, mean_fix + h)]
                role = []
                if c in H11_CLASSES and n in H11_NS:
                    role.append("H1.1")
                if c == "continuous":
                    role.append("H1.2")
                if (c, w) in TEXT_SCOPE_EXTRA and n in H11_NS:
                    role.append("text-scope, not in the filed rule")
                cell["role"] = role
                if "H1.1" in role:
                    ub = cell.get("fixture_level_95", [lo, hi])[1]
                    cell["robustness_upper_below_0.95"] = ub < THRESH
                if "H1.2" in role:
                    cell["robustness_lower_at_least_0.95"] = lo >= THRESH
                cells.append(cell)
    if any(abs(c["recall"] - c["recall_mean_of_fixtures"]) > 1e-12 for c in cells):
        raise ValueError("pooled recall differs from mean of fixture recalls")
    ctrl_ok, ctrl = controls()
    dec = decide(cells)
    if not ctrl_ok:
        for h in dec.values():
            h["verdict"] = "UNTESTED"
    text_scope = [c for c in cells if "text-scope, not in the filed rule" in c["role"]]
    return {
        "protocol": "PREREG/PR-1.md + PREREG/amendments/PR-1_H_2026-11-30.md",
        "fixtures": str(fix_root), "seeds": seeds,
        "controls_ok": ctrl_ok, "controls": ctrl,
        "decision": dec,
        "robustness": {
            "H1.1_all_upper_bounds_below_0.95": all(c.get("robustness_upper_below_0.95", True) for c in cells),
            "H1.2_all_lower_bounds_at_least_0.95": all(c.get("robustness_lower_at_least_0.95", True) for c in cells)},
        "text_scope_cells": [(c["class"], c["N"], c["W"], c["recall"]) for c in text_scope],
        "support_region": [(c["class"], c["N"], c["W"]) for c in cells if c["support"] == "recall>=0.95"],
        "cells": cells,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        sys.exit(f"refusing to overwrite existing output: {out}")
    res = run(a.fixtures)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("controls_ok", "decision", "robustness", "text_scope_cells")}, indent=1))
