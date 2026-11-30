"""PR-1 implementation check, as filed and as amended (PR-1_A1_2026-11-30).

This evaluator may read ground truth; the analyzer (ifr.analysis.flow_detect) may not.
It does NOT assess H1.1, H1.2 or the "real graph" claim; it only checks whether the
simulator matches the stated model.

Usage: python3 -m ifr.checks.pr1_impl_check --fixtures fixtures/forest_rare_edges --out RESULTS/<dir>
"""
import argparse
import json
import math
import sys
from pathlib import Path

from ifr import expected as X
from ifr.analysis.flow_detect import detected_edges

Z99 = 2.5758293035489004


def wilson(k, n, z=Z99):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def poisson_binomial_pvalue(ps, k):
    """Exact two-sided p-value: sum of P(X=j) over j with P(X=j) <= P(X=k)."""
    dist = [1.0]
    for p in ps:
        nxt = [0.0] * (len(dist) + 1)
        for j, v in enumerate(dist):
            nxt[j] += v * (1 - p)
            nxt[j + 1] += v * p
        dist = nxt
    if k >= len(dist):
        return 0.0
    pk = dist[k]
    return min(1.0, sum(v for v in dist if v <= pk * (1 + 1e-9)))


def run(fix_root):
    fix_root = Path(fix_root)
    exp = json.loads((fix_root / "_truth" / "expected.json").read_text())
    params = json.loads((fix_root / "_truth" / "params.json").read_text())
    seeds = params["seeds"]
    rows = {(r["class"], r["N"], r["W"]): r for r in exp["rows"]}
    tally = {}            # (cls, N, W) -> [detected, total]
    fo = {}               # (N, W) -> list of (L_i, detected_i, total_i)
    for seed in seeds:
        d = fix_root / f"seed_{seed:02d}"
        truth = json.loads((d / "_truth" / "truth.json").read_text())
        cls = truth["edge_class"]
        for w in X.WS:
            s, _ = truth["windows_days"][str(w)]
            L = X.overlap_length(s, w, truth["disturbance_starts_days"])
            for n in X.NS:
                det = detected_edges(d / f"flows_W{w}_N{n}.csv")
                per = {}
                for eid, c in cls.items():
                    t = per.setdefault(c, [0, 0])
                    t[0] += eid in det
                    t[1] += 1
                for c, (a, b) in per.items():
                    tt = tally.setdefault((c, n, w), [0, 0])
                    tt[0] += a
                    tt[1] += b
                a, b = per["failover_only"]
                fo.setdefault((n, w), []).append((L, a, b))
    cells = []
    for c in X.CLASSES:
        for n in X.NS:
            for w in X.WS:
                k, tot = tally[(c, n, w)]
                r = rows[(c, n, w)]
                lo, hi = wilson(k, tot)
                cell = {"class": c, "N": n, "W": w, "detected": k, "trials": tot, "recall": k / tot,
                        "wilson99": [lo, hi], "p_as_filed": r["p_as_filed"], "p_exact": r["p_exact"],
                        "pass_as_filed": lo <= r["p_as_filed"] <= hi}
                if c == "failover_only":
                    recs = fo[(n, w)]
                    n_ov = sum(1 for L, _, _ in recs if L > 0)
                    olo, ohi = wilson(n_ov, len(recs))
                    a_ok = olo <= r["p_overlap"] <= ohi
                    leak = sum(a for L, a, _ in recs if L == 0)
                    rate = X.FAIL_RATE * X.q_of(n)
                    ps, kk = [], 0
                    for L, a, b in recs:
                        if L > 0:
                            ps += [1 - math.exp(-rate * L)] * b
                            kk += a
                    pval = poisson_binomial_pvalue(ps, kk) if ps else (1.0 if kk == 0 else 0.0)
                    b_ok = leak == 0 and pval >= 0.01
                    cell.update({"fixtures_with_overlap": n_ov, "p_overlap": r["p_overlap"],
                                 "overlap_wilson99_n30": [olo, ohi], "subcheck_A_pass": a_ok,
                                 "detections_without_overlap": leak, "conditional_expected": sum(ps),
                                 "conditional_pvalue": pval, "subcheck_B_pass": b_ok,
                                 "pass_amended": a_ok and b_ok})
                else:
                    cell["pass_amended"] = cell["pass_as_filed"]
                cells.append(cell)
    fail_f = sum(not c["pass_as_filed"] for c in cells)
    fail_a = sum(not c["pass_amended"] for c in cells)
    return {"fixtures": str(fix_root), "control": params.get("control"), "seeds": seeds,
            "cells": cells, "failing_cells_as_filed": fail_f, "failing_cells_amended": fail_a,
            "verdict_as_filed": "PASS" if fail_f <= 2 else "IMPLEMENTATION_FAULT",
            "verdict_amended": "PASS" if fail_a <= 2 else "IMPLEMENTATION_FAULT"}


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
    print(json.dumps({k: v for k, v in res.items() if k != "cells"}, indent=1))
