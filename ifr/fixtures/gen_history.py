"""Fixture generator for PR-8 (history dependence, ADDENDUM P12).

Spec: PREREG/PR-8.md. Truth is computed here with step-by-step code per class;
the rebuild in ifr/analysis/history_rebuild.py is written separately and shares
no transition or output code with this file (PR-8, "Self-validation mitigation").
Refuses to write into an existing directory (ADDENDUM S3). Python >= 3.12, stdlib only.

Usage:
  python3 -m ifr.fixtures.gen_history --out fixtures
"""
import argparse
import itertools
import json
import random
import sys
from pathlib import Path

CLASSES = ["M0", "M1", "M2", "M3_2", "M3_4"]
EVENTS = "FRX"
T = 12
N_PROBES = 4
K = 3
TRUNC_LS = [1, 2, 4, 8]
N_SHUFFLES = 20
SEEDS = range(30)


def _dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def depth(cls):
    return int(cls.split("_")[1]) if cls.startswith("M3") else None


def state_space(cls):
    if cls == "M0":
        return [None]
    if cls == "M1":
        return list(range(K + 1))
    if cls == "M2":
        return ["P", "B"]
    d = depth(cls)
    out = []
    for j in range(d + 1):
        for tup in itertools.product(EVENTS, repeat=j):
            out.append("-" * (d - j) + "".join(tup))
    return out


def initial_state(cls):
    return {"M0": None, "M1": 0, "M2": "P"}.get(cls, "-" * (depth(cls) or 0))


def first_reachable(order, reach):
    for u in order:
        if reach[u]:
            return u
    return "none"


def true_state(cls, events):
    """Step-by-step simulation, one branch per class."""
    if cls == "M0":
        return None
    if cls == "M1":
        c = 0
        for e in events:
            if e == "F" and c < K:
                c += 1
        return c
    if cls == "M2":
        mode = "P"
        for e in events:
            if e == "F":
                mode = "B"
            elif e == "X":
                mode = "P"
        return mode
    reg = "-" * depth(cls)
    for e in events:
        reg = reg[1:] + e
    return reg


def true_function(cls, state, prefs, table, reach):
    out = []
    for p in range(N_PROBES):
        if cls == "M1" and state == K:
            out.append("backup" if reach["backup"] else "none")
        elif cls == "M2" and state == "B":
            out.append("backup" if reach["backup"] else "none")
        elif cls.startswith("M3"):
            out.append(first_reachable(table[state][p], reach))
        else:
            out.append(first_reachable(prefs[p], reach))
    return out


def make_case(cls, seed):
    rng = random.Random(f"pr8:gen:{cls}:{seed}")
    reach = {"primary": rng.random() < 0.8, "backup": rng.random() < 0.8}
    prefs = [["primary", "backup"] if rng.random() < 0.5 else ["backup", "primary"] for _ in range(N_PROBES)]
    table = None
    if cls.startswith("M3"):
        table = {}
        for s in state_space(cls):
            table[s] = [["primary", "backup"] if rng.random() < 0.5 else ["backup", "primary"]
                        for _ in range(N_PROBES)]
    events = [rng.choice(EVENTS) for _ in range(T)]
    obs_probe = rng.randrange(N_PROBES)

    srng = random.Random(f"pr8:shuffle:{cls}:{seed}")
    shuffles = []
    for _ in range(N_SHUFFLES):
        sh = list(events)
        srng.shuffle(sh)
        shuffles.append(sh)

    state = true_state(cls, events)
    fn = true_function(cls, state, prefs, table, reach)

    artifact = {"cls": cls, "events": EVENTS, "n_probes": N_PROBES, "prefs": prefs,
                "s0": initial_state(cls), "state_space": state_space(cls)}
    if cls == "M1":
        artifact["k"] = K
    if table is not None:
        artifact["d"] = depth(cls)
        artifact["table"] = table
    records = {
        "artifact.json": artifact,
        "connections.json": {"primary": f"up-{seed:02d}-a", "backup": f"up-{seed:02d}-b"},
        "conditions.json": {"reachable": reach},
        "rec_obs.json": {"probe": obs_probe, "output": fn[obs_probe]},
        "rec_state.json": {"state": state},
        "rec_full.json": {"events": events},
        "rec_shuffled.json": {"shuffles": shuffles},
        "rec_multiset.json": {"counts": {e: events.count(e) for e in EVENTS}},
    }
    for L in TRUNC_LS:
        records[f"rec_trunc_{L}.json"] = {"events": events[-L:], "L": L}
    truth = {"state": state, "function": fn, "events": events}
    return records, truth


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    root = Path(a.out) / "history_dependence"
    if root.exists():
        sys.exit(f"refusing to overwrite existing {root} (ADDENDUM S3)")
    for cls in CLASSES:
        for seed in SEEDS:
            records, truth = make_case(cls, seed)
            d = root / cls / f"seed_{seed:02d}"
            for name, obj in records.items():
                _dump(d / name, obj)
            _dump(d / ("_" + "truth") / "truth.json", truth)
    _dump(root / "params.json", {"classes": CLASSES, "seeds": [SEEDS.start, SEEDS.stop - 1], "T": T,
                                 "k": K, "trunc_L": TRUNC_LS, "n_shuffles": N_SHUFFLES,
                                 "spec": "PREREG/PR-8.md"})
    print(f"wrote {root}")


if __name__ == "__main__":
    main()
