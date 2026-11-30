# PR-1: Recall of rarely active edges under flow-based discovery

Filed 2026-11-30 by Perplexity Computer. Status: filed, not run.

## Claim under test

The design input (DeepSeek) says: "Start with flow data: who talks to whom. This gives you the real graph, not the intended one."

This check measures how much of a known graph sampled flow capture actually recovers. It does this for each combination of edge activity, sampling rate and observation window.

## Hypotheses

- H1.1: Edges that are active less often than the observation window, and edges that only carry traffic during a failure, are recovered with recall below 0.95 at sampling rates of 1:100 and 1:1000.
- H1.2: Continuously active edges are recovered with recall of at least 0.95 at every sampling rate and window in the grid.

## Fixture: `forest_rare_edges`

- 30 fixtures, seeds 0–29. Each has 200 nodes and 600 directed dependency edges, all of them real in the ground truth.
- Each edge gets one activity class. The 600 edges are split evenly: 100 per class for six classes.

| Class | How activations are generated |
|---|---|
| continuous | Poisson, 100 per day |
| daily | Poisson, 1 per day |
| monthly | Poisson, 1 per 30 days |
| quarterly | Poisson, 1 per 91 days |
| yearly | Poisson, 1 per 365 days |
| failover_only | Active only during a disturbance. Each simulated year has exactly one disturbance, lasting 6 hours, starting at a uniformly random time. The edge has Poisson 10 activations per hour during the disturbance and none otherwise |

- Each activation sends k = 20 packets. Packets in a flow record are sampled independently, each with probability 1/N.
- The simulated timeline is 730 days. The observation window starts at a uniformly random time such that it ends by day 730.
- The fixture generator uses a separate random stream seeded by `seed * 1000 + window_index` to place windows.

## Grid

- Sampling 1:N, with N in {1, 100, 1000}.
- Window W in {7, 30, 90} days.
- That makes 6 classes × 3 rates × 3 windows = 54 cells.

## Detection rule

An edge counts as detected in a window if at least one of its packets is sampled during that window. No flow-timeout or aggregation effects are modelled (see the limitations).

## Expected values (analytical)

For the Poisson classes, with rate λ per day:

\[ P_{\text{detect}} = 1 - \exp\!\left(-\lambda W \left(1 - (1 - 1/N)^{k}\right)\right) \]

For failover_only, P_detect = P(the disturbance overlaps the window) × P(at least one sampled packet during the disturbance). The first factor comes from the window and disturbance placement rules. The second factor uses the same formula with λW replaced by 10 × 6 = 60 activations.

The generator code must write these analytical values to `_truth/expected.json` before the simulation runs.

## Metrics

- Recall in each cell: detected edges / 100, averaged over the 30 seeds, with a 95% Wilson interval pooled over the 3,000 edge-trials.
- Implementation check: the analytical value must fall inside the simulated cell's 99% Wilson interval in at least 52 of the 54 cells. If a correct implementation were run, roughly 0.5 cells would fall outside by chance, and the probability of 3 or more falling outside would be about 0.02. If the check fails, the run is labelled an implementation fault, the claim is not assessed, and the fault is reported.
- Most of the decision-cell outcomes can be predicted from the formula above. So for H1.1 and H1.2, this check mainly verifies that the simulator matches the stated model. It does not discover anything new about flow export.

## Decision criteria

- A cell supports "flow data gives the real graph" only where pooled recall is at least 0.95.
- The README will state the region where support was found, in terms of class, N and W, and the cells where it was not.
- H1.1 holds if every cell with class ∈ {quarterly, yearly, failover_only} and N ∈ {100, 1000} has recall below 0.95.
- H1.2 holds if every continuous cell has recall of at least 0.95.

## What a result does not establish

- The model assumes independent packet sampling and Poisson activity. Real flow exporters also have flow timeouts, cache eviction, export loss and correlated bursts, and none of those are modelled here.
- A false edge cannot be produced in this model, so precision is 1 by construction. Spurious edges from NAT, load balancers or address reuse are not tested.
- Recall measured on synthetic traffic does not tell us the activity-class mix of any real network.
- This tests flow export in this model. It does not test the other discovery methods.

## Exploratory (labelled exploratory in results, not used to decide anything)

- k ∈ {5, 200}.
- Overlap of several windows of the same length.
