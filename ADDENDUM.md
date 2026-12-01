# Addendum: preservation, compression and reversibility of legacy pieces

Status: open work list, 2026-11-30. Nothing here is implemented unless its state says so. Writing an item down does not resolve it.

The states used below follow Study Aperture's `ADDENDUM.md` (`JinnZ2/study-aperture` @ `b404463`):

| State | Meaning |
|---|---|
| **OPEN** | Needs work |
| **OWNER** | Needs the owner's decision before any work |
| **UNDETERMINED** | Not inspected yet; no finding either way |
| **MEASURED** | Inspected; the finding is linked |
| **DONE** | Implemented, with its enforcement named |

## Origin

The user, 2026-11-30, in the Perplexity thread. The words are kept as received; this was probably dictated:

> "And we need an addendum because, just like anything else in our study aperture, which you might want to look at the study aperture if you need more auditing tools, but just like in there, anything that is old or legacy can be kept or compressed or somehow somehow saved, um, reverse. Ability in, in knowing about how these things are connected would be important."

Perplexity Computer reads it two ways. Both readings are PROPOSED, and both are carried below until the user picks one or keeps both (item P0):
- **Reversibility.** A change made to a legacy piece can be undone.
- **Reverse derivation.** How pieces were connected can be rebuilt later from what was saved.

## Why this changes the design

The design input (DeepSeek) and the plan both treat "remove" and "retire" as end points. Under this addendum, taking a piece out of operation is not the same as taking it out of the record. Each legacy piece then has three things that can be kept, compressed or lost separately:
- its **function**: what it does, in which regimes;
- its **artifact**: the hardware, image, config or data;
- its **connection knowledge**: what it was connected to, under which conditions, and on what evidence.

Plan items this touches:
- S11 (lifecycle and decommission);
- S12 (ledger);
- D7 (recyclability enums);
- D8 (lifecycle states);
- the input's decision set (Keep / Strengthen / Remove / Replace / Isolate / Document / Register).

It also touches review F12 (state vs action) and F13 (transformation lineage).

## P. Preservation and reversibility

| # | Item | State |
|---|---|---|
| P0 | **Which reading.** Reversibility, reverse derivation, or both, as above. | OWNER |
| P1 | **Records are never deleted.** A node or edge leaving operation gets a lifecycle state and a `valid_to` time, and stays in the graph as history. It is never deleted. The registry follows the repo's own rule: originals are not overwritten, and changes are dated. Enforcement: a schema test that has nothing to test yet, because there is no schema (Stage 1). | OPEN |
| P2 | **A preservation action for every legacy decision.** Every Remove, Replace or Retire proposal names one of these actions: `keep_in_place`, `keep_dormant`, `compress`, `save` (archive the artifact plus a connection record), `tombstone` (connection record only), or `dispose` (physical only, allowed after a connection record exists). A proposal that names none is rejected by the ledger generator. Whether `dispose` is allowed at all, and who authorizes it, is item P7. | OPEN |
| P3 | **Reversibility is shown by a test, not claimed.** Each action carries one reversibility class: `REVERSIBLE` (a restore was tested in a declared regime), `CONDITIONALLY_REVERSIBLE` (a restore was tested and needs named inputs, such as a spare part, a license, or a person's knowledge), `IRREVERSIBLE`, or `UNTESTED`. `UNTESTED` is the default. An action can never be marked reversible because of what kind of action it is; only a recorded restore test counts. This builds on the input's own "restore tests" field for the seed bank. | OPEN |
| P4 | **Connection snapshot before any change.** Before a piece changes state, the registry freezes and hashes three sets of records:<br>• every edge touching the piece, across all regimes, with its evidence;<br>• every absence record about the piece;<br>• its dependency, dependent and critical-path trees.<br>The snapshot is the record that reverse derivation (P5) is checked against. | OPEN |
| P5 | **Reverse-derivation test.** Rebuild the dependency trees from the saved records alone (tombstone, archive and snapshot), and compare them to the P4 snapshot. Fidelity is reported as edges recovered, edges lost and edges added, for each regime. This is a known-answer test on fixtures. Proposed as pre-registration PR-7 (not filed). | OPEN |
| P6 | **Compression has a loss ledger.** A compressed form, such as a config archive, a disk image, an emulator, a protocol description or a runbook, records:<br>• what it keeps;<br>• what it drops;<br>• whether the original can be rebuilt from it (lossless, lossy, or untested);<br>• which functions and regimes it still supports.<br>This follows the same idea as Study Aperture's distribution-to-mean substitution audit: a smaller representation is checked against a declared purpose, not assumed adequate. Nothing is compressed without an entry. | OPEN |
| P7 | **Who authorizes an action that cannot be undone.** `dispose`, and anything else marked `IRREVERSIBLE`, needs a human-signed authorization record. Who signs, and whether any irreversible action is allowed for logical or data pieces at all, is undecided. Links to review Q09. | OWNER |
| P8 | **What a legacy piece contributes is recorded before any action.** This is review F11 (normal, disturbance and recovery contribution; repairability; offline operation; low energy use). It is recorded so that a compressed form can be checked for which contributions it keeps (P6). | OPEN |

## S. Study Aperture tools that apply

The files are not copied into this repo. Copying them in with hash pins, as Study Aperture's own `vendored/` folder does, is item S5.

| # | Item | State |
|---|---|---|
| S1 | **Non-detection is not absence.** Study Aperture's `experimental/playground/detection/` keeps three things apart:<br>• `non_detection.py`: a null result within the conditions tested;<br>• `sensitivity.py`: a detection limit established for one instrument under one set of conditions, which does not carry over to others;<br>• `scoped_absence.py`: an absence claim, valid only inside the tested scope and up to that sensitivity, with an UNKNOWN expiry otherwise.<br>Applied here, "no traffic in 90 days" is a non-detection. It can only be turned into a scoped absence claim using the flow instrument's sensitivity for that activity class, sampling rate and window. PR-1's recall table is exactly that sensitivity ladder, and PR-2 and PR-4 apply it. Nothing has been wired up yet. | OPEN |
| S2 | **NO_FIT log.** Study Aperture logs a vocabulary miss before it adds a new value (`no_fit_log.json`, ADDENDUM A3). The same applies to forest roles and legacy labels: a piece that no role fits is logged, not forced into one. This ties to PR-6's "none fits" count. | OPEN |
| S3 | **Outputs refuse to overwrite.** Study Aperture's run scripts refuse to overwrite earlier outputs and regenerate into a new directory. The fixture generator for PR-1 and PR-2 adopts this. **Done 2026-11-30 for that generator and the PR-1 check:** both exit rather than overwrite (`tests/test_generator.py`). | DONE |
| S4 | **A control run.** Study Aperture's Card 09 says a check should include a wrong-rule or random run that is expected to fail, and that a result with no control is UNTESTED. The PR-1 implementation check gets a control: a deliberately broken sampler that the check should catch. **Done 2026-11-30:** two controls (C-k1, C-halfW), defined in `PREREG/amendments/PR-1_A1_2026-11-30.md`; both caught (`RESULTS/PR-1_impl-check_2026-11-30/`). Applies to PR-1 only. | DONE |
| S5 | **Whether to copy the detection modules into this repo** (S1), pinned by hash from `study-aperture` `b404463`, or to reimplement the same rules. | OWNER |

## What this addendum does not establish

- It does not show that any legacy piece can be preserved or restored. P3 and P5 define how that would be shown; nothing has been tested.
- It does not change any filed pre-registration. PR-1 to PR-6 test how pieces are classified, not what is done to them. PR-7 is proposed, not filed.
- It does not settle which reading of the user's words is intended (P0).

## Dated note, 2026-11-30: the user's decisions on P0, P7 and S5

The user's response is saved unedited, with its hash pinned, at `docs/decisions/2026-11-30_owner-response_P0-P7-S5.txt`. Its own status line attributes the research direction to the user ("project originator") and the S5 hybrid recommendation to GPT-6.2. That attribution is kept here. The rows above stay as written; these notes supersede their states.

**Governing principle (the user's).** These things decide findings:
- evidence;
- physical constraints;
- reproducible observations;
- traceable provenance.

These things do not:
- personal preference, including the user's own;
- emotional response;
- institutional convention;
- AI recommendation.

Where evidence is insufficient, the open question is kept and an experiment to tell the explanations apart is set up. Each conclusion keeps the chain Source → Observation → Assumptions → Derivation → Experiment → Result → Independent verification → Scoped conclusion. A missing link is registered as a gap rather than closed by judgment.

| # | Decision | New state |
|---|---|---|
| P0 | **Both readings, investigated separately.** (a) Reversing compression: recover what was kept, and find what was lost. (b) Working backward from observed function: rebuild relationships, enabling conditions and possible configurations. Neither establishes the other. Five things are measured separately: exact reconstruction, functional equivalence, relational preservation, information loss and reconstruction ambiguity. The evidence decides when each is possible. Carried forward as P10. | OPEN |
| P7 | **Irreversible operational actions are out of scope** for this isolated research. Synthetic experiments may study irreversibility without touching outside systems. `dispose`, and anything else marked `IRREVERSIBLE`, is not something this repo carries out. Findings are kept separate from authorization: the evidence chain records consequences and constraints, but it does not authorize anything. For each proposed irreversible transformation in a fixture, the chain records:<br>• the transformation;<br>• which functions, artifacts, relationships and enabling conditions may be lost;<br>• whether recovery or substitution is possible;<br>• which consequences are unmeasured;<br>• the supporting assumptions.<br>Who could authorize an irreversible action outside this repo is not decided, because none is in scope. | DONE for scope. The evidence-chain record is OPEN as P14 |
| S5 | **Keep Study Aperture independent; let a test decide the method.** The user's stated preference: Study Aperture stays a separate methodological repository, not absorbed into this one. GPT-6.2's recommendation, to investigate:<br>• this repo stays executable on its own;<br>• only the needed instruments are imported or reproduced, with source commit and path;<br>• the reproduced instruments are checked against shared known-answer fixtures;<br>• differences are registered;<br>• no circular dependency or self-validation.<br>Either repo may later contribute instruments back. Which method keeps the needed function (copy, reimplement, or other) is to be decided by test S6, not by preference. | OPEN, see S6 |

## Dated note, 2026-11-30: items from IFR-REVIEW-GPT-02

Source: `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-02/`. Every item is GPT-6.2's proposal unless marked otherwise. Discrepancies D1–D4 and unsupported assumptions U1–U7 are in that folder's `CLAIM_CHECK.md`; they are registered there, not reconciled here.

**Enabling conditions.** GPT-02 says the user accepted enabling conditions as a fourth thing to preserve, but that acceptance was not stated in the Perplexity thread. The user's P0 decision does name "enabling conditions" among the things backward derivation should rebuild. That is the user's own wording, and P9 rests on it.

| # | Item | State |
|---|---|---|
| P9 | **Enabling conditions (C) recorded separately** from function, artifact and connections: the environmental, energy, material, information and timing conditions a function needs. The record keeps three cases apart:<br>• the original conditions are kept;<br>• enough is recorded to rebuild them;<br>• enough is recorded to substitute for them.<br>Overlaps P3's named inputs and the `operating_regime` field. "Connection knowledge" (this addendum) and "Relationships" (GPT-02) are both recorded, as separate items (D2). | OPEN |
| P10 | **Two reverse tests, not one.** From P0, PR-7 is split:<br>• **PR-7a**: decompression and loss, built on P6;<br>• **PR-7b**: backward derivation, built on P4/P5 and extended to artifact, function and conditions.<br>Each scores the five P0 measures separately. Where a rebuild is underdetermined, the result is a set of candidates, scored on how many were kept and whether the true one is among them (GPT-02 §7, SP05). An exact rebuild and a functional substitute are scored separately. Neither is filed. | OPEN |
| P11 | **Preservation record per dimension** (GPT-02 §8): one result each for function, artifact, relationships and conditions, plus observation boundary, regime, sensitivity, ambiguity and evidence. No aggregate score. Open points:<br>• outcomes can co-occur, so each holds a set (U4);<br>• `NOT_TESTED` vs `UNTESTED`, and the default value, are not yet reconciled (D1). | OPEN |
| P12 | **History (H).** If function depends on history, a rebuild from A, R and C alone can fail with no visible loss (U2). Proposed known-answer check: a fixture whose function depends on its path, rebuilt with and without the recorded history. If the rebuild fails without history and succeeds with it, H must be recorded. If both succeed, H is not needed at that fixture's scope. Treating F as an output of Φ rather than a fourth peer is U1. | OPEN |
| P13 | **Semantic provenance for reviews.** GPT-02's record and 13 categories live in `REVIEWS/`, as a tool for review intake. They are not part of the registry's record of infrastructure pieces, which is a different kind of object. Where the two meet: P6's loss ledger applies the same idea to artifacts. Missing categories go to a NO_FIT log before any are added (S2); the first entry is attribution change (U7). A pilot coding of the GPT-01 claim check is possible but would not be independent, because Perplexity is a party to it (U5). SP06–SP09 need planted, known transformations and a detector separate from the system that planted them. | OPEN |
| P14 | **Evidence-chain record for irreversible transformations** in fixtures, with the five P7 fields and the governing chain. A link with no evidence is recorded as a gap, never filled in. | OPEN |

SP01–SP10 (GPT-02 §9) are proposed fixtures, not filed. Their mapping to P3–P14 is in that folder's `CLAIM_CHECK.md`.

| # | Item | State |
|---|---|---|
| S6 | **Integration test for S5.**<br>• Reproduce `non_detection`, `sensitivity` and `scoped_absence` from `JinnZ2/study-aperture`, at a pinned commit, inside this repo, with no runtime dependency on Study Aperture.<br>• Run the originals (at that commit) and the reproductions on one shared set of known-answer fixtures. Those fixtures are written from the stated rules, not from either implementation's output, which avoids self-validation.<br>• Acceptance: identical outputs on every fixture. Any difference is registered, with the rule text each side follows.<br>• Running the same check on a vendored copy tests copying in the same way. | OPEN |

## Dated note, 2026-11-30: P12 measured

P12 was run as pre-registration `PREREG/PR-8.md`, filed before any code existed. Results are in `RESULTS/PR-8_history_2026-11-30/`. All eight known-answer predictions hold, and both scorer controls pass. At that fixture's scope:
- **History is needed** for every path-dependent class unless a correct current state is recorded; a correct state is enough in all 150 cases.
- **Order is needed** for sticky failover and the order register. Counts are enough for the wear counter.
- **Silent failures happen.** A rebuild that assumed the documented default state was wrong in 67 of 120 path-dependent cases, and 34 of those were not caught by one logged observation.
- **A never-wrong rebuild exists.** Returning the candidate set from every state was never wrong, at the cost of ambiguity.
- **Limit of the decision rule as filed.** It reports the sample's minimum record, not the class's. For sticky failover, "last 4 events" is a property of these 30 seeds.

| # | Item | State |
|---|---|---|
| P12 | History (H). | MEASURED, at PR-8 scope. The questions PR-8 leaves out stay OPEN: stale states, wrong documented behavior, changing conditions, coupled pieces |
| P15 | **A rebuild without history or state returns the candidate set, not the default state.** Proposed by Perplexity from the PR-8 results; not decided. Ties to P10 (set-valued scoring) and PREREG rule 6 (an ambiguous answer is not a wrong one) | OPEN |

## Dated note, 2026-11-30: P15 decided

The user, in the Perplexity thread, answered "Yes" to Perplexity's question: "Should a rebuild that has neither history nor state return the set of possible functions by default, instead of assuming the starting state?"

| # | Item | State |
|---|---|---|
| P15 | **A rebuild without history or state returns the candidate set, never the default-state guess.** Enforcement:<br>• `ifr/analysis/history_rebuild.py` `rebuild_default()` uses a correct state or full history if one is listed. Otherwise it returns the intersection of the candidate sets from every listed partial record, narrowed by a logged observation if one is listed. Each of those sets contains the truth (PR-8 K1), so the intersection does too.<br>• `tests/test_p15_default.py` checks this on all 150 PR-8 cases, with every combination of records (384 per case). The truth is always in the result, the no-record result equals the full candidate set, and the default-state guess is not an accepted record. | DONE for the PR-8 models. Other models are not covered |

**Exploratory, not pre-registered** (PR-8 fixtures, seeds 0–29). A single logged observation reduced the ambiguous rebuilds without other records from 84 to 53 of 120 path-dependent cases. Mean candidates fell by about half for the order registers (6.70 → 3.53 and 9.00 → 4.73). With all partial records combined, every case was exact. That is no more than the best single partial record already gave in this sample, so it does not show that combining records adds information.
