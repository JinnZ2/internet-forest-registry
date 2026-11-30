"""Fixture generator for PR-1 (forest_rare_edges) and PR-2 (forest_rare_edges_vestigial).

Spec: PREREG/PR-1.md, PREREG/PR-2.md, PREREG/amendments/PR-1_A1_2026-11-30.md.
Refuses to write into an existing directory (ADDENDUM S3). Python >= 3.12, stdlib only.

Usage:
  python3 -m ifr.fixtures.gen_rare_edges --out fixtures [--control k1|halfW] [--seeds 0-29]
"""
import argparse
import json
import random
import sys
from pathlib import Path

from ifr import expected as X

N_NODES = 200
N_REAL = 600
N_VEST = 60
FLAG_P = {"required": (0.7, 0.5), "vestigial": (0.3, 0.1)}   # (P declared, P documented), PR-2


def _dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def poisson_count(rng, mean):
    """Exact Poisson count by summing exponential inter-arrival times (unit rate over `mean`)."""
    t, n = rng.expovariate(1.0), 0
    while t < mean:
        n += 1
        t += rng.expovariate(1.0)
    return n


def build_structure(seed):
    rng = random.Random(seed)
    pairs = set()
    while len(pairs) < N_REAL + N_VEST:
        a, b = rng.randrange(N_NODES), rng.randrange(N_NODES)
        if a != b:
            pairs.add((a, b))
    pairs = sorted(pairs)
    rng.shuffle(pairs)
    labels = [c for c in X.CLASSES for _ in range(N_REAL // len(X.CLASSES))] + ["vestigial"] * N_VEST
    rng.shuffle(labels)
    edges = [{"id": f"e{i:04d}", "src": f"n{a:03d}", "dst": f"n{b:03d}", "cls": labels[i]}
             for i, (a, b) in enumerate(pairs)]
    return edges


def windows(seed):
    out = {}
    for idx, w in enumerate(X.WS):
        r = random.Random(seed * 1000 + idx)
        s = r.uniform(0.0, X.DAYS - w)
        out[w] = (s, s + w)
    return out


def disturbances(seed):
    r = random.Random(f"{seed}-disturbance")
    return [r.uniform(y0, y1 - X.H) for y0, y1 in X.YEARS]


def simulate(seed, edges, wins, dists, control=None):
    """Return {(W, N): {edge_id: sampled_packets}} for the 600 real edges."""
    k = 1 if control == "k1" else X.K
    out = {}
    for w in X.WS:
        s, e = wins[w]
        w_eff = w / 2 if control == "halfW" else w
        tr = random.Random(f"{seed}-traffic-W{w}")
        counts = {}
        for ed in edges:
            c = ed["cls"]
            if c == "vestigial":
                continue
            if c == "failover_only":
                L = X.overlap_length(s, w_eff, dists)
                mean = X.FAIL_RATE * L
            else:
                mean = X.RATES[c] * w_eff
            counts[ed["id"]] = poisson_count(tr, mean) if mean > 0 else 0
        for n in X.NS:
            sm = random.Random(f"{seed}-sample-W{w}-N{n}")
            p = 1.0 / n
            out[(w, n)] = {eid: (sm.binomialvariate(k * a, p) if a else 0) for eid, a in counts.items()}
    return out


def write_flows(path, sampled):
    lines = ["edge_id,sampled_packets"] + [f"{eid},{v}" for eid, v in sorted(sampled.items()) if v > 0]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def generate(out_root, seeds, control=None):
    out_root = Path(out_root)
    fam1 = out_root / "forest_rare_edges"
    fam2 = out_root / "forest_rare_edges_vestigial"
    for d in (fam1, fam2):
        if d.exists():
            sys.exit(f"refusing to overwrite existing directory: {d}")
    # Expected values are written before any traffic is simulated (PR-1).
    _dump(fam1 / "_truth" / "expected.json", {"control": control, "rows": X.expected_table()})
    params = {"n_nodes": N_NODES, "n_real": N_REAL, "n_vestigial": N_VEST, "k": X.K, "days": X.DAYS,
              "disturbance_days": X.H, "failover_rate_per_day": X.FAIL_RATE, "rates_per_day": X.RATES,
              "N": X.NS, "W": X.WS, "flag_p": FLAG_P, "control": control, "seeds": list(seeds)}
    _dump(fam1 / "_truth" / "params.json", params)
    _dump(fam2 / "_truth" / "params.json", params)
    for seed in seeds:
        edges = build_structure(seed)
        wins = windows(seed)
        dists = disturbances(seed)
        real = [e for e in edges if e["cls"] != "vestigial"]
        d1, d2 = fam1 / f"seed_{seed:02d}", fam2 / f"seed_{seed:02d}"
        obs_windows = {str(w): list(v) for w, v in wins.items()}
        _dump(d1 / "graph.json", {"nodes": [f"n{i:03d}" for i in range(N_NODES)],
                                  "edges": [{k: e[k] for k in ("id", "src", "dst")} for e in sorted(real, key=lambda e: e["id"])]})
        _dump(d1 / "observation.json", {"windows_days": obs_windows})
        _dump(d1 / "_truth" / "truth.json", {"edge_class": {e["id"]: e["cls"] for e in real},
                                             "disturbance_starts_days": dists, "windows_days": obs_windows})
        sampled = simulate(seed, edges, wins, dists, control)
        for (w, n), sm in sampled.items():
            write_flows(d1 / f"flows_W{w}_N{n}.csv", sm)
        # PR-2: same traffic (90-day window), plus 60 vestigial edges with no traffic, plus config/doc flags.
        fr = random.Random(f"{seed}-flags")
        declared, documented = [], []
        for e in sorted(edges, key=lambda e: e["id"]):
            pc, pd = FLAG_P["vestigial" if e["cls"] == "vestigial" else "required"]
            if fr.random() < pc:
                declared.append(e["id"])
            if fr.random() < pd:
                documented.append(e["id"])
        _dump(d2 / "graph.json", {"nodes": [f"n{i:03d}" for i in range(N_NODES)],
                                  "edges": [{k: e[k] for k in ("id", "src", "dst")} for e in sorted(edges, key=lambda e: e["id"])]})
        _dump(d2 / "observation.json", {"windows_days": {"90": list(wins[90])}})
        _dump(d2 / "config.json", {"declared_edges": declared})
        _dump(d2 / "docs.json", {"documented_edges": documented})
        _dump(d2 / "_truth" / "truth.json", {"edge_truth": {e["id"]: ("vestigial" if e["cls"] == "vestigial" else "required") for e in edges},
                                             "edge_class": {e["id"]: e["cls"] for e in edges}})
        for n in X.NS:
            write_flows(d2 / f"flows_W90_N{n}.csv", sampled[(90, n)])


def _seeds(s):
    a, _, b = s.partition("-")
    return range(int(a), int(b or a) + 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--control", choices=["k1", "halfW"])
    ap.add_argument("--seeds", default="0-29")
    a = ap.parse_args()
    generate(a.out, _seeds(a.seeds), a.control)
