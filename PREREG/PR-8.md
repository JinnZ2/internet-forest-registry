# PR-8: Does rebuilding a piece's function need its history? (ADDENDUM P12)

Filed 2026-11-30 by Perplexity Computer, on the user's instruction "Start on P12 and run the history test". Status: filed, not run. This file is committed and hash-pinned before any fixture or code for it exists.

## Question

IFR-REVIEW-GPT-02 (§5) writes function as `F(t) = Φ(A(t), R(t), C(t), H(t))`, but its preservation record keeps A, R and C and not H. CLAIM_CHECK U2 notes the risk: if function depends on history, a rebuild from A, R and C alone can fail with no visible loss.

ADDENDUM P12 proposes: "a fixture whose function depends on its path, rebuilt with and without the recorded history". This file makes that test specific, and extends it in four ways. The extensions are Perplexity's design choices, not the user's or GPT-6.2's.
- **A current-state snapshot.** A rebuild given only the current state is added. If the state is enough, then "history must be recorded" should read "history, or a correct current state, must be recorded".
- **Order and counts.** A shuffled history and a counts-only history are added, to tell whether the order of events matters or only how many there were.
- **Truncated history.** A truncated history is added, to measure how much recent history is enough.
- **Visible versus silent failure.** A wrong rebuild is classed as visible or silent, which is the concern in U2.

## Model

One piece, with an upstream and a backup (R), operating under enabling conditions (C), with documented behavior (A), and a history (H) of 12 events. Each event is drawn independently and uniformly from three kinds:
- `F`: upstream failure;
- `R`: upstream recovery;
- `X`: manual reset.

The **function** F is the piece's response to 4 probe requests: for each probe, which upstream serves it (`primary`, `backup`) or `none`.

| Symbol | What the fixture records |
|---|---|
| A | Class name and its documented transition and output rules. For each probe, a preference order (primary first, or backup first). The state space. The documented default initial state `s0`. Class-specific parameters |
| R | The ids of the primary and the backup upstream |
| C | Which of primary and backup is reachable at the time of the snapshot. Each is reachable with probability 0.8, independently. C is held constant over the history |
| H | The 12-event sequence, starting from `s0` |

A probe is served by the first reachable upstream in its preference order, or `none` if neither is reachable, unless the class's state overrides this.

### Classes

| Class | State | Transition | Effect on output |
|---|---|---|---|
| `M0` memoryless | none | none | none. Baseline |
| `M1` wear counter | `c = min(#F, k)`, with k = 3, `s0 = 0` | each `F` adds 1, up to k | if `c = k`: every probe goes to `backup` if reachable, else `none`. The order of events does not matter |
| `M2` sticky failover | mode ∈ {`P`, `B`}, `s0 = P` | `F` sets B; `X` sets P; `R` changes nothing | in mode B: every probe goes to `backup` if reachable, else `none`. Depends on the last `F` or `X` |
| `M3_d` order register, d ∈ {2, 4} | the last d events, padded with `-` at the start; `s0` is all `-` | shift in each event | for each probe and state, a random table (drawn from A's stream) picks the preference order |

The state space S:
- M0: one state;
- M1: {0, 1, 2, 3};
- M2: {P, B};
- M3_d: every sequence of length d whose padding comes only at the start. That is 1 + 3 + 9 = 13 states for d = 2, and 121 for d = 4.

## Record conditions and rebuild methods

The rebuild code lives in `ifr/analysis/`. It reads records only through `open_observable`, so it cannot read `_truth/` (PREREG rule 4).

| Arm | Records given to the rebuild | Rebuild | Output |
|---|---|---|---|
| `none_default` | A, R, C | assume state `s0` | one function |
| `none_set` | A, R, C | every state in S | set of functions |
| `none_default_obs` | A, R, C, plus one logged observation: the output of one probe at snapshot time, with the probe chosen uniformly by the generator | as `none_default`; also reports whether its prediction for the logged probe disagrees with the log | one function plus a visible/silent flag |
| `state` | A, R, C, plus the exact current state | apply the output rule | one function |
| `full` | A, R, C, plus the full H | replay H from `s0` | one function |
| `shuffled` | A, R, C, plus H in a random order; 20 shuffles per seed | replay from `s0` | one function per shuffle |
| `multiset` | A, R, C, plus the count of each event kind | replay every distinct ordering from `s0` | set of functions |
| `trunc_L`, L ∈ {1, 2, 4, 8} | A, R, C, plus the last L events, with the state before them unknown | replay the L events from every state in S | set of functions |

Sets are of distinct functions, not states.

### Scoring

Each (class, arm, seed) gets exactly one outcome, scored against the true function, which is computed by the generator:

| Outcome | Meaning |
|---|---|
| `EXACT` | one function, or a set of exactly one, and it equals the truth |
| `AMBIGUOUS` | a set of more than one that contains the truth |
| `WRONG` | one function that differs from the truth, or a set that does not contain the truth |

This follows PREREG rule 6: an ambiguous answer (abstaining between candidates) is counted separately from a wrong one.

### Self-validation mitigation

The generator computes truth with its own step-by-step code for each class. The rebuild uses a separate, table-driven replay written independently in `ifr/analysis/`. The two share no transition or output code. They share only the record format and the rule text in this file.

## Fixtures

- Seeds 0–29, for each of 5 classes: M0, M1, M2, M3_2, M3_4.
- Random streams are seeded with strings, so they are deterministic on Python 3.12 or later:
  - `random.Random(f"pr8:gen:{cls}:{seed}")` draws, in this order: C, the preference orders, the M3 table, H, the probe for the logged observation;
  - `random.Random(f"pr8:shuffle:{cls}:{seed}")` draws the 20 shuffles.
- The generator writes:
  - `fixtures/history_dependence/<cls>/seed_<nn>/` with one record file per arm;
  - ground truth (true state and true function) to `.../_truth/`.
- It refuses to overwrite (ADDENDUM S3), and CI checks that the fixtures regenerate byte for byte.

## Known-answer predictions

These hold by construction if the generator and rebuild match the rules above. All have zero tolerance.

| # | Prediction |
|---|---|
| K1 | **Soundness.** Every set rebuild (`none_set`, `multiset`, every `trunc_L`) contains the truth, for every class and seed: zero `WRONG` |
| K2 | **The state is enough.** `state` is `EXACT` for every class and seed |
| K3 | **Full history is enough.** `full` is `EXACT` for every class and seed |
| K4 | **Memoryless baseline.** For M0, every arm is `EXACT` for every seed, including all 20 shuffles |
| K5 | **Counts are enough when order does not matter.** For M1, all `shuffled` and all `multiset` results are `EXACT` |
| K6 | **Order matters where it should.** For M2, M3_2 and M3_4, at least one of the 30 × 20 `shuffled` results is `WRONG` |
| K7 | **Depth.** For M3_d, `trunc_L` with L ≥ d is `EXACT` for every seed. For M2, `trunc_L` is `EXACT` for every seed whose last L events contain an `F` or an `X` |
| K8 | **Silent failure exists.** For each of M1, M2, M3_2 and M3_4, `none_default` is `WRONG` in at least one seed |

K6 and K8 are "at least one" claims. A correct implementation could miss one by chance, and the chance is small but not zero. If one is missed, that is reported as such and is not treated as an implementation fault without evidence.

## Descriptive measures, no prediction

These are reported in full:
- the rate of `WRONG` for `none_default`, for each class;
- for those wrong rebuilds, the share that the logged observation makes visible;
- the `AMBIGUOUS` rate and mean candidate-set size for each class × `none_set`, `multiset` and `trunc_L`;
- the `WRONG` rate across `shuffled`.

## Controls (ADDENDUM S4)

These run in `ifr/checks/`, not `ifr/analysis/`, because they read truth on purpose.
- **C-oracle.** A rebuild that returns the true function. It must score `EXACT` on 100% of cases.
- **C-flip.** A rebuild that returns the true function with one probe changed. It must score `WRONG` on 100% of cases.

If either control fails, the scorer is faulty and no K result counts.

## Decision rule for P12, at this fixture's scope

For each class, report the smallest record in this list that gives `EXACT` for every seed:
1. nothing beyond A, R, C;
2. counts;
3. the last L events, for the smallest such L;
4. the current state;
5. the full history.

The conclusions for P12 then follow:
- **History is needed** for a class where `none_default` is wrong for some seed but `full` is exact.
- **A correct current-state snapshot substitutes for history** where `state` is exact.
- **Order must be kept** where `shuffled` is ever wrong.
- **Counts suffice** where `multiset` is always exact.

## Expected results, stated in advance

K1–K8 are expected to hold, because they follow from the construction. Running the check therefore tests whether the fixtures, rebuild and scorer behave as the rules say, and it shows which minimal record each class needs. It is not a discovery about real systems.

## What this does not establish

- How common path dependence is in real infrastructure.
- What happens when the documented behavior (A) is wrong. Here the rebuild is given correct rules.
- Stale or wrong state snapshots, or incomplete or wrong event logs.
- Enabling conditions that change during the history. C is held constant here.
- Coupled pieces (SP10): there is only one piece here.
- Noisy or non-deterministic function (CLAIM_CHECK U3).
- Anything about PR-7a or PR-7b, which remain unfiled.
