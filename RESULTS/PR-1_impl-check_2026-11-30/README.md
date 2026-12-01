# PR-1 implementation check: results, 2026-11-30

Run by Perplexity Computer at the user's request ("Build the fixture generator for PR-1 and PR-2 and run the implementation check").

Protocol: `PREREG/PR-1.md` with amendment `PREREG/amendments/PR-1_A1_2026-11-30.md`. The amendment was committed (`5b29932`) before any fixture was generated or any result was seen.

The code that produced these results is in the commit that adds this file. Python 3.14.8, standard library only.

**Scope.** This checks only whether the simulator matches the stated model. It does **not** assess H1.1, H1.2, or the design input's claim that flow data "gives you the real graph". That assessment is a separate step, not yet run.

## Verdict

| Run | Failing cells (as filed) | Failing cells (amended) | Verdict (amended) | Expected |
|---|---|---|---|---|
| Main, seeds 0–29 | 10 / 54 | **1 / 54** | **PASS** (limit: 2) | PASS |
| Control C-k1 (1 packet per activation) | 32 / 54 | 29 / 54 | IMPLEMENTATION_FAULT | must fail: **did** |
| Control C-halfW (activations over W/2) | 37 / 54 | 31 / 54 | IMPLEMENTATION_FAULT | must fail: **did** |

Both controls failed, so the check can detect both kinds of fault. Under amendment A1.3, the main PASS therefore counts and is not `UNTESTED`.

Prerequisites from amendment A1.4, all met before the main run:
- The ground-truth guard test passes (`tests/test_truth_guard.py`).
- The generator refuses to overwrite and gives byte-identical output for the same seeds (`tests/test_generator.py`).
- The exact failover formula agrees with an independent Monte Carlo estimate (`tests/test_generator.py::Expected`).

## What the as-filed check got wrong, as predicted before running

The as-filed check fails 10 cells. Nine are the `failover_only` cells, which is what amendment A1.1 predicted. All failover edges in a fixture share one disturbance, so the 3,000 pooled trials are really 30.

Example: failover at N = 1 and W = 90. Only 2 of the 30 fixtures had a disturbance overlap the window, against an expected 24.6%. The pooled interval [0.056, 0.079] then excludes 0.246, even though 2/30 is well inside its own 99% interval for n = 30.

Under the amended check, all 9 failover cells pass both sub-checks. Sub-check A has little power at n = 30. It would not catch a moderate error in how windows or disturbances are placed; `tests/test_generator.py::Expected` covers that part of the model instead.

The exact failover recall differs from the as-filed approximation by at most 0.0004 (for example 0.0134 vs 0.0138 at N = 1000, W = 7). Correcting the approximation did not change the verdict; the clustering correction did.

## The one failing cell under the amended check

The cell `yearly`, N = 100, W = 7 had 19 detections out of 3,000, against an expected 10.5 (p = 0.0035). The expected value sits at the lower edge of the 99% interval, [0.0035, 0.0113]. It is within the allowance of 2 failing cells.

## Exploratory diagnostic (does not change the verdict)

This used seeds 30–129, which are outside the filed seed set. The file is `diagnostic_seeds30-129_EXPLORATORY.json`, and its fixtures are not committed; they can be regenerated with `--seeds 30-129`.

- The yearly / 100 / 7 cell passes: 31 detected against 34.9 expected out of 10,000.
- One different cell fails: `quarterly`, N = 1, W = 90, with 6,438 detected against 6,280.6 expected out of 10,000 (z ≈ 3.3).
- Two follow-up checks found no fault in that cell:
  - The Poisson sampler, run directly at that mean (400,000 draws), is off by z = 1.84, in the direction opposite to the excess.
  - Spread across seeds matches binomial (variance 20.9 against 23.4), so there is no sign of clustering.
- Across 54 cells, a |z| ≥ 3.26 somewhere has a probability of roughly 0.06.

**State: UNRESOLVED.** This is consistent with chance and not established as chance. One discriminating test would be to run that cell alone at many more seeds.

## PR-2 fixture sanity (fixture properties only, not PR-2 results)

`fixtures/forest_rare_edges_vestigial`, seeds 0–29:
- Required edges (18,000): declared 0.705 (filed 0.7), documented 0.505 (filed 0.5).
- Vestigial edges (1,800): declared 0.320 (filed 0.3), documented 0.098 (filed 0.1).
- Vestigial edges in any flow file: 0.
- The 90-day flow files are byte-identical to the PR-1 ones.

No vestigial rule (R-traffic, R-example, R-full) has been run.

## Files

- `main.json`, `control_k1.json`, `control_halfW.json`: every cell, with interval, expected values and sub-checks.
- `cells_table.md`: the main run as a table.
- `diagnostic_seeds30-129_EXPLORATORY.json`: the exploratory run.

## What this does not establish

- That flow export behaves like this model. See PR-1, "What a result does not establish".
- Anything about H1.1, H1.2, or PR-2's rules.
- That sub-check A would catch a small error in how windows or disturbances are placed.

## Dated note, 2026-11-30: UNRESOLVED cell resolved

The exploratory section above recorded quarterly / N = 1 / W = 90 as UNRESOLVED. It is now **RESOLVED: excess not reproduced**. That cell was rerun on 1,000 fresh seeds (1000–1999) under `PREREG/amendments/PR-1_C1_2026-11-30.md`, filed before the run. The result was 62,715 detected out of 100,000, against 62,805.6 expected, z = −0.59. None of the other 44 Poisson cells reached the corrected threshold, including yearly / 100 / 7 (z = −0.94). The k1 control was caught. Details are in `RESULTS/PR-1_C1_2026-11-30/`. The text above is left as written.

## Note, 2026-11-30

The hypotheses H1.1 and H1.2 were assessed on these fixtures afterwards; see `RESULTS/PR-1_H_2026-11-30/README.md`. That assessment was not blind to the counts reported here.
