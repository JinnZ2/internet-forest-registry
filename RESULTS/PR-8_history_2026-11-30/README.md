# PR-8 results: history dependence (ADDENDUM P12)

Run 2026-11-30 by Perplexity Computer, on the user's instruction "Start on P12 and run the history test".

| Item | Value |
|---|---|
| Spec | `PREREG/PR-8.md`, filed in commit `860236b` before any code or fixture existed |
| Code | commit `a8564d2` |
| Fixtures | `fixtures/history_dependence/`: 5 classes × seeds 0–29 = 150 cases |
| Command | `python3 -m ifr.checks.pr8_check --fixtures fixtures/history_dependence --out RESULTS/PR-8_history_2026-11-30` |
| Full data | `results.json` (summary), `rows.jsonl` (one row per class, seed, arm and shuffle) |

**Run history.** The check was first run into `build/pr8_trial/`, with the PR-8 code written but not yet committed; its recorded commit is `860236b`. That code was then committed unchanged as `a8564d2`, and the check was rerun into this folder. The two outputs are identical apart from `code_commit`. No code, fixture, seed or threshold was changed between the runs, or after any result was seen.

## Verdict

| Check | Result |
|---|---|
| C-oracle (returns the truth) | 150 / 150 `EXACT`, as required |
| C-flip (truth with one probe changed) | 150 / 150 `WRONG`, as required |
| K1 soundness: no set rebuild is ever `WRONG` | holds |
| K2 the current state is enough | holds |
| K3 the full history is enough | holds |
| K4 M0: every arm `EXACT` | holds |
| K5 M1: shuffled and counts-only `EXACT` | holds |
| K6 order matters for M2, M3_2, M3_4 | holds (225, 342 and 298 of 600 shuffles `WRONG`) |
| K7 truncation depth | holds |
| K8 a silent default rebuild exists for M1–M3_4 | holds |

All eight known-answer predictions hold, and both controls behave as required. As PR-8 said in advance, this shows that the fixtures, the rebuild and the scorer behave as the rules say. It is not a discovery about real systems.

## Outcomes by class and arm

E = `EXACT`, A = `AMBIGUOUS`, W = `WRONG`. Counts are out of 30 seeds, or 600 for `shuffled` (30 seeds × 20 shuffles). "Cand." is the mean number of candidate functions.

| Arm | M0 | M1 wear counter | M2 sticky failover | M3_2 order register | M3_4 order register |
|---|---|---|---|---|---|
| `none_default` (assume default state) | 30 E | 9 E / 21 W | 19 E / 11 W | 10 E / 20 W | 15 E / 15 W |
| `none_set` (all states) | 30 E | 6 E / 24 A, cand. 1.80 | 7 E / 23 A, cand. 1.77 | 9 E / 21 A, cand. 6.70 | 14 E / 16 A, cand. 9.00 |
| `state` | 30 E | 30 E | 30 E | 30 E | 30 E |
| `full` | 30 E | 30 E | 30 E | 30 E | 30 E |
| `shuffled` | 600 E | 600 E | 375 E / 225 W | 258 E / 342 W | 302 E / 298 W |
| `multiset` (counts) | 30 E | 30 E | 7 E / 23 A | 9 E / 21 A, cand. 5.20 | 14 E / 16 A, cand. 8.97 |
| `trunc_1` | 30 E | 6 E / 24 A | 22 E / 8 A | 9 E / 21 A | 14 E / 16 A |
| `trunc_2` | 30 E | 6 E / 24 A | 28 E / 2 A | 30 E | 14 E / 16 A |
| `trunc_4` | 30 E | 8 E / 22 A | 30 E | 30 E | 30 E |
| `trunc_8` | 30 E | 19 E / 11 A | 30 E | 30 E | 30 E |

### Visible and silent failure (the concern in CLAIM_CHECK U2)

`none_default_obs` gives the same rebuild as `none_default`, plus one logged probe observation.

| Class | Wrong default rebuilds | Caught by the one logged observation | Silent |
|---|---|---|---|
| M1 | 21 | 16 | 5 |
| M2 | 11 | 5 | 6 |
| M3_2 | 20 | 7 | 13 |
| M3_4 | 15 | 5 | 10 |
| Total | 67 | 33 | 34 |

## Decision rule for P12

The smallest listed record that gave `EXACT` for every seed, as the rule in PR-8 states it:

| Class | Smallest record in this sample | What the class's own rules require | Same? |
|---|---|---|---|
| M0 | nothing beyond A, R, C | nothing | yes |
| M1 | counts | counts: the counter keeps every `F` ever, so no fixed window is enough (`trunc_8` is still ambiguous in 11 seeds) | yes |
| M2 | last 4 events | back to the most recent `F` or `X`, which can be any distance back. No fixed window is enough in general | **no** (see below) |
| M3_2 | last 2 events | last 2 | yes |
| M3_4 | last 4 events | last 4 | yes |

**The rule reports the sample's minimum, not the class's.** For M2 the result "last 4 events" holds only because each of the 30 seeds happened to have an `F` or `X` among its last 4 events. Under the fixture's own draws, the chance that a given seed has none is (1/3)^4 = 1/81. The chance that all 30 seeds have one is (80/81)^30 ≈ 0.69. So with probability about 0.31, a sample of 30 would have reported a longer window.

This is a limitation of the decision rule as filed. It is recorded here and PR-8 is not amended. A future amendment, filed before any new run, could report the class requirement taken from the rules alongside the sample minimum.

## P12 answer, at this fixture's scope

| Question | Answer |
|---|---|
| Is history needed? | Yes, for every path-dependent class (M1, M2, M3_2, M3_4), when no correct current state is recorded. `none_default` was wrong in 11–21 of 30 seeds, and `full` was always exact |
| Does a current-state snapshot substitute for history? | Yes, in all 150 cases. In these models the state carries everything the past affects. This holds by construction, because every class here is defined by a state machine |
| Must the order of events be kept? | Yes for M2 and M3_d (shuffles wrong 38–57% of the time). No for M1 |
| Are counts enough? | Yes for M1 only |
| How much recent history is enough? | The register depth d, for M3_d. No fixed window, for M1 and M2 |
| Can a failure stay invisible? | Yes. A rebuild that assumes the documented default state was wrong in 67 of 120 path-dependent cases. One logged observation caught 33 of those 67; the other 34 were silent |
| Is there a rebuild that is never wrong? | Yes. Returning the set of functions from every possible state was never `WRONG` (K1). The cost is that it gives up a single answer: ambiguous in 16–24 of 30 seeds, with up to 9 candidate functions on average |

What this implies for the registry, as Perplexity's proposal and not yet decided: a rebuild without history or state should return the candidate set by default, rather than assume the documented default state. Assuming the default turned 34 cases into silent failures. Returning the set turns them into visible ambiguity.

## What this does not establish

All the limits stated in PR-8 apply:
- nothing here measures how common path dependence is in real infrastructure;
- the documented behavior is assumed correct;
- state snapshots and event logs are assumed accurate and complete;
- enabling conditions are held constant;
- there is one piece, not coupled pieces;
- the function is deterministic.

In addition:
- The "state substitutes for history" result depends on every class being a finite state machine with a fully recordable state. It does not cover systems whose relevant state cannot be read out.
- The generator and the rebuild were written separately, but by the same author (Perplexity). That reduces shared-code errors; it does not make the check independent.
- PR-7a and PR-7b remain unfiled.
