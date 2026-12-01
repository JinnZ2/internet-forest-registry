"""PR-8 check: score every rebuild against truth, run controls, evaluate K1-K8.

Lives in ifr/checks/ because it reads ground truth on purpose (scoring and controls).
Refuses to overwrite its output directory (ADDENDUM S3).

Usage:
  python3 -m ifr.checks.pr8_check --fixtures fixtures/history_dependence --out RESULTS/<dir>
"""
import argparse
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from ifr.analysis.history_rebuild import rebuild

ARMS = ["none_default", "none_set", "none_default_obs", "state", "full", "shuffled", "multiset",
        "trunc_1", "trunc_2", "trunc_4", "trunc_8"]
SET_ARMS = {"none_set", "multiset", "trunc_1", "trunc_2", "trunc_4", "trunc_8"}
FLIP = {"primary": "backup", "backup": "none", "none": "primary"}


def score(cands, truth):
    t = tuple(truth)
    if t not in cands:
        return "WRONG"
    return "EXACT" if len(cands) == 1 else "AMBIGUOUS"


def truth_of(case):
    return json.loads((case / ("_" + "truth") / "truth.json").read_text())


def run(fx):
    params = json.loads((fx / "params.json").read_text())
    rows = []          # one per (cls, seed, arm[, shuffle])
    controls = {"C-oracle": defaultdict(int), "C-flip": defaultdict(int)}
    for cls in params["classes"]:
        for case in sorted((fx / cls).glob("seed_*")):
            seed = int(case.name.split("_")[1])
            tr = truth_of(case)
            fn = tr["function"]
            controls["C-oracle"][score([tuple(fn)], fn)] += 1
            flipped = list(fn)
            flipped[0] = FLIP[flipped[0]]
            controls["C-flip"][score([tuple(flipped)], fn)] += 1
            last = tr["events"]
            for arm in ARMS:
                cands, extra = rebuild(case, arm)
                if extra.get("per_shuffle"):
                    for i, c in enumerate(cands):
                        rows.append({"cls": cls, "seed": seed, "arm": arm, "shuffle": i,
                                     "outcome": score([c], fn), "n_cand": 1})
                    continue
                r = {"cls": cls, "seed": seed, "arm": arm, "outcome": score(cands, fn), "n_cand": len(cands)}
                if arm == "none_default_obs":
                    r["visible"] = extra["visible"]
                if arm.startswith("trunc_"):
                    L = int(arm.split("_")[1])
                    r["window_has_F_or_X"] = any(e in "FX" for e in last[-L:])
                rows.append(r)
    return params, rows, {k: dict(v) for k, v in controls.items()}


def evaluate(params, rows):
    by = defaultdict(list)
    for r in rows:
        by[(r["cls"], r["arm"])].append(r)
    allc = params["classes"]
    oc = lambda cls, arm: [r["outcome"] for r in by[(cls, arm)]]
    K = {}
    K["K1"] = all(o != "WRONG" for c in allc for a in SET_ARMS for o in oc(c, a))
    K["K2"] = all(o == "EXACT" for c in allc for o in oc(c, "state"))
    K["K3"] = all(o == "EXACT" for c in allc for o in oc(c, "full"))
    K["K4"] = all(o == "EXACT" for a in ARMS for o in oc("M0", a))
    K["K5"] = all(o == "EXACT" for a in ("shuffled", "multiset") for o in oc("M1", a))
    K["K6"] = all(any(o == "WRONG" for o in oc(c, "shuffled")) for c in ("M2", "M3_2", "M3_4"))
    k7 = True
    for c in ("M3_2", "M3_4"):
        d = int(c.split("_")[1])
        for L in params["trunc_L"]:
            if L >= d:
                k7 &= all(o == "EXACT" for o in oc(c, f"trunc_{L}"))
    for L in params["trunc_L"]:
        k7 &= all(r["outcome"] == "EXACT" for r in by[("M2", f"trunc_{L}")] if r["window_has_F_or_X"])
    K["K7"] = k7
    K["K8"] = all(any(o == "WRONG" for o in oc(c, "none_default")) for c in ("M1", "M2", "M3_2", "M3_4"))

    table = {}
    for (cls, arm), rs in sorted(by.items()):
        n = len(rs)
        cnt = defaultdict(int)
        for r in rs:
            cnt[r["outcome"]] += 1
        e = {"n": n, "EXACT": cnt["EXACT"], "AMBIGUOUS": cnt["AMBIGUOUS"], "WRONG": cnt["WRONG"],
             "mean_candidates": round(sum(r["n_cand"] for r in rs) / n, 3)}
        if arm == "none_default_obs":
            wrong = [r for r in rs if r["outcome"] == "WRONG"]
            e["wrong_visible"] = sum(r["visible"] for r in wrong)
            e["wrong_silent"] = len(wrong) - e["wrong_visible"]
        table.setdefault(cls, {})[arm] = e

    ladder = [("nothing beyond A, R, C", "none_set"), ("counts", "multiset")] + \
             [(f"last {L} events", f"trunc_{L}") for L in params["trunc_L"]] + \
             [("current state", "state"), ("full history", "full")]
    minimal = {}
    for cls in allc:
        minimal[cls] = next((name for name, arm in ladder
                             if table[cls][arm]["EXACT"] == table[cls][arm]["n"]), "none of the listed records")
    return K, table, minimal


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists():
        sys.exit(f"refusing to overwrite existing {out} (ADDENDUM S3)")
    params, rows, controls = run(Path(a.fixtures))
    K, table, minimal = evaluate(params, rows)
    n_cases = sum(len(list((Path(a.fixtures) / c).glob("seed_*"))) for c in params["classes"])
    controls_ok = controls["C-oracle"] == {"EXACT": n_cases} and controls["C-flip"] == {"WRONG": n_cases}
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = "unknown"
    out.mkdir(parents=True)
    res = {"spec": "PREREG/PR-8.md", "code_commit": commit, "controls": controls, "controls_ok": controls_ok,
           "K": K, "all_K_hold": all(K.values()), "minimal_record": minimal, "table": table}
    (out / "results.json").write_text(json.dumps(res, indent=1, sort_keys=True) + "\n")
    with open(out / "rows.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    print(json.dumps({"controls_ok": controls_ok, "K": K, "minimal_record": minimal}, indent=1))


if __name__ == "__main__":
    main()
