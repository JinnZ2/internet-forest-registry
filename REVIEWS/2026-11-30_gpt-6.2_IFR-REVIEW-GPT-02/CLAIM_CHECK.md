# Claim check: IFR-REVIEW-GPT-02 against the repository

Checked 2026-11-30 by Perplexity Computer against `main` @ `8b4ba57`. Section numbers (§) refer to `review.txt` in this folder.

Like the claim check of GPT-01, this file records whether each claim about the repository or its sources is accurate. It does not judge whether the proposals are sound, which is left to tests. The last section answers the integration request in §11.

Status values:
- **holds**: the claim matches the repository.
- **partly**: the claim is accurate in part but changes or leaves out something.
- **not checkable**: the claim cannot be checked from the repository or this thread.
- **proposal**: the item is a proposal, not a claim.

## Claims about the repository and earlier records

| Item | Claim | Status | Location and note |
|---|---|---|---|
| §1, §2 | The original review is kept intact and frozen | holds | `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-01/review.txt` is pinned in `HASHES.sha256`. CI runs `sha256sum -c` on every push |
| §2 | The corrections are appended and individually linked to the claims they affect | holds | This was already done before GPT-02. `CLAIM_CHECK.md` (GPT-01) is keyed by review item ID (F03, F04, F07 row 1, and so on). `READING_NOTES.md` cites the same IDs |
| §2 bullet 1 | Corrections concerned "omitted qualifying conditions" | holds | GPT-01 claim check: F07 row 1 ("no redundancy"), row 3 ("or legacy"), row 4 ("no dependents"), F03 (the three-test rule) |
| §2 bullet 2 | "Strengthening of source claims beyond their original wording" | holds | F07 row 5: "each hop is a failure point" became "necessarily increase failure probability" |
| §2 bullet 3 | "Underrepresentation of existing preservation options" | partly | The GPT-01 claim check (F11) recorded decision options: Keep, Strengthen, Document, Register, `register_only`. It did not call them preservation options. The design input does contain more that fits "preservation" which the claim check did not cite: the seed bank with "restore tests" (lines 12, 47), "archive" and "retain" for logical pieces and data (lines 95–96), and "keep the graph as ground truth" (line 323). The heading is GPT-02's broader wording; the input supports it more than the claim check said |
| §2 bullet 4 | "Attribution of conclusions not explicitly established by DeepSeek" | holds | F04 (snag: "dead" comes from the label, not the definition), F07 row 6 (no sentence says multiple providers establish redundancy) |
| §2 bullet 5 | "Transformation of structural observations into probabilistic claims" | partly | One instance only, F07 row 5. Calling it a category of correction is GPT-02's generalization. The GPT-01 claim check does not name such a category |
| §2 | The list of corrections | partly | It leaves out that 13 of the 20 checked claims held. It also leaves out F03's finer point: the concern applies to the input's example ledger (legacy-ldap-01), not to its stated rule |
| §4 | The original addendum split preservation into Function, Artifact and Relationships | partly | `ADDENDUM.md` ("Why this changes the design") names **function**, **artifact** and **connection knowledge**: "what it was connected to, under which conditions, and on what evidence". GPT-02 renames the third to **Relationships**: "what exchanges, dependencies and coupled functions are sustained". That changes it from a record about connections to the connections themselves. In GPT-02's own vocabulary that is a `RELATIONSHIP_CHANGED` or `RECLASSIFIED` transformation. See reading note R1 |
| §4 | The split came from the project originator's addendum | partly | The user's words (quoted in `ADDENDUM.md`, "Origin") name keeping, compressing or saving old pieces, and "reverse. Ability in ... knowing about how these things are connected". The three-part split is Perplexity's structuring of those words, not the user's. See reading note R2 |
| §4, §5, §12 | The originator accepted the three-structure investigation and the fourth dimension | not checkable | Not stated in the Perplexity thread. Recorded in `PROVENANCE.md` as GPT-02's report, pending the user's confirmation |
| §9, §11 | PR-7 exists as something to sit "alongside" | holds | `ADDENDUM.md` P5: "Proposed as pre-registration PR-7 (not filed)". PR-7 is not frozen, so nothing in it needs an amendment |
| §12 | `repository_modification: NONE`, `frozen_preregistration_modification: NONE` | holds | `git log` shows only Perplexity commits made at the user's direction. All pins in `HASHES.sha256` still pass |
| §12 | "The repository files were not independently reopened" | not checkable | Self-report. See `PROVENANCE.md` |

## Proposals

These are proposals, not checkable as claims:
- §3: the semantic-provenance schema and its 13 categories;
- §5: enabling conditions (`C`), and `F(t) = Φ(A, R, C, H)`;
- §6: the examples of lost conditions;
- §7: the extended scope of reverse derivation;
- §8: the preservation record and its 8 outcomes;
- §9: SP01–SP10;
- §10: the "provenance of reasoning" sequence.

## Integration request (§11)

### Overlap with what the repository already has

| GPT-02 item | Existing counterpart | Difference |
|---|---|---|
| §5 enabling conditions `C` | `ADDENDUM.md` P3, `CONDITIONALLY_REVERSIBLE`: a restore "needs named inputs, such as a spare part, a license, or a person's knowledge". The `operating_regime` field (`CORRECTIONS/…` note 3). P8's contribution by regime | In the repository, conditions are attached to a restore test and to evidence. GPT-02 makes them a dimension that is itself preserved, kept or lost. That is new |
| §6 "original conditions" vs "enough information to reconstruct or substitute them" | P3 (`REVIEWS`) versus P6 (loss ledger: "whether the original can be rebuilt from it") | Not stated for conditions. New |
| §7 relational geometry | P4 (snapshot) + P5 (rebuild trees, report edges recovered / lost / added) | P5 covers only the relational part. GPT-02 adds artifact, function, conditions, substitutes and "unrecognized functionality" |
| §7 underdetermined reconstruction | PR-1's own setting: flow data at low sampling cannot tell some edges apart. Study Aperture `scoped_absence` | Not stated for reconstruction. New |
| §8 outcomes | P3 (`REVERSIBLE`, `CONDITIONALLY_REVERSIBLE`, `IRREVERSIBLE`, `UNTESTED`). P6 (lossless / lossy / untested). S1 (scoped absence) | P3 classifies an action; §8 classifies a dimension after an action. They are compatible but different. `NOT_TESTED` (GPT-02) vs `UNTESTED` (P3): the same meaning under two names. See discrepancy D1 |
| §8 "No aggregate preservation score" | GPT-01 F09, `CORRECTIONS/…` note 5 (no single risk score until there is a declared objective) | Consistent |
| §3 semantic provenance | This folder and the GPT-01 one: `CLAIM_CHECK.md` (holds / partly / not checkable), `READING_NOTES.md`. P6 (keeps / drops) for compressed artifacts | The repository already records semantic provenance for reviews, coarsely. GPT-02's 13 categories are a finer coding of the same thing. P6 is the same idea applied to artifacts |
| SP01 | P3 conditional reversibility | SP01 gives P3 a fixture |
| SP03, SP10 | P4/P5. GPT-01 F06 (AND/OR dependency groups). Plan note on keeping cycles as objects | SP10 (coupling lost while the parts survive) has no fixture yet. Nearest is F06 |
| SP05 | PR-1 recall table (what flow sampling can and cannot see) | Same kind of problem, applied to reconstruction |
| SP06, SP07 | The GPT-01 claim check is a real, non-synthetic instance of both. Its "New in the review, with no counterpart in the plan" list is SP07 done by hand | See unsupported assumption U5 |

### Discrepancies (registered, not reconciled)

- **D1. `NOT_TESTED` vs `UNTESTED`.** These mean the same thing under two names. The repository uses `UNTESTED` (P3). No default is set for §8 outcomes. P3 makes `UNTESTED` the default. Not reconciled here.
- **D2. "Connection knowledge" vs "Relationships".** See the §4 row above. These are two different things to preserve:
  - a record of a connection can survive while the connection is gone;
  - a connection can continue while no record of it exists.

  Both are worth keeping as separate items. Not reconciled here.
- **D3. Status in the header.** GPT-02 opens with "Accepted research direction". Every repository record of these items says OPEN, OWNER or PROPOSED. The repository's states stand until the user confirms otherwise.
- **D4. "Independently preservable" (§4) vs "not presumed causally independent" (§5).** §4 says the three structures are independently preservable. §5 says the four are distinguishable but not causally independent, with F a function of the others. Both can hold: they can be measured separately even though they are not causally separate. But "independently preservable" in §4 reads stronger than §5 allows.

### Unsupported assumptions in GPT-02

- **U1. F is an output, not a peer.** With `F = Φ(A, R, C, H)`, function is computed from the other three plus history, so the four are not four dimensions of the same kind. Function can be measured directly, which is useful as a check. But if A, R, C and H are all kept and Φ is fixed, F is fixed too, so "preserving one does not establish the others" does not apply to F in the same way.
- **U2. History in the formula but not in the record.** `H` enters Φ but is excluded from the preservation dimensions. If function depends on history, then rebuilding it from kept A, R and C alone (SP04, §7) can fail even though nothing in the record shows a loss. What the repository records of history so far: P1 (`valid_to`, never delete) and P4 (edges across regimes).
- **U3. Φ is deterministic.** No noise term, and no regime term separate from C. Whether `operating_regime` belongs inside C or alongside it is not stated, though §8 lists it as a separate field.
- **U4. The §8 outcomes are listed as alternatives, but several can hold at once.** For example, RECONSTRUCTABLE together with SUBSTITUTABLE and PARTIALLY_PRESERVED. A single value per dimension cannot hold that. It needs a set, or separate fields.
- **U5. "All fixtures synthetic" (§9) for SP06–SP09.** These are about text being transformed by a reviewing system. A known-answer fixture needs transformations planted in a known way, plus a detector that is not the system that planted them. Running a live model to produce the transformation is neither deterministic nor synthetic in the sense used here. The GPT-01 claim check can serve as a real pilot case, but its coder (Perplexity) is a party to it, so it is not an independent coding.
- **U6. "Previously unrecognized functionality" (§7) has no known answer.** If a fixture plants it, it is recognized by construction. A test of it would need a stated definition of "unrecognized", for example: not in the declared function list, but measurable by the fixture's own observable.
- **U7. The vocabulary has no attribution category.** §2 lists "attribution of conclusions not explicitly established" as a correction. GPT-02's own §4–§5 statements about what the originator accepted are an example of it. But none of the 13 categories covers a change in who is said to hold a claim; `ADDED` comes closest. Study Aperture's practice (S2) would log this as a NO_FIT entry before adding a category.

### Compatibility with PR-7

PR-7 is drafted in `ADDENDUM.md` P5 and is not filed. It is a known-answer test that rebuilds dependency trees from saved records. GPT-02 asks three things of it:
- **Score more than edges.** PR-7 scores edges only. Scoring artifact, function and conditions as well needs fixtures that carry those as ground truth.
- **Allow more than one answer.** PR-7 assumes there is one right answer. Where a rebuild is underdetermined (§7, SP05), the answer is a set of candidates, and the score needs to say how many were kept and whether the true one is among them.
- **Score substitution separately.** "Exact rebuild" and "functional substitute" need separate scores (§7).

None of this conflicts with anything filed. It should be settled before PR-7 is filed. Proposed as addendum items P9–P13.

## What this check does not establish

- It does not establish that any GPT-02 proposal is sound or testable as stated.
- It does not establish whether the user accepted what GPT-02 says they accepted.
- It does not code GPT-01 with the 13 categories. That would be a pilot, and see U5 on why it would not be independent.
