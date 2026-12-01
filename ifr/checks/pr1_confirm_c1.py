"""PR-1 confirmatory run C1 (PREREG/amendments/PR-1_C1_2026-11-30.md).

Calls the unchanged generator functions for each seed and reads Poisson cells from
simulate()'s return value; writes no fixture files. Refuses to overwrite its output.

Usage:
  python3 -m ifr.checks.pr1_confirm_c1 --out RESULTS/PR-1_C1_2026-11-30 [--seeds 1000-1999] [--control k1]
"""
import argparse
import json
import math
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

from ifr import expected as X
from ifr.fixtures import gen_rare_edges as G

POISSON = [c for c in X.CLASSES if c != "failover_only"]
PRIMARY = ("quarterly", 1, 90)
CONTROL_CELL = ("monthly", 100, 30)
Z_PRIMARY = 2.576
Z_SECONDARY = 3.32


def one_seed(args):
    seed, control = args
    edges = G.build_structure(seed)
    sampled = G.simulate(seed, edges, G.windows(seed), G.disturbances(seed), control)
    cls = {e["id"]: e["cls"] for e in edges}
    out = {}
    for (w, n), sm in sampled.items():
        for eid, v in sm.items():
            c = cls[eid]
            if c in POISSON:
                key = f"{c}|{n}|{w}"
                d, t = out.get(key, (0, 0))
                out[key] = (d + (v > 0), t + 1)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", default="1000-1999")
    ap.add_argument("--control", choices=["k1"])
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists():
        sys.exit(f"refusing to overwrite existing {out} (ADDENDUM S3)")
    lo, hi = map(int, a.seeds.split("-"))
    t0 = time.time()
    tot = {}
    with Pool() as pool:
        for part in pool.imap_unordered(one_seed, [(s, a.control) for s in range(lo, hi + 1)], chunksize=4):
            for k, (d, t) in part.items():
                D, T = tot.get(k, (0, 0))
                tot[k] = (D + d, T + t)
    cells = []
    for c in POISSON:
        for n in X.NS:
            for w in X.WS:
                d, t = tot[f"{c}|{n}|{w}"]
                p0 = X.p_poisson(X.RATES[c], w, n)
                var = t * p0 * (1 - p0)
                z = (d - t * p0) / math.sqrt(var) if var > 0 else float("nan")
                primary = (c, n, w) == PRIMARY
                thr = Z_PRIMARY if primary else Z_SECONDARY
                cells.append({"cls": c, "N": n, "W": w, "detected": d, "n": t, "p0": p0,
                              "expected": t * p0, "z": z, "var": var, "primary": primary,
                              "z_used_for_decision": var >= 10,
                              "flag": bool(var >= 10 and abs(z) >= thr)})
    prim = next(x for x in cells if x["primary"])
    if prim["z"] >= Z_PRIMARY:
        state = "REPRODUCED"
    elif prim["z"] <= -Z_PRIMARY:
        state = "DEFICIT"
    else:
        state = "RESOLVED"
    ctrl = next(x for x in cells if (x["cls"], x["N"], x["W"]) == CONTROL_CELL)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    res = {"spec": "PREREG/amendments/PR-1_C1_2026-11-30.md", "code_commit": commit, "seeds": [lo, hi],
           "control": a.control, "primary_state": state, "primary": prim,
           "control_cell": ctrl, "control_cell_detects": abs(ctrl["z"]) >= Z_PRIMARY,
           "secondary_flags": [x for x in cells if x["flag"] and not x["primary"]],
           "cells": cells, "runtime_s": round(time.time() - t0, 1)}
    out.mkdir(parents=True)
    (out / ("control_k1.json" if a.control else "main.json")).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("primary_state", "control_cell_detects", "runtime_s")}),
          "primary z=%.3f detected=%d expected=%.1f" % (prim["z"], prim["detected"], prim["expected"]),
          "secondary flags:", [(x["cls"], x["N"], x["W"], round(x["z"], 2)) for x in res["secondary_flags"]])


if __name__ == "__main__":
    main()
