# Internet Forest Registry: Segmented Plan, Implementation Stages, and Audit Plan

Draft dated 2026-11-30. Status: proposal. Nothing here is approved, implemented, or validated.

## 0. Provenance of the design input

- Source: one pasted text (about 23 KB), given 2026-11-30, titled "Segmented Plan, organized Stages of implementation, and audit plan for new repo around: ...".
- The paste does not name its author. Most of it reads as assistant replies ("Yes. Let's assemble it as a faceted registry..."). Only the title line asks for anything; that is the user's request. The rest is treated here as **design input to be tested**, not as the user's positions.
- The input should be committed to the repo as-is at `docs/source/2026-11-30_design-input.md`, with a SHA-256 hash. Corrections go in dated notes beside it, never as edits to it.
- What the input contains: (1) a forest-to-Internet role table; (2) six classification facets and a record schema; (3) a relationship vocabulary; (4) provenance and audit fields; (5) recycling and decommission logic; (6) legacy subtypes, discovery methods, red-flag queries and a priority score; (7) dependency-tree derivation, five necessity labels, gap analysis, and a per-node dependency ledger.

## 1. Scope and non-goals

In scope:
- A registry of Internet and infrastructure pieces, sorted by facets, with typed, evidence-backed edges between them.
- Views derived from that registry: dependency trees, legacy flags, necessity classes, priority rankings, decommission checklists, and drift audits.
- Synthetic fixtures with known ground truth, so every analysis can be scored before it touches real data.

Not in scope (these need a separate decision before they enter the repo):
- **Active probing of any network.** That means port scans, banner grabbing, SNMP walks and API enumeration. These need written authorization for a declared scope. The default build is offline: it only imports files the operator supplies.
- Any claim that the forest roles are ecologically accurate. The roles are names that help people read the registry. Ecological analogy is not evidence of anything.
- Any claim that the graph is "the truth". The graph is only as good as the evidence on its edges. (The input says "Hierarchy lies; graphs tell the truth"; this plan does not adopt that.)
- Real-time monitoring or remediation. The repo produces ledgers and proposals. It does not change any system.

## 2. Audit of the design input, before implementation

These are internal inconsistencies and untested claims found by reading the paste. Each one gets an ID. Each becomes either a schema decision (D-*) or a pre-registered check (PR-*) further down. None of them is a verdict on the design. They are the places where the paste does not yet say one consistent thing.

| ID | Location in input | Finding | Disposition |
|---|---|---|---|
| A1 | Section 1 says "a piece can have multiple roles"; the schema has `forest_role:` as one value | The schema contradicts the stated rule | D1: make `forest_role` and `layer` lists |
| A2 | First table: "Fungi & decomposers" = caches, CDNs, resolvers, GC, backups. Second table: fungi/decomposers = caches, plus a separate "Decomposers/recycling chain" = e-waste | "Decomposer" has two meanings; the schema enum has both `fungi` and `decomposer` | D2: split into `fungi` (cache/redistribute) and `decomposer` (retirement chain) |
| A3 | "Seed bank" includes caches; "fungi" also includes caches. Backups sit under both fungi and seed bank | Overlapping roles with no tie-break rule | Allowed under D1, but each role needs a written inclusion test (D3) |
| A4 | IXPs appear under both trunks and mycorrhizae; home routers under both roots and understory | Same as A3 | Same as A3 |
| A5 | First table has Sap, Weather & climate, Biodiversity; the schema enum has none of them. Genetic code and Wood are in the second table and the enum but not the first table | Role lists differ across the three sections | D4: one canonical vocabulary file; the tables are generated from it |
| A6 | Biodiversity = "protocol/service/provider diversity" | Describes a set of pieces, not a piece | D5: a computed metric over the graph, not a role |
| A7 | Weather & climate = traffic patterns, demand, policy | Outside conditions, not registry entities | D6: model as context records or edge annotations, not nodes |
| A8 | `recyclability` enum folds retire/revoke/withdraw/purge/archive/migrate/release into `logical_retire` and leaves out the data actions (retain/archive/delete/anonymize) | The enum loses distinctions Section 5 of the input makes | D7: three enums keyed by `entity_kind` (physical / logical / data), each a list |
| A9 | Lifecycle has no state for "found but not yet verified" or "unknown" | Legacy finds have nowhere to go before they are verified | D8: add `discovered_unverified` and `unknown` |
| A10 | Legacy `subtype:` is one value | A piece can be coppice and heart rot at once | D1 applies: make it a list |
| A11 | Snag is defined three ways: EOL but still depended on (legacy table); no redundancy (graph section); required and fragile (necessity mapping) | Three different detectors under one label | PR-3: implement all three, report how often they agree, then choose (D9) |
| A12 | Coppice: many config layers (legacy table); many undocumented edges (graph section); excess fan-out (analysis patterns) | Three detectors | PR-3 |
| A13 | Necrotic: orphaned/stale (legacy table); "dead dependents" (graph section); "no dependents and no traffic" (orphans) | "Dead dependents" and "no dependents" are different conditions | PR-3 |
| A14 | "No owner" is the sign for feral (graph section) and for ranger-less (legacy table). "Accidental" is called feral at the edge level | One signal, two labels; the label is used for both nodes and edges | D10: separate node labels from edge labels; one signal maps to one label |
| A15 | "Harmful" maps to both invasive species (sprawl) and heart rot (hidden decay) | The mapping is one-to-many and the meanings differ | D10 |
| A16 | The five necessity labels mix three axes: whether the piece is needed (required/optional/unused), whether the link is declared (accidental = undeclared), and risk (harmful) | Not mutually exclusive: a link can be required and accidental (needed but never declared) | D11: three separate edge fields: `necessity`, `declaration`, `risk` |
| A17 | The elimination tests define 2 of the 8 traffic × config × knowledge combinations | Six combinations have no rule, e.g. no traffic but declared (possibly a standby path) | PR-4: pre-register the full truth table |
| A18 | "Start with flow data ... gives you the real graph" | Flow export is usually sampled and covers a fixed time window. It misses rare edges: disaster-recovery failover, quarterly batch jobs, annual cert renewal | PR-1: measure the recall of rare edges on fixtures |
| A19 | Vestigial test: "no traffic 90d" | Fails for paths that run less often than every 90 days | PR-1 and PR-2 |
| A20 | Removal test: "Remove in staging → breaks" | Assumes staging matches production; legacy systems often have no staging | D12: each removal test records its staging-parity evidence, or "no staging" |
| A21 | Critical path = "longest/heaviest chain" | Longest path is undefined when there are cycles, which the input itself expects | Collapse cycles first (strongly connected components), then find the longest path; report cycles separately |
| A22 | Priority = blast_radius × exposure × exploitability × (1 + ownerless) | Seven factors are listed, four are used. No scales are given. A product makes any zero factor erase the score, so "unknown" must not be stored as 0 | PR-5: compare against other ranking methods; D13: decide how to represent unknowns |
| A23 | Example ledger: `payments-api → dns-primary`, predicate `resolves` | Direction is backwards: dns-primary resolves names for payments-api. There is no direction convention | D14: one direction rule per predicate, plus an inverse-name table |
| A24 | Example ledger: legacy-ldap-01 is marked "remove" on evidence of no traffic and no config reference | The input's own rule needs the knowledge test too; it is not recorded | Example kept as a fixture that the checker must flag |
| A25 | Certificate Transparency is listed as a way to find forgotten subdomains | It only covers publicly trusted certificates; private-CA certificates are not in it | Scope note in the adapter docs |
| A26 | "Legacy IP/ASN allocation" is listed as a red flag | This is a registry-policy status (e.g. ARIN legacy resources), not a technical fault | Report it as an informational flag, not a defect |

Note for later: the role names are English nouns for things that are mostly processes (routing, caching, decaying). If this registry ever connects to the Living-Intelligence-Database work, the noun-versus-process question is an open design issue. It is not settled here.

## 3. Segments (modules)

Each segment has a single owner directory, an interface, and its own tests. The segments are listed in the order they depend on each other.

| Seg | Name | Directory | Responsibility | Depends on |
|---|---|---|---|---|
| S0 | Governance and provenance | `docs/`, `CORRECTIONS/`, `PREREG/` | Source input, decision log, dated correction notes, preregistrations, outside-review intake | none |
| S1 | Vocabulary | `vocab/` | Canonical YAML for facets, roles, predicates (with direction and inverse), legacy subtypes, lifecycle states, recyclability enums. Each role has an inclusion test | S0 |
| S2 | Schema and validation | `schema/`, `registry/validate.py` | JSON Schema for node, edge, evidence and ledger records; a validator; generated documentation tables | S1 |
| S3 | Graph store | `registry/graph.py` | Load and save records (JSON Lines in git as the source of truth); an in-memory graph (networkx); enforce the rule that every edge carries evidence | S2 |
| S4 | Evidence model | `registry/evidence.py` | Evidence types (flow, dns, config, contract, interview, removal_test, ...), each with time window, sampling rate, collector and hash. Edges with no evidence get status `hypothesis` | S2 |
| S5 | Import adapters (passive, offline) | `adapters/` | Parsers for files the operator supplies: IPFIX/NetFlow CSV, DNS zone files and query logs, router config dumps, cloud inventory JSON, CMDB CSV, CT-log JSON, ticket exports | S3, S4 |
| S6 | Active discovery (gated) | `adapters/active/` (absent by default) | Present only after D15. Needs a signed scope file; refuses to run without one | S5, D15 |
| S7 | Legacy detection | `analysis/legacy.py` | Red-flag queries, legacy-subtype detectors (several variants for each label: A11–A13), EOL lookup against a supplied file | S3, S4 |
| S8 | Tree derivation | `analysis/trees.py` | Dependency, dependent and critical-path trees for each node; cycles collapsed first; output records which edges were dropped when the graph was turned into a tree | S3 |
| S9 | Necessity and gap analysis | `analysis/necessity.py` | Edge fields `necessity` / `declaration` / `risk`; the full elimination truth table; comparison of as-built, as-intended and as-required | S4, S8 |
| S10 | Prioritization | `analysis/priority.py` | Several pre-registered rankers (A22); unknowns kept separate from zero | S7, S9 |
| S11 | Lifecycle and decommission | `lifecycle/` | Rules for allowed state changes; decommission checklist generated per `entity_kind`; each checklist item needs evidence before it can be closed | S2, S4 |
| S12 | Ledger and reports | `reports/` | Per-node dependency ledger (the YAML in the input, with fields per D11); drift report; flag report | S7–S11 |
| S13 | Drift audit loop | `audit/` | Compares snapshots: labels that changed, edges whose evidence has expired, lifecycle states with no recent verification | S3, S12 |
| S14 | Fixtures and benchmarks | `fixtures/` | Synthetic forests with ground truth: rare required edges, cycles, standby paths, staging mismatch, the A23/A24 ledger examples | S2 |

Proposed layout:

```text
internet-forest-registry/
  README.md                 # scope, non-goals, what results do NOT establish
  CITATION.cff
  docs/source/2026-11-30_design-input.md   # verbatim + sha256
  docs/decisions/D01..Dnn.md               # one file per decision, status: open|decided
  CORRECTIONS/                              # dated notes beside claims, never overwrites
  PREREG/PR-1..PR-n.md                      # filed before the code they test runs
  REVIEWS/                                  # outside AI or human reviews, verbatim + provenance
  vocab/*.yaml
  schema/*.schema.json
  registry/  adapters/  analysis/  lifecycle/  reports/  audit/
  fixtures/forest_small/ forest_rare_edges/ forest_cycles/ ...
  tests/
  .github/workflows/ci.yml
```

## 4. Implementation stages

Each stage lists what must be true before it starts (entry), what it produces (deliverables), and what must be true for it to count as done (exit). "Done" means the exit tests pass in CI. A stage being implemented is not the same as its results being validated; the stage report states both separately.

### Stage 0: Repo foundation and provenance
- Entry: repo name chosen and public/private visibility decided (D0).
- Deliverables: the source input committed verbatim with its hash; the README scope section; the audit table (Section 2) as `docs/audit/2026-11-30_input-audit.md`; open decisions D0–D15 as stub files; CI running lint, schema validation and tests.
- Exit: CI passes. The hash check fails if the source input is changed. Every row in the audit table points to a D-* or PR-* file.

### Stage 1: Vocabulary and schema
- Entry: D1, D2, D4, D7, D8, D10, D11 and D14 decided.
- Deliverables: `vocab/*.yaml`; JSON Schemas; validator; Markdown tables generated from the vocabulary.
- Exit tests:
  - T1.1: every role, predicate and enum value appears in exactly one vocabulary file. The generated tables match what is committed.
  - T1.2: every predicate has a direction and an inverse. The A23 example fails validation with a clear message.
  - T1.3: a node with several roles, several layers and several legacy subtypes validates (A1, A10).
  - T1.4: recyclability values are checked against `entity_kind` (A8).

### Stage 2: Graph store, evidence, fixtures
- Entry: Stage 1 exit passed.
- Deliverables: S3, S4 and S14. At least five fixtures, each with a ground-truth file that is never shown to the analyzers.
- Exit tests:
  - T2.1: loading and saving a record gives back the same bytes.
  - T2.2: an edge with no evidence loads as `hypothesis` and never reaches the `confirmed` state.
  - T2.3: every piece of evidence carries its time window and sampling rate, or says explicitly that they are unknown.

### Stage 3: Passive import adapters
- Entry: Stage 2 exit passed; sample files available (synthetic, or real with permission).
- Deliverables: S5 adapters, each with a parser test on a sample file and a documented coverage limit (A25 for CT logs; A18 for flow data).
- Exit tests:
  - T3.1: each adapter is deterministic: the same file gives the same records.
  - T3.2: every imported edge points back to its source file, line or record, and hash.

### Stage 4: Trees and legacy detection
- Entry: Stage 3 exit passed. PR-1 and PR-3 filed.
- Deliverables: S7 and S8.
- Exit tests:
  - T4.1: graphs with cycles collapse to a DAG; cycles are reported; the critical path is well defined (A21).
  - T4.2: the tree output lists the shared dependencies that tree conversion dropped.
  - T4.3: each legacy-label variant runs on every fixture. Results are reported against ground truth under PR-3, with no single variant chosen yet.

### Stage 5: Necessity, gaps, ledger
- Entry: Stage 4 exit passed. PR-2 and PR-4 filed. D11 and D12 decided.
- Deliverables: S9 and S12.
- Exit tests:
  - T5.1: all 8 combinations of the elimination test map to a defined outcome (A17).
  - T5.2: the A24 example (legacy-ldap-01) is flagged as "knowledge test missing".
  - T5.3: the ledger marks each decision as `proposed`. Nothing in the repo can move it to `approved`; that takes a human-signed record.

### Stage 6: Prioritization
- Entry: PR-5 filed; D13 decided.
- Deliverables: S10 with at least three rankers: the input's product formula, a weighted sum, and a lexicographic order (blast radius first).
- Exit: rank agreement between rankers (e.g. Kendall's tau) reported on fixtures; how unknowns behave is tested (A22).

### Stage 7: Lifecycle, decommission, drift loop
- Entry: Stage 5 exit passed.
- Deliverables: S11 and S13.
- Exit tests:
  - T7.1: a disallowed state change (e.g. `disposed` → `active`) is rejected.
  - T7.2: a decommission checklist cannot close while any item lacks evidence.
  - T7.3: the drift report finds the changes seeded between two fixture snapshots.

### Stage 8 (gated): Real data and active discovery
- Entry: D15 decided, with a written scope and authorization. Data-handling rules written (what is stored, where, and for how long).
- Not started without that. If it never happens, the repo stays a method and fixture library, and the README says so.

## 5. Audit plan

### 5.1 Pre-registrations (filed in `PREREG/` before the tested code runs)

| ID | Question | Method | Acceptance criterion (fixed before running) | Covers |
|---|---|---|---|---|
| PR-1 | Does flow-based discovery recover rare required edges? | Fixtures where edges fire at known periods (daily, monthly, quarterly, yearly, failover only). Simulate flow capture at sampling rates of 1:1, 1:100 and 1:1000 over windows of 7, 30 and 90 days | Report recall for each (period, rate, window) combination. The claim that flow data gives "the real graph" counts as supported only where recall is at least 0.95 | A18 |
| PR-2 | How often does the 90-day no-traffic vestigial rule misclassify required edges? | The same fixtures; count required edges labeled vestigial | False-vestigial rate reported. If above 0 on any required edge, the rule cannot recommend removal on its own | A19 |
| PR-3 | Do the competing detectors for snag, coppice and necrotic agree? | Run every variant on every fixture | Report pairwise agreement (e.g. Jaccard) and accuracy against ground truth. Pick a label definition only after the report, with the choice recorded in D9 | A11–A13 |
| PR-4 | Is the elimination truth table complete and consistent with ground truth? | All 8 combinations of traffic × config × knowledge on fixtures | Each combination maps to one outcome; accuracy reported for each combination | A17 |
| PR-5 | How much do rankings depend on the choice of formula? | Three or more rankers; unknowns kept as unknowns | Report Kendall's tau between rankers and the top-10 overlap. If tau is below 0.6, the README must say the ranking depends on the formula | A22 |
| PR-6 | Is the role vocabulary usable consistently? | Two or more independent labelers (human or AI, recorded as such) each assign roles to the same 50 fixture pieces | Report agreement (Cohen's or Fleiss' kappa) per role. Roles with kappa below 0.4 get revised inclusion tests | A3–A5 |

Each pre-registration file records: hypothesis, fixture, metric, threshold, what a pass does not establish, and the commit hash at filing time. Results go in a separate dated file. Pre-registrations are never edited after filing; changes are added as dated amendments.

### 5.2 Audits for each stage
- Implementation audit: do the exit tests pass in CI? (Records that the code was built, not that it is valid.)
- Validation audit: do the pre-registered checks for this stage meet their criteria? Recorded as pass, fail, or inconclusive, with the numbers.
- Claim-to-code audit: every sentence in the README that claims a behavior links to a test that checks it. Claims with no test get flagged in CI.
- Scope statement: each stage report ends with "what this does not establish".

### 5.3 Ongoing integrity checks (in CI)
- Hash check on the source input and on filed pre-registrations.
- Schema validation of every registry record.
- Evidence expiry: edges whose newest evidence is older than a set limit are reported (the limit itself is an open decision).
- Vocabulary drift: committed tables must match tables generated from `vocab/`.

### 5.4 Outside reviews and corrections
- Outside reviews (from other AI systems or people) are committed verbatim to `REVIEWS/` with reviewer, date, model or version if known, and the commit they reviewed. Each claim in a review is checked against the repo. Misreads and corrections are written as separate dated, attributed notes. The review itself is never edited.
- Corrections to any claim in the repo go in `CORRECTIONS/YYYY-MM-DD_<topic>.md` beside the original, which stays as it was.

## 6. Open decisions (not decided in this plan)

| ID | Decision | Options seen so far |
|---|---|---|
| D0 | Repo name and visibility | `internet-forest-registry` (placeholder); private by default |
| D1 | Multi-valued roles, layers and legacy subtypes | List types (recommended by A1) |
| D2 | Fungi vs decomposer | Split (A2) or merge with a sub-role |
| D3 | Inclusion test per role | Written per role in `vocab/` |
| D4 | Canonical vocabulary source | One YAML that generates all tables |
| D5 | Biodiversity | Graph metric (which diversity index is still open) |
| D6 | Weather and climate | Context records or edge annotations |
| D7 | Recyclability enums | Split by entity kind |
| D8 | Lifecycle states to add | `discovered_unverified`, `unknown` |
| D9 | Final definitions of snag, coppice and necrotic | After PR-3 |
| D10 | Node labels vs edge labels | Separate namespaces |
| D11 | Edge necessity, declaration and risk | Three fields vs the input's single five-value label |
| D12 | Staging-parity evidence for removal tests | Required field vs optional |
| D13 | Representing unknowns in priority scores | Null with an interval, vs a default |
| D14 | Predicate direction convention | Subject depends on object, etc.; inverse table |
| D15 | Whether active discovery ever enters the repo | Never / scope-gated module / separate repo |
| D16 | Graph storage beyond JSON Lines | Stay with JSONL + networkx, or add RDF/property-graph export later |
| D17 | Relation to Living-Intelligence-Database and Thermodynamic Accountability Framework | None, cross-reference only, or shared schema |

## 7. What this plan does not establish

- It does not show that the forest roles help people understand or operate networks better than plain engineering labels would. PR-6 measures only whether the roles are applied consistently, not whether they are useful.
- It does not validate the input's priority formula, legacy definitions, or necessity tests. It sets up the checks that would.
- It does not cover any real network. Until Stage 8, every result applies only to synthetic fixtures.
