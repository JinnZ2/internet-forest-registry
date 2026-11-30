# PR-6: Consistency of the role vocabulary and the edge-field sets across labelers

Filed 2026-11-30 by Perplexity Computer. Status: filed, not run.

Prerequisite: the Stage 1 vocabulary (`vocab/*.yaml`) exists and is pinned by hash in an amendment (`amendments/PR-6_A1_*.md`) before any labeling starts. If the vocabulary changes after labeling has begun, all labeling restarts and the earlier labels are kept as a separate run.

## Claim under test

The design input says that forest roles give "role names for human understanding". The plan (A3–A5) and the GPT-6.2 review (F05) both point out that the roles overlap and that the necessity labels mix separate axes.

This check measures only whether independent labelers apply the terms the same way. **It does not measure whether the terms help anyone understand anything.**

## Items

- **50 pieces**: 10 for each `entity_kind` (physical, logical, organizational, human, data), drawn from the fixture generator with seed 0.
- **50 edges**, drawn from the PR-4 fixture with seed 0, stratified by ground-truth class.
- Each item is described in plain engineering terms by a template that never uses forest words. The descriptions are generated and pinned by hash in the same amendment as the vocabulary.

## Labelers

- At least 3, working independently. At least 2 must be AI systems from different providers. A human labeler is optional.
- For each labeler, record: the system name, its model version (or "unknown"), the date, and the full transcript.
- No labeler sees another labeler's output. Perplexity Computer does not label, because it wrote the vocabulary.

## Instructions given to every labeler, word for word

> You are given a vocabulary file and a list of items. For each piece, assign every forest role and every layer from the vocabulary that applies, or "none fits". For each edge, fill in field set A and field set B as defined in the vocabulary file. Use only the definitions and inclusion tests in the vocabulary file. Do not consult other labelers. Give a one-line reason for each assignment.

## Field sets compared (from the plan's dated note 4)

| Set | Fields |
|---|---|
| A (from the plan, D11) | necessity, declaration, risk |
| B (from review F05) | necessity, activation, origin, documentation, contribution, recoverability, evidence_basis |

## Metrics

- **Roles and layers:** a piece can have more than one, so each role is scored as present or absent per item. Report Fleiss' kappa for each role across labelers, and how often each labeler chose "none fits".
- **Edge fields:** Fleiss' kappa for each field in sets A and B. For fields that have a ground-truth equivalent in the fixture (necessity, declaration/documentation, activation), also report agreement between labelers' answers and ground truth.

## Decision criteria

- A role or field with kappa ≥ 0.6 is kept as written.
- A role or field with kappa from 0.4 up to (but not including) 0.6 is flagged, and its inclusion test is rewritten in an amendment.
- A role or field with kappa < 0.4 must have its inclusion test revised, or the term must be merged or split, before Stage 2 depends on it.
- Choosing between set A and set B is decision D11, which stays with the user. These results are one input to it, alongside agreement with ground truth.

## What a result does not establish

- That the forest roles help people understand or run networks.
- That AI labelers' agreement matches what human operators would agree on.
- That high agreement means a term is correct. Labelers can agree on a bad definition.
