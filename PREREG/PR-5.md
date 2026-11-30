# PR-5: How much priority rankings depend on the formula

Filed 2026-11-30 by Perplexity Computer. Status: filed, not run.

## Claim under test

The design input proposes this score:

`priority = blast_radius × exposure × exploitability × (1 + ownerless)`

It lists seven factors but uses four, with no scales given (plan A22). The GPT-6.2 review (F09) proposes not combining factors into one score until a decision objective, and someone who owns that objective, are declared.

This check is a sensitivity study only. **No ranking produced here may be used to propose an action.**

## Factors in the fixtures

| Symbol | Meaning | Scale |
|---|---|---|
| B | Count of transitive dependents | Divided by the largest count in the fixture, giving [0,1] |
| E | Exposure | 0 internal, 0.5 partner, 1 internet-facing |
| X | Exploitability | Highest seeded vulnerability score / 10, in [0,1] |
| O | Ownerless | 0 or 1 |
| D | Data sensitivity | 0, 1/3, 2/3 or 1 |
| U | Non-substitutability | 1 − (number of substitutes / largest number of substitutes) |
| T | Recovery time | Divided by the largest in the fixture, giving [0,1] |

In each fixture, 20% of factor values are masked as **unknown**, chosen uniformly at random from the generator's stream.

## Rankers

| ID | Rule | How unknown values are handled |
|---|---|---|
| R1 | Input formula as written: B × E × X × (1 + O) | Unknown is set to 0. This is the naive encoding, used to show its effect |
| R1i | Input formula | The rank is computed twice, with unknown set to 0 and with unknown set to 1, giving a rank interval |
| R2 | Equal-weight sum of all 7 factors | Rank interval, as in R1i |
| R3 | Lexicographic order: B, then E, then X | Rank interval |
| R4 | Pareto layers over all 7 factors, with no weights | Unknown values excluded from the dominance comparisons |

## Fixture: `forest_risk`

30 fixtures, seeds 0–29, each with 150 nodes. The factor values are drawn by the generator from distributions written to `_truth/params.json`.

## Metrics

- Kendall's tau-b between each pair of rankers, using the midpoint of each rank interval, per seed. Reported as the median and interquartile range.
- Overlap of the top 10 nodes for each pair of rankers.
- For R1: the fraction of nodes whose score is 0 because of a **true zero** factor, and separately the fraction that are 0 because of an **unknown**.
- For R1i, R2 and R3: the median width of the rank interval.

## Decision criteria

- If the median tau-b for any pair is below 0.6, the README must say that the priority ranking depends on the choice of formula.
- If R1 turns more than 0 nodes to 0 because of unknown values, the results must report it. The schema must then keep "unknown" distinct from 0 (an input to decision D13).
- None of these criteria picks a ranker. Choosing one requires the decision objective and its owner to be declared first (review F09; plan open decision D13).

## What a result does not establish

- Which ranking is correct. Without a declared objective there is no correct ranking.
- How any factor is spread across real infrastructure.
