"""Guarded file access for analyzer code (PREREG/README.md rule 4).

Analyzer modules under ifr/analysis/ must read inputs only through
open_observable(); it refuses any path with a `_truth` component.
tests/test_truth_guard.py checks that analyzer modules never call open()
directly and never mention the ground-truth directory name.
"""
from pathlib import Path

TRUTH_DIR = "_" + "truth"


class TruthAccessError(PermissionError):
    pass


def open_observable(path, mode="r"):
    p = Path(path).resolve()
    if TRUTH_DIR in p.parts:
        raise TruthAccessError(f"analyzer may not read ground truth: {p}")
    if any(c in mode for c in "wax+"):
        raise TruthAccessError("open_observable is read-only")
    return open(p, mode, encoding=None if "b" in mode else "utf-8")
