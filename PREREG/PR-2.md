# PR-2: False-vestigial rate of the 90-day no-traffic rule

Filed 2026-11-30 by Perplexity Computer. Status: filed, not run. Prerequisite: the PR-1 fixtures exist.

## Claims under test

From the design input:
- The vestigial sign is "No traffic, no config reference, no one knows why".
- The example ledger marks `legacy-ldap-01` "remove" on the evidence "[no traffic 90d, no config ref]".

## Rules compared

| Rule | Labels an edge vestigial when |
|---|---|
| R-traffic | No sampled traffic in a 90-day window |
| R-example | No sampled traffic in 90 days **and** the edge is not declared in config. This is the rule the input's example ledger applies |
| R-full | No sampled traffic in 90 days **and** not declared in config **and** not documented. This is the input's stated three-test rule |

## Fixture: `forest_rare_edges_vestigial`

- The PR-1 fixture, seeds 0–29, with 60 extra edges per fixture. These are **truly vestigial** in the ground truth: they never carry traffic, and removing them causes no loss of function in any regime.
- The original 600 edges are all **required** in at least one regime.
- Each edge gets config and documentation flags as independent Bernoulli draws:

| Ground truth | P(declared in config) | P(documented) |
|---|---|---|
| required (all classes) | 0.7 | 0.5 |
| vestigial | 0.3 | 0.1 |

These probabilities are made up for the test. The absolute rates in the results depend on them. The main criterion below depends only on whether any required edge is mislabelled, so it does not.

## Grid

Sampling N ∈ {1, 100, 1000}. The window is fixed at 90 days, as the rule specifies.

## Metrics, for each rule, sampling rate and activity class

- False-vestigial rate: required edges labelled vestigial, divided by all required edges. This is the critical error.
- Vestigial recall: truly vestigial edges labelled vestigial, divided by all truly vestigial edges.
- Correct abstention: truly vestigial edges *not* labelled vestigial. These are reported as missed removals, not counted as errors.
- Each metric is reported with a 95% Wilson interval pooled over the seeds.

## Decision criteria

- If a rule's false-vestigial rate is above 0 in any cell, the README and the ledger generator must say that the rule alone cannot propose removal. Any removal proposal based on it then also needs the regime test from PR-4.
- Prediction (H2.1): R-traffic and R-example both have a false-vestigial rate above 0 for the quarterly, yearly and failover_only classes at every N, and R-full does too, at a lower rate.
- If R-full shows a false-vestigial rate of 0 in every cell, that result is reported as conditional on the made-up probabilities in the table above, not as evidence that the rule is safe.

## What a result does not establish

- How config and documentation coverage actually looks in any real organization.
- That edges labelled vestigial are safe to remove. Only the regime test in PR-4 addresses that.
