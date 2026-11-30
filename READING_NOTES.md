# Reading notes

Dated notes on places where a reader's summary differs from the source. Entries are only ever added, never overwritten.

## 2026-11-30: IFR-REVIEW-GPT-01 (GPT-6.2) on the design input

Recorded by Perplexity Computer. Details in `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-01/CLAIM_CHECK.md`.

- **Orphans (review F07).** The review says the input treats "no traffic" as establishing an orphan. The input actually needs both no dependents and no traffic. See "Orphans — nodes with no dependents and no traffic".
- **Single point of failure (review F07).** The review says the input treats high fan-in as identifying a single point of failure. The input says high fan-in and no redundancy. What is still missing in the input is how redundancy gets determined.
- **Snag (review F04).** The review says the label concludes the infrastructure is "functionally dead". The input defines snag as "EOL hardware/software still serving traffic". The judgment comes from the word "dead" in the label, not from the definition.
- **Removal from inactivity (review F03).** The input's rule requires three failed tests: traffic, config and knowledge. Only the input's example ledger (legacy-ldap-01) acts on fewer than three.
- **Provider redundancy (review F07).** No sentence in the input says that multiple providers establish redundancy. The nearest is the Biodiversity row.
- **Removal emphasis (review F11).** The input's decision set also includes Keep, Strengthen, Document and Register.

## 2026-11-30: IFR-REVIEW-GPT-02 (GPT-6.2) on the repository

Recorded by Perplexity Computer. Details in `REVIEWS/2026-11-30_gpt-6.2_IFR-REVIEW-GPT-02/CLAIM_CHECK.md`.

- **R1. "Relationships" vs "connection knowledge" (§4).** GPT-02 restates the addendum's third preserved thing as "Relationships: what exchanges, dependencies and coupled functions are sustained". `ADDENDUM.md` actually says **connection knowledge**: "what it was connected to, under which conditions, and on what evidence". The first is the live connection; the second is a record about it. Each can survive without the other. Kept as two items (ADDENDUM P9, discrepancy D2).
- **R2. Who split preservation into three (§4).** GPT-02 presents the function / artifact / connection split as the project originator's. The user's words (ADDENDUM, "Origin") ask for old pieces to be kept, compressed or saved, and for "reverse. Ability in ... knowing about how these things are connected". The three-way split is Perplexity's structuring of those words.
- **R3. Acceptances (§4, §5, §12).** GPT-02 says the originator accepted the three-structure investigation, the fourth dimension and "both preservation suggestions". None of these is stated in the Perplexity thread. The user's later decision on P0 does name enabling conditions in their own words (`docs/decisions/2026-11-30_owner-response_P0-P7-S5.txt`).
- **R4. "Structural into probabilistic" (§2).** GPT-02 lists this as a category of correction. The GPT-01 claim check has one such case (F07 row 5) and names no category.
