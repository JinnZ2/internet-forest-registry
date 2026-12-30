"""PR-2 check: false-vestigial rate of the 90-day no-traffic rule (PREREG/PR-2.md).

Rules compared, applied to the forest_rare_edges_vestigial fixtures (seeds 0-29,
60 truly vestigial edges per fixture, window fixed at 90 days):

  R-traffic: no sampled traffic in the 90-day window
  R-example: R-traffic AND not declared in config
  R-full:    R-example AND not documented

Metrics per rule, sampling N and activity class, pooled over seeds with a 95%
Wilson interval. Refuses to overwrite existing output (ADDENDUM S3).

Usage: python3 -m ifr.checks.pr2_false_vestigial --fixtures fixtures/forest_rare_edges_vestigial --out RESULTS/<dir>/main.json
"""
import argparse
import json
import math
import sys
from pathlib import Path

from ifr import expected as X
from ifr.analysis.flow_detect import detected_edges

RULES = ("R-traffic", "R-example", "R-full")
Z95 = 1.959963984540054


def wilson(k, n, z=Z95):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def rule_labels(rule, edges, detected, declared, documented):
    """Return the set of edge ids the rule labels vestigial."""
    if rule == "R-traffic":
        return {e for e in edges if e not in detected}
    if rule == "R-example":
        return {e for e in edges if e not in detected and e not in declared}
    if rule == "R-full":
        return {e for e in edges if e not in detected and e not in declared and e not in documented}
    raise ValueError(rule)


def run(fix_root):
    fix_root = Path(fix_root)
    params = json.loads((fix_root / "_truth" / "params.json").read_text())
    seeds = params["seeds"]
    if seeds != list(range(30)):
        raise ValueError("PR-2 uses the PR-1 fixture seeds 0-29 only; got %s" % seeds)
    if params["n_vestigial"] != 60 or params["n_real"] != 600:
        raise ValueError("fixture shape does not match PR-2 (600 real + 60 vestigial required)")
    # tallies: (rule, N, class) -> [labelled_vestigial, total] for required edges
    #           (rule, N)        -> same, for truly vestigial edges
    fv = {(r, n, c): [0, 0] for r in RULES for n in X.NS for c in X.CLASSES}
    vr = {(r, n): [0, 0] for r in RULES for n in X.NS}
    abstain = {(r, n): 0 for r in RULES for n in X.NS}
    for seed in seeds:
        d = fix_root / f"seed_{seed:02d}"
        truth = json.loads((d / "_truth" / "truth.json").read_text())
        edge_truth, edge_class = truth["edge_truth"], truth["edge_class"]
        edges = list(edge_truth)
        required = [e for e in edges if edge_truth[e] == "required"]
        vestigial = [e for e in edges if edge_truth[e] == "vestigial"]
        if len(required) != 600 or len(vestigial) != 60:
            raise ValueError("seed %d: %d required / %d vestigial, PR-2 requires 600/60"
                             % (seed, len(required), len(vestigial)))
        counts = {}
        for e in required:
            counts[edge_class[e]] = counts.get(edge_class[e], 0) + 1
        if sorted(counts.values()) != [100] * 6:
            raise ValueError("seed %d: required class sizes %s, PR-2 requires 100 each" % (seed, counts))
        declared = set(json.loads((d / "config.json").read_text())["declared_edges"])
        documented = set(json.loads((d / "docs.json").read_text())["documented_edges"])
        for n in X.NS:
            detected = detected_edges(d / f"flows_W90_N{n}.csv")
            for r in RULES:
                lab = rule_labels(r, edges, detected, declared, documented)
                for e in required:
                    t = fv[(r, n, edge_class[e])]
                    t[0] += e in lab
                    t[1] += 1
                for e in vestigial:
                    t = vr[(r, n)]
                    t[0] += e in lab
                    t[1] += 1
                    abstain[(r, n)] += e not in lab
    cells = []
    for r in RULES:
        for n in X.NS:
            for c in X.CLASSES:
                k, tot = fv[(r, n, c)]
                lo, hi = wilson(k, tot)
                cells.append({"rule": r, "N": n, "class": c,
                              "false_vestigial_labelled": k, "required_edges": tot,
                              "false_vestigial_rate": k / tot, "wilson95_pooled": [lo, hi]})
            k, tot = vr[(r, n)]
            lo, hi = wilson(k, tot)
            cells.append({"rule": r, "N": n, "class": "vestigial(truth)",
                          "vestigial_labelled": k, "truly_vestigial": tot,
                          "vestigial_recall": k / tot, "wilson95_pooled": [lo, hi],
                          "correct_abstentions_missed_removals": abstain[(r, n)]})
    # Decision criteria (PR-2, point estimates, every cell)
    bad = [c for c in cells if "false_vestigial_rate" in c and c["false_vestigial_rate"] > 0]
    rfull = [c for c in cells if c["rule"] == "R-full" and "false_vestigial_rate" in c]
    rfull_zero = all(c["false_vestigial_rate"] == 0 for c in rfull)
    # H2.1: R-traffic and R-example both above 0 for quarterly, yearly, failover_only
    # at every N, and R-full too, at a lower rate.
    h21_classes = ("quarterly", "yearly", "failover_only")
    def rates(r, cs):
        return [c["false_vestigial_rate"] for c in cells if c["rule"] == r and c["class"] in cs]
    rt = rates("R-traffic", h21_classes)
    re = rates("R-example", h21_classes)
    rf = rates("R-full", h21_classes)
    ok_shape = (len(rt) == 9 and len(re) == 9 and len(rf) == 9
                and all(v > 0 for v in rt + re + rf))
    pairwise_lower = all(rfv < tv for rfv, tv in zip(rf, rt))
    h21 = {"verdict": ("HOLDS" if ok_shape and pairwise_lower else "DOES_NOT_HOLD"),
           "R-traffic_positive_in_all_9_cells": all(v > 0 for v in rt),
           "R-example_positive_in_all_9_cells": all(v > 0 for v in re),
           "R-full_positive_in_all_9_cells": all(v > 0 for v in rf),
           "R_full_below_R_traffic_cellwise": pairwise_lower}
    decision = {
        "any_rule_false_vestigial_above_0": bool(bad),
        "cells_above_0": [(c["rule"], c["N"], c["class"], c["false_vestigial_rate"]) for c in bad],
        "required_action_if_true": ("README and the ledger generator must say the rule alone "
                                    "cannot propose removal; any removal proposal also needs "
                                    "the PR-4 regime test."),
        "R_full_zero_in_every_cell": rfull_zero,
        "R_full_zero_note_if_true": ("Reported as conditional on the made-up config/documentation "
                                      "probabilities in PR-2, not as evidence the rule is safe."),
    }
    return {
        "protocol": "PREREG/PR-2.md (filed 2026-11-30, hash 904d2b3e...)",
        "fixtures": str(fix_root), "seeds": seeds, "window_days": 90,
        "flag_probabilities": params["flag_p"],
        "flag_probabilities_note": ("P(declared)/P(documented) are made up. They set the "
                                     "absolute rates of R-example and R-full and the vestigial "
                                     "recall/abstention split. They do not affect R-traffic at "
                                     "all, and not whether the >0 criterion fires."),
        "decision": decision, "H2.1": h21, "cells": cells,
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
    print(json.dumps({"decision": res["decision"], "H2.1": res["H2.1"]}, indent=1))
