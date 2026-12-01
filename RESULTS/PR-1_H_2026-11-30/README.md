# PR-1 hypothesis assessment (H1.1, H1.2) — 2026-11-30

Protocol: `PREREG/PR-1.md` with amendment `PREREG/amendments/PR-1_H_2026-11-30.md` (filed and hashed in commit 20792f4, before the evaluator was written).
Evaluator: `ifr/checks/pr1_hypotheses.py`, commit 49703ec. Tests: `tests/test_pr1_hypotheses.py`.
Fixtures: `fixtures/forest_rare_edges`, seeds 0–29, 100 edges per class per fixture.
Output: `h.json` (all 54 cells).

Command:

```
python3 -m ifr.checks.pr1_hypotheses --fixtures fixtures/forest_rare_edges --out RESULTS/PR-1_H_2026-11-30/h.json
```

## Not blind

This assessment was not blind. The implementation check (`RESULTS/PR-1_impl-check_2026-11-30/main.json`) had already shown per-cell detection counts on these same fixtures before amendment H was written. The predictions in H.3 were written from the analytical values (`p_exact`), but the observed counts were available. This result therefore tests the decision rule against the filed fixtures; it is not an independent confirmation.

## Controls (H.5)

All three constructed-table controls gave the stated verdicts (`controls_ok: true`):

- one H1.1 cell set to 0.95 → H1.1 DOES_NOT_HOLD;
- one H1.2 cell set to 0.9499 → H1.2 DOES_NOT_HOLD;
- all cells clear → both HOLD.

A table missing any required cell is refused rather than decided (test `test_incomplete_table_refused`).

## Verdicts

| Hypothesis | Rule | Cells | Verdict | Extreme observed | Predicted |
|---|---|---|---|---|---|
| H1.1 | every cell {quarterly, yearly, failover_only} × N∈{100,1000} × all W has recall < 0.95 | 18 | HOLDS, 0 cells against | max recall 0.1557 (quarterly, N=100, W=90) | holds; highest `p_exact` 0.2458 (failover, N=100, W=90) |
| H1.2 | every continuous cell has recall ≥ 0.95 | 9 | HOLDS, 0 cells against | min recall 1.0 (all 9 cells, 3000/3000) | holds; all `p_exact` ≈ 1.0 |

Prediction vs observed for the cell named in H.3: failover N=100 W=90 was predicted at `p_exact` 0.2458 and observed at 0.0667 (200/3000, i.e. 2 of 30 fixtures had a disturbance overlap the window). This shortfall is the fixture-level clustering already documented in amendment A1.1 and the implementation check; it moves the cell further from the threshold and does not affect the verdict.

## Reported, not decisive (H.4)

- **Robustness.** Every H1.1 cell's pooled Wilson upper bound is below 0.95; every H1.2 cell's lower bound is 0.9987 ≥ 0.95. Neither verdict depends on the point estimate alone.
- **Failover fixture-level interval.** Upper bounds range from 0.063 to 0.157 across the six H1.1 failover cells. The pooled Wilson interval is too narrow for this class (A1.1); the fixture-level one is the relevant one, and it too stays below 0.95.
- **Knife-edge cell.** monthly, N=1, W=90: `p_exact` 0.9502, observed 0.951 (2853/3000), Wilson [0.9427, 0.9582], per-fixture range 0.90–0.99. It is not in either rule. Its side of 0.95 is not resolved by this data.
- **Text-scope gap.** H1.1's text ("active less often than the observation window") also covers monthly at W=7 on a mean-gap reading. Those cells are: N=100 recall 0.040, N=1000 recall 0.005. Both are below 0.95, so the text reading agrees with the rule here. They were not part of the filed rule and do not change the verdict.
- **Support region over all 54 cells.** 15 cells have recall ≥ 0.95: all 9 continuous; daily at N=1 (all three W) and N=100 (W=30 and 90); and the knife-edge monthly N=1 W=90. 39 cells are below 0.95. Full table in `h.json` (`support_region`, `cells`).

## What this does not establish

- That the analyzer would behave the same on real network flow data. These are synthetic fixtures from a generator with a known model; the result is about the analyzer under that model.
- Anything about class mixes, sampling rates (N), or windows (W) outside the filed grid.
- An independent replication. It is the same fixtures, same seeds, and a non-blind evaluator (see above).
- That 0.95 is the right operational threshold. It is the filed one.
- Anything about PR-2 hypotheses; they are not assessed here.

<sub>Corrections to this file go in as dated notes below, not overwrites.</sub>
