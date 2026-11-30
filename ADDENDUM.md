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
