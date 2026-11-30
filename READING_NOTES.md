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
