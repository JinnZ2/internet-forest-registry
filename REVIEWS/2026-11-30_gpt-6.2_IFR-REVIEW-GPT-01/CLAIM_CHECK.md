# Claim check: IFR-REVIEW-GPT-01 against the design input

Checked 2026-11-30 by Perplexity Computer. Source checked against: `docs/source/2026-11-30_design-input_deepseek.txt` (SHA-256 `9cedb93c00e817b4beb9f3bf991d3fa34c809e3d4d527c4fcb515aa418345aa0`). Line numbers refer to that file. Quotes were matched with `grep -F`.

There is no code yet, so no claim could be checked by running anything. This file only records whether each claim about the input is accurate. Whether the review's proposals are sound is a separate question, left to the pre-registered tests.

Status values:
- holds: the claim matches the input.
- partly: the claim is accurate in part but leaves out a condition the input states.
- not checkable: the item is a proposal, not a claim about the input.

## Quotes and characterizations of the input

| Review item | Claim about the input | Status | Location and note |
|---|---|---|---|
| F01 | Quote: "The forest gives us role names; engineering needs identifiers, relationships, lifecycle, provenance, and evidence." | holds | Verbatim, line 19 |
| F03 | The input treats observed inactivity as enough to establish obsolescence | partly | The input's stated rule for "removal candidate" needs the traffic, config and knowledge tests all to fail, not inactivity alone (Section 6 of the input, "practical test"). Its example ledger (legacy-ldap-01) does mark an item "remove" on inactivity plus no config reference, without the knowledge test. So the review's concern applies to the example, not to the rule as written |
| F04 | Legacy labels pair an observation with an untested conclusion | partly | Holds for coppice, feral, invasive, heart rot and ranger-less as label wording. For snag, the input's own definition says "still serving traffic" (`grep`: 1 match). The input does not conclude "functionally dead"; the word "dead" in the label carries that suggestion. For coppice, the input gives no explicit "caused degradation" claim; that is the review's reading of the framing |
| F05 | Five necessity labels; they are not mutually exclusive | holds | Section 2 of the input's dependency part. Matches Perplexity plan A16 |
| F07 row 1 | "High fan-in identifies a single point of failure" | partly | The input says "node with high fan-in (many dependents), no redundancy" (line 375). It adds "no redundancy" as a condition. The review's point still holds in this form: the input does not say how "no redundancy" is determined |
| F07 row 2 | Longest chain determines recovery time | holds | "the thing that determines recovery time" |
| F07 row 3 | Cycles are almost always accidental | holds | "almost always accidental or legacy". The review leaves out "or legacy" |
| F07 row 4 | No traffic establishes an orphan | partly | The input says "no dependents and no traffic" (both conditions). The review leaves out "no dependents" |
| F07 row 5 | Deep chains necessarily increase failure probability | partly | The input says "each hop is a failure point". "Necessarily increase failure probability" is the review's stronger restatement |
| F07 row 6 | Multiple providers establish redundancy | partly | No sentence in the input says this. The nearest is the Biodiversity row: "Protocol/service/provider diversity → Redundancy and resilience" (line 17) |
| F07 row 7 | Flow data establishes the real graph | holds | "This gives you the real graph, not the intended one." Matches Perplexity plan A18 |
| F07 row 8 | Graphs tell the truth | holds | "Hierarchy lies; graphs tell the truth." Matches Perplexity plan Section 1 non-goals |
| F08 | No energy, material or water accounting | holds | The input names power and facilities as substrate (line 4 table) and lists physical recycling actions. It has no stock-and-flow ledger |
| F09 | Formula quoted; a zero factor erases the score | holds | Verbatim formula. The `(1 + ownerless)` term cannot be zero; the other three factors can. Matches Perplexity plan A22 |
| F10 | The input names complementary discovery methods | holds | "Use all three; each finds what the others miss." The input also says "An edge without evidence is a hypothesis, not a dependency", which already points toward the review's point that "absent record ≠ absent relationship". The review does not mention this sentence |
| F11 | The workflow emphasizes removal, replacement, patching and isolation | partly | The input's decision set also includes Keep, Strengthen, Document and Register, and a `register_only` remediation. Accurate that it has no instrument for measuring what a piece contributes |
| F12 | The lifecycle enum mixes states and actions | holds | Line 117: `planned \| active \| degraded \| decommissioning \| recycled \| archived \| disposed`. Overlaps with Perplexity plan A9 |
| F13 | Stable ID does not establish stable function | holds | The input calls for a "stable ID" (2 matches). It has no lineage predicates |
| F06 | Relationships are only pairwise | holds | All predicates in the input are binary |

## Proposals (not checkable as claims about the input)

F02 (ecological mechanisms table), the G(t,c) form in F03, the AND/OR dependency groups in F06, the stock equation in F08, the R vector in F09, the discovery record and outcome vocabulary in F10, the contribution dimensions in F11, the record schema in section 18, fixtures T01–T20, isolation rules (section 20), Q01–Q10, and phases A–G.

## Self-reported counts (section 24)

- findings_registered: 13 → F01–F13 present: holds.
- synthetic_tests_proposed: 20 → T01–T20 present: holds.
- open_design_questions: 10 → Q01–Q10 present: holds.

## Overlap with the Perplexity plan

The review says it could not access the Perplexity plan. If that is true, the following overlaps were reached independently. That cannot be verified.

| Perplexity plan | Review |
|---|---|
| A16 (necessity mixes axes) | F05 |
| A18, A19 (flow sampling, 90-day rule) | F03, F07 |
| A22 (zero factor, missing scales) | F09 |
| A9 (lifecycle gaps) | F12 |
| A11–A13 (unstable legacy definitions) | F04 (a different angle: built-in judgment rather than competing detectors) |
| Non-goal "graph is not truth" | F07 |

New in the review, with no counterpart in the plan: F01, F02, F06, F08, F10 (coverage ledger), F11, F13, fixtures T01–T20, Q01–Q10.
