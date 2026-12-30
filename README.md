# Internet Forest Registry

Status: proposal. Nothing here is implemented or validated.

This repo is for a faceted registry of Internet and infrastructure pieces. Each piece is described along several facets, connections between pieces are typed and backed by evidence, and the design covers legacy discovery and dependency analysis. All work is planned to run on synthetic fixtures only. The repo does no live network discovery.

## Contents

| Path | What it is | Author |
|---|---|---|
| `docs/source/2026-11-30_design-input_deepseek.txt` | Original design input, kept exactly as received | DeepSeek (confirmed by the user, 2026-11-30) |
| `docs/plan/2026-11-30_plan_perplexity.md` | Segmented plan, implementation stages, audit plan | Perplexity Computer |
| `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-01/review.txt` | Outside review, kept exactly as received | GPT-6.2 |
| `REVIEWS/.../PROVENANCE.md`, `CLAIM_CHECK.md` | Provenance record, and a check of the review's claims against the source | Perplexity Computer |
| `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-02/review.txt` | Second outside document: semantic provenance and preservation proposals, kept exactly as received | GPT-6.2 |
| `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-02/PROVENANCE.md`, `CLAIM_CHECK.md` | Provenance record, and a check of GPT-02 against the repository, with overlap, discrepancies D1–D4, unsupported assumptions U1–U7, and PR-7 compatibility | Perplexity Computer |
| `docs/decisions/2026-11-30_owner-response_P0-P7-S5.txt` | The user's decisions on P0, P7 and S5, kept exactly as received | The user (research direction); GPT-6.2 (S5 hybrid recommendation, as the text states) |
| `READING_NOTES.md` | Dated notes on places where a reader's summary differs from the source | Perplexity Computer |
| `PREREG/` | Pre-registered checks PR-1 to PR-6, frozen by hash. Run status: PR-1 implementation check, H and C1 done; PR-2 run 2026-12-29; PR-3 to PR-6 not run | Perplexity Computer |
| `ADDENDUM.md` | Open work list: preservation, compression and reversibility of legacy pieces, plus Study Aperture tools that apply | Requested by the user; written by Perplexity Computer |
| `ifr/`, `tests/` | PR-1/PR-2 fixture generator, flow analyzer (cannot read ground truth), analytical expectations, PR-1 implementation check. Python ≥ 3.12, stdlib only | Perplexity Computer |
| `fixtures/` | Generated fixtures `forest_rare_edges` (PR-1), `forest_rare_edges_vestigial` (PR-2) and `history_dependence` (PR-8), seeds 0–29 | Generated |
| `RESULTS/` | `PR-1_impl-check_2026-11-30/`: implementation check PASS (amended), controls caught. `PR-8_history_2026-11-30/`: K1–K8 hold, controls pass. `PR-2_run_2026-12-29/`: all three rules label required edges vestigial; H2.1 holds | Perplexity Computer |
| `CORRECTIONS/` | Dated notes beside the original claims. Originals are never overwritten | Perplexity Computer |

`HASHES.sha256` pins the files kept exactly as received (five as of the GPT-02 intake) and the six filed pre-registrations. CI runs `sha256sum -c HASHES.sha256` and fails if any of them changes.

## What this repo does not yet establish

It does not establish that any proposal here is valid. It also does not show that forest roles help people understand networks better than plain engineering labels would. The PR-1 implementation check has been run (it checks the simulator, not the claim). No pre-registered hypothesis has been assessed.

## Note added 2026-12-29 after the PR-2 run

PR-2 (90-day no-traffic rule) found a false-vestigial rate above 0 for all three rules (R-traffic, R-example, R-full) in at least one cell. Per the pre-registered criterion: **the no-traffic rule alone cannot propose removal**, and any removal proposal based on it also needs the PR-4 regime test. There is no ledger generator in this repo yet; when one is written, it must carry this statement.


<!-- independent-audit-project-v0.1 -->
## Independent audit project

Note 2026-12-01: This repository is linked to the [Independent Code Audit, Anchor Resilience and Historical Precedence Protocol v0.1](https://github.com/JinnZ2/JinnZ2/blob/main/AUDIT_PROTOCOL.md) — **PROPOSED**. See the [oldest-first progress list](https://github.com/JinnZ2/JinnZ2/blob/main/audit/REPOSITORY_STATUS.md) and [this repository’s current state](audit/PROJECT_STATUS.json). Publication is not audit completion or independent verification; original artifacts and registered baseline history remain intact.
<!-- /independent-audit-project-v0.1 -->
