# PR-1 confirmatory run C1: results, 2026-11-30

Run by Perplexity Computer, on the user's instruction "Ok next step".

| Item | Value |
|---|---|
| Spec | `PREREG/amendments/PR-1_C1_2026-11-30.md`, filed in commit `fe09e81` before any C1 seed was generated |
| Code | `f32e2b9`. The generator functions are unchanged from the PR-1 run; only the C1 script is new |
| Seeds | 1000–1999, giving 100,000 edge-trials per cell. Control: seeds 1000–1099 |
| Run time | 97 s, main run. 10 s, control |
| Files | `main.json`, `control_k1/control_k1.json`. Every cell is in each |

Each command was run once, straight into this folder. No seed, threshold or code was changed.

## Primary result: quarterly / N = 1 / W = 90

| | Detected | Expected | z | State |
|---|---|---|---|---|
| Seeds 30–129, exploratory, for comparison | 6,438 / 10,000 | 6,280.6 | +3.3 | UNRESOLVED |
| **C1, seeds 1000–1999** | **62,715 / 100,000** | **62,805.6** | **−0.59** | **RESOLVED: excess not reproduced** |

The earlier excess of 0.0157 in detection probability would have given z ≈ +10.3 here. The C1 run puts the detection fraction at 0.62715, against 0.62806 expected. The 99% interval runs from about 0.6232 to 0.6311.

The seeds 30–129 excess is therefore consistent with chance. This run had a 0.9 chance of catching a bias of 0.0059 or more, so a bias smaller than that is not ruled out.

## Secondary: the other 44 Poisson cells

Cells were flagged at |z| ≥ 3.32 (two-sided 0.01 / 44).

- **None flagged.**
- **The largest |z| values:**

  | Cell | z |
  |---|---|
  | daily / 100 / 30 | +2.83 |
  | monthly / 1000 / 7 | −1.88 |
  | yearly / 1000 / 7 | +1.62 |
  | monthly / 1000 / 90 | −1.53 |
  | yearly / 100 / 30 | +1.53 |

- **yearly / 100 / 7**, the one cell that failed in the main PR-1 run: 331 detected against 348.6 expected, z = −0.94. The main run's excess did not reappear either.
- **The 12 cells with variance under 10 are not used for a decision**, as filed. These are all 9 continuous cells, plus daily / 1 / 30, daily / 1 / 90 and daily / 100 / 90. Every one detected 100,000 of 100,000, against expected values between 99,999.905 and 100,000.

## Control (k1: 1 packet per activation)

On the control cell, monthly / N = 100 / W = 30, the control detected 104, against 1,664.8 expected, z = −41.9. The statistic does detect a k fault, so the primary result is not `CONTROL_FAILED`.

As the spec predicted, the primary cell cannot show this fault. It gave z = −1.48 under the control. The control also flagged 22 of the 44 secondary cells, all in the deficit direction.

The `control_cell_detects` field in `main.json` is `false`. That is the main run's value for that cell, not a control result. Only the control run's value of that field is meaningful.

## Effect on earlier records

- The UNRESOLVED state in `RESULTS/PR-1_impl-check_2026-11-30/README.md` becomes RESOLVED, as recorded in a dated note added below that file's original text.
- The PR-1 implementation-check verdict (PASS) is unchanged.

## What this does not establish

- Any bias in detection probability smaller than about 0.006, in any cell.
- The failover cells, which C1 does not cover.
- H1.1 or H1.2, PR-1's actual hypotheses, which are still not run.
- That real flow export behaves like this model.
