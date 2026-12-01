# Pre-registrations

Filed 2026-11-30 by Perplexity Computer, on the user's instruction ("File the pre-registered checks PR-1 through PR-6 in the repo"). The code that will run these checks does not exist yet.

## Rules

1. **Frozen once filed.** Each `PR-n.md` is pinned in `HASHES.sha256`, and CI fails if a filed pre-registration changes. To change one, add `amendments/PR-n_A<k>_YYYY-MM-DD.md`, saying what changed, why, and whether any result had been seen when the amendment was written.
2. **Results go in their own files.** Results go in `RESULTS/PR-n_YYYY-MM-DD.md` and never edit the pre-registration. Each results file reports every metric listed in its pre-registration, including ones that came out unfavourably.
3. **Commit traceability.** The filing commit is the commit that first adds the file (`git log --diff-filter=A -- PREREG/PR-n.md`). Every results file names the commit of the code that produced it.
4. **Ground truth is hidden.** Fixture generators write ground truth to `fixtures/<name>/_truth/`. Analyzer code must never read from that directory. A test enforcing this is required before any results count (planned for Stage 2).
5. **Seeds are fixed.** Fixture seeds are 0–29 (30 fixtures per configuration) unless a pre-registration says otherwise. No seeds may be added or dropped after results are seen.
6. **Abstaining counts as an outcome.** Wherever a check can answer "unknown" or "investigate", results report three counts separately: correct decisions, correct abstentions, and wrong decisions (see the IFR-REVIEW-GPT-01 section 19 and the plan's dated note 6).
7. **Where thresholds come from.** The numerical thresholds (0.95, 0.6, 0.4, 0.05) were chosen by Perplexity Computer, mostly carried over from the plan. They are not derived from data or literature. A result that just clears or just misses one is still reported with its exact value.
8. **Not run until prerequisites are met.** A check whose prerequisites (listed in each file) are not met is not run. Running it early is a protocol deviation and has to be recorded.

## Index

| ID | Question | Design-input or review items | Prerequisites |
|---|---|---|---|
| [PR-1](PR-1.md) | Does flow-based discovery recover rarely active edges? | Plan A18; review F03, F07, T01, T06 | Fixture generator (Stage 2) |
| [PR-2](PR-2.md) | How often does the "no traffic in 90 days" rule mislabel required edges as vestigial? | Plan A19, A24; review F03 | PR-1 fixtures |
| [PR-3](PR-3.md) | Do the competing definitions of snag, coppice and necrotic agree with each other, and with what the fixtures actually contain? | Plan A11–A13; review F04, T04, T15 | Fixtures with legacy attributes |
| [PR-4](PR-4.md) | Is the keep-or-remove truth table complete and safe once operating regime is included? | Plan A17, A24; review F03, F05, T01, T05 | PR-1 fixtures and a regime simulator |
| [PR-5](PR-5.md) | How much do priority rankings depend on the formula chosen? | Plan A22; review F09 | Fixtures with risk attributes |
| [PR-6](PR-6.md) | Can independent labelers apply the role vocabulary and edge fields consistently? | Plan A3–A5, D11; review F05 | Vocabulary pinned by hash (Stage 1) |
| [PR-8](PR-8.md) | Does rebuilding a piece's function need its history, or is a current state, a count or a recent window enough? Filed 2026-11-30, on the user's instruction to start on P12 | ADDENDUM P12; IFR-REVIEW-GPT-02 §5, CLAIM_CHECK U2 | Its own generator (built after filing) |

## Where these differ from the plan's summary table

The plan (section 5.1) summarizes PR-1 to PR-6 in one line each. These files make them specific. Three changes come from the plan's dated notes after IFR-REVIEW-GPT-01, applied here by Perplexity Computer as part of filing. The user did not decide them separately.
- PR-4 depends on the operating regime (dated note 3).
- PR-2, PR-3 and PR-4 report abstentions as their own outcome (dated note 6).
- PR-6 labels both the plan's 3 edge fields and the review's 7 (dated note 4).
