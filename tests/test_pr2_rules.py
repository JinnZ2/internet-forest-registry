"""Unit tests for the PR-2 rule application (PREREG/PR-2.md)."""
from ifr.checks.pr2_false_vestigial import rule_labels, wilson

EDGES = ["a", "b", "c", "d"]
DETECTED = {"a"}                      # only 'a' has sampled traffic in the window
DECLARED = {"a", "b"}                 # config
DOCUMENTED = {"a", "b", "c"}          # docs


def test_r_traffic():
    assert rule_labels("R-traffic", EDGES, DETECTED, DECLARED, DOCUMENTED) == {"b", "c", "d"}


def test_r_example():
    assert rule_labels("R-example", EDGES, DETECTED, DECLARED, DOCUMENTED) == {"c", "d"}


def test_r_full():
    assert rule_labels("R-full", EDGES, DETECTED, DECLARED, DOCUMENTED) == {"d"}


def test_wilson_bounds():
    lo, hi = wilson(0, 100)
    assert lo == 0.0 and hi < 0.05
