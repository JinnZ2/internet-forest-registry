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
| `READING_NOTES.md` | Dated notes on places where a reader's summary differs from the source | Perplexity Computer |
| `PREREG/` | Pre-registered checks PR-1 to PR-6, frozen by hash and not yet run | Perplexity Computer |
| `ADDENDUM.md` | Open work list: preservation, compression and reversibility of legacy pieces, plus Study Aperture tools that apply | Requested by the user; written by Perplexity Computer |
| `CORRECTIONS/` | Dated notes beside the original claims. Originals are never overwritten | Perplexity Computer |

`HASHES.sha256` pins the three files kept exactly as received and the six filed pre-registrations. CI runs `sha256sum -c HASHES.sha256` and fails if any of them changes.

## What this repo does not yet establish

It does not establish that any proposal here is valid. It also does not show that forest roles help people understand networks better than plain engineering labels would. The pre-registered checks have been filed but not run.
