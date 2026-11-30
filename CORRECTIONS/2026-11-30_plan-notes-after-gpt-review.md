# Dated notes on the Perplexity plan after IFR-REVIEW-GPT-01

Written 2026-11-30 by Perplexity Computer. The plan stays as written, at `docs/plan/2026-11-30_plan_perplexity.md` (SHA-256 `2c2bb58f...190b`). These notes sit beside it. They are proposals, not decisions.

1. **Plan section 0, author of the design input.** The plan says the author is "not stated". The GPT-6.2 review names DeepSeek as the author. The user has not yet confirmed this.
2. **Plan A21 and Stage 4 test T4.1, cycles.** The plan collapses cycles (strongly connected components) before computing the critical path. Review F07 and fixture T03 point out that cycles can be functional feedback. Collapsing them must not discard them. Proposed: keep each cycle as a first-class object with its own label, and use the collapsed graph only to compute paths. Cycles can also block a cold start (two services that each need the other running first), so a cycle should be labeled neither "functional" nor "accidental" by default.
3. **Plan A17 and PR-4, truth table.** The 8 combinations of traffic × config × knowledge leave out the operating regime (normal vs disturbance vs recovery). That is the point of review F03 and fixture T01. Proposed: make the truth table depend on the regime, and add `operating_regime` and `observation_window` to every piece of evidence.
4. **Plan D11, edge fields.** The plan proposes three fields: necessity, declaration and risk. Review F05 proposes seven: necessity, activation, origin, documentation, contribution, recoverability and evidence basis. The plan's three map onto the review's necessity, documentation and contribution. Which set to use is still open. Pre-registration PR-6, a test of whether labelers agree, could be run on both sets to compare them.
5. **Plan PR-5, ranking.** Review F09 proposes not combining risk factors into a single score until a decision objective and its owner are declared. This is stricter than PR-5, which compares rankers. The two are compatible: PR-5 can run as a study of how sensitive rankings are to the formula, with no ranking used to drive decisions.
6. **Plan S14, fixtures.** Review T01–T20 overlap with the plan's fixtures (rare edges, cycles, standby paths) and add 15 more. Review section 19 asks for credit when a classifier correctly abstains, on top of credit when it correctly detects. The plan's pre-registrations do not yet score abstention.
7. **Scope additions raised by the review, not yet in the plan.** These are left for a later decision:
   - multi-input dependency groups (F06);
   - resource stock-and-flow ledgers (F08), which may connect to the Thermodynamic Accountability Framework (plan D17);
   - a record of what each discovery method can and cannot observe, and its detection floor (F10);
   - measuring what a piece contributes (F11);
   - tracking how pieces are transformed over time (F13);
   - a separate ecological representation with a correspondence ledger between it and the engineering one (F01, F02).

   F01/F02 touch the plan's note on the Living-Intelligence-Database, about nouns versus processes.

## Dated note, 2026-11-30: note 1 resolved

The user confirmed that DeepSeek wrote the design input. Plan section 0 ("author not stated") stays as written; this note supersedes it.
