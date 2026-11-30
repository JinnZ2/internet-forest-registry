"""Rebuild a piece's function from preserved records (PR-8).

Reads records only through open_observable (PREREG rule 4). Written separately
from the generator: transitions are built into an explicit table from the
documented rules in artifact.json, then replayed (PR-8, "Self-validation mitigation").

Arms: none_default, none_set, none_default_obs, state, full, shuffled, multiset, trunc_L.
Every rebuild returns a list of candidate functions (each a tuple of probe outputs);
point rebuilds return exactly one.
"""
import json
from functools import lru_cache
from pathlib import Path

from ifr.observable import open_observable


def _load(d, name):
    with open_observable(Path(d) / name) as f:
        return json.load(f)


def _key(s):
    # JSON turns M1 int states into ints and M0's state into null; keep a hashable form.
    return s


class Model:
    """Documented behavior (A), connections (R) and conditions (C) of one piece."""

    def __init__(self, d):
        self.art = _load(d, "artifact.json")
        self.conn = _load(d, "connections.json")
        self.reach = _load(d, "conditions.json")["reachable"]
        a = self.art
        self.states = [_key(s) for s in a["state_space"]]
        self.s0 = _key(a["s0"])
        self.trans = {(s, e): self._next(s, e) for s in self.states for e in a["events"]}
        self.outs = {s: self._out(s) for s in self.states}

    # documented transition rules, one table entry per (state, event)
    def _next(self, s, e):
        cls = self.art["cls"]
        if cls == "M0":
            return s
        if cls == "M1":
            return min(s + 1, self.art["k"]) if e == "F" else s
        if cls == "M2":
            return {"F": "B", "X": "P"}.get(e, s)
        return (s + e)[-self.art["d"]:]

    # documented output rule
    def _out(self, s):
        cls, a = self.art["cls"], self.art
        backup_only = (cls == "M1" and s == a["k"]) or (cls == "M2" and s == "B")
        res = []
        for p in range(a["n_probes"]):
            order = ["backup"] if backup_only else (a["table"][s][p] if cls.startswith("M3") else a["prefs"][p])
            served = next((u for u in order if self.reach[u]), "none")
            res.append(served)
        return tuple(res)

    def replay(self, s, events):
        for e in events:
            s = self.trans[(s, e)]
        return s

    def end_states_multiset(self, counts):
        """Set of end states over every distinct ordering of the counted events, from s0.

        Computed by memoized recursion over (remaining counts, state); this yields exactly
        the end states of all orderings (tests/test_history.py checks it against brute force).
        """
        evs = sorted(counts)

        @lru_cache(maxsize=None)
        def go(rem, s):
            if not any(rem):
                return frozenset([s])
            acc = set()
            for i, e in enumerate(evs):
                if rem[i]:
                    nxt = list(rem)
                    nxt[i] -= 1
                    acc |= go(tuple(nxt), self.trans[(s, e)])
            return frozenset(acc)

        return go(tuple(counts[e] for e in evs), self.s0)


def _fns(model, states):
    return sorted(set(model.outs[s] for s in states))


def rebuild(case_dir, arm):
    """Return (candidates, extra). candidates: list of function tuples."""
    m = Model(case_dir)
    if arm == "none_default":
        return [m.outs[m.s0]], {}
    if arm == "none_set":
        return _fns(m, m.states), {}
    if arm == "none_default_obs":
        obs = _load(case_dir, "rec_obs.json")
        pred = m.outs[m.s0]
        return [pred], {"visible": pred[obs["probe"]] != obs["output"]}
    if arm == "state":
        return [m.outs[_key(_load(case_dir, "rec_state.json")["state"])]], {}
    if arm == "full":
        return [m.outs[m.replay(m.s0, _load(case_dir, "rec_full.json")["events"])]], {}
    if arm == "shuffled":
        sh = _load(case_dir, "rec_shuffled.json")["shuffles"]
        return [m.outs[m.replay(m.s0, s)] for s in sh], {"per_shuffle": True}
    if arm == "multiset":
        return _fns(m, m.end_states_multiset(_load(case_dir, "rec_multiset.json")["counts"])), {}
    if arm.startswith("trunc_"):
        ev = _load(case_dir, f"rec_{arm}.json")["events"]
        return _fns(m, {m.replay(s, ev) for s in m.states}), {}
    raise ValueError(arm)


# ADDENDUM P15 (decided by the user 2026-11-30): without history or state, return the
# candidate set; never assume the documented default state.
SET_RECORDS = ("multiset", "trunc_1", "trunc_2", "trunc_4", "trunc_8")


def rebuild_default(case_dir, records):
    """Registry rebuild under P15, using whichever preserved records are listed in `records`.

    records: subset of {"state", "full", "obs"} | SET_RECORDS. A correct state or full history
    gives one function. Otherwise the result is the intersection of the candidate sets from
    every listed set-valued record, narrowed by a logged observation if one is listed. Each of
    those sets contains the truth (PR-8 K1), so the intersection does too. With no records the
    result is the full candidate set (arm none_set), never the default-state guess.
    """
    records = set(records)
    unknown = records - {"state", "full", "obs", *SET_RECORDS}
    if unknown:
        raise ValueError(f"unknown records: {sorted(unknown)}")
    if "state" in records:
        return rebuild(case_dir, "state")[0]
    if "full" in records:
        return rebuild(case_dir, "full")[0]
    cands = set(rebuild(case_dir, "none_set")[0])
    for r in SET_RECORDS:
        if r in records:
            cands &= set(rebuild(case_dir, r)[0])
    if "obs" in records:
        obs = _load(case_dir, "rec_obs.json")
        cands = {c for c in cands if c[obs["probe"]] == obs["output"]}
    return sorted(cands)
