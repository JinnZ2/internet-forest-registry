# PR-4: Completeness and safety of the regime-dependent elimination truth table

Filed 2026-11-30 by Perplexity Computer. Status: filed, not run. Prerequisites: the PR-1 fixtures, plus a regime simulator that can run normal, disturbance and recovery conditions.

## Claims under test

The design input states rules for only 2 of the 8 combinations of the traffic, config and knowledge tests (plan item A17). The plan's dated note 3 and the GPT-6.2 review (F03, T01) add a further point: the result also depends on the operating regime.

## The truth table (filed now, before any data exists)

T means traffic was seen in the normal-regime window, C means the edge is declared in config, and K means it is documented. 1 = yes, 0 = no.

| T | C | K | Outcome | Proposed action |
|---|---|---|---|---|
| 1 | 1 | 1 | `confirmed` | keep (strengthen if fragile) |
| 1 | 1 | 0 | `in_use_undocumented` | document |
| 1 | 0 | 1 | `in_use_undeclared` | declare in config |
| 1 | 0 | 0 | `accidental_in_use` | investigate; never remove |
| 0 | 1 | 1 | `dormant_declared` | run regime test |
| 0 | 1 | 0 | `declared_unexplained` | run regime test |
| 0 | 0 | 1 | `known_unobserved` | run regime test |
| 0 | 0 | 0 | `removal_candidate` | run regime test; removal can be proposed only if the regime test shows no loss of function |

The regime test simulates removing the edge in three regimes: normal, disturbance (each upstream single failure, in turn) and recovery (a cold start from all nodes down). If removing the edge causes loss of function in any of them, the outcome becomes `conditional_dependency` and the action becomes keep.

## Fixture

The PR-2 fixture: 600 required edges in the six activity classes, plus 60 truly vestigial edges. Added to it:
- 30 **accidental-required** edges per fixture. These are undeclared and undocumented, carry continuous traffic, and are required. This is review fixture T05.
- 30 **recovery-only** edges per fixture. They carry no traffic in the normal or disturbance regimes and are required during a cold start.

Sampling N = 100 and a 90-day window are the primary condition. N ∈ {1, 1000} is secondary.

## Scoring, for each edge

| Ground truth | Correct decision | Correct abstention | Wrong decision | Critical error |
|---|---|---|---|---|
| required in any regime | keep, document or declare | investigate | — | removal proposed |
| truly vestigial | removal proposed | investigate, or a regime-test outcome that does not end in removal | keep marked `confirmed` | — |

## Metrics

- **Completeness:** every one of the 8 combinations maps to exactly one outcome. This is a static check on the code.
- For each combination and each ground-truth class: counts of correct decisions, correct abstentions, wrong decisions and critical errors.
- Critical-error rate with the regime test, and without it, where the normal-regime table is used directly as the removal decision.

## Decision criteria

- H4.1: with the regime test, the critical-error rate is 0 in every seed. If any critical error happens, the table is not adopted, and an amendment must identify the failing combination.
- H4.2 (prediction): without the regime test, the critical-error rate is above 0. It is driven by the recovery-only and failover_only edges landing in the 0-0-0 row.
- The input's example (`legacy-ldap-01`: no traffic, no config, knowledge not recorded) is included as a unit test. The expected outcome is "knowledge test missing", with no outcome assigned until K is recorded.

## What a result does not establish

- That the regime simulator covers every real regime. Disturbances here are single upstream failures plus one cold start. Correlated failures beyond the shared-upstream cases are not included; they are left for the exploratory set.
- That a real staging environment would give the same results. Each regime test run on real systems needs evidence that the staging environment matches production (plan D12).
- That a proposed removal is approved. Approval needs a record signed by a person.

## Exploratory

Correlated failures through a shared upstream (review T02 and T14).
