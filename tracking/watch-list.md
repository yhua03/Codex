# Watch List — findings not meaningful today, possibly useful later

This is the **living record** of genomic findings that currently carry **no
clear clinical meaning** but could become useful as science and databases
evolve. Genomic interpretation is not static: a variant called "uncertain" today
may be reclassified as benign or pathogenic within a few years, and new
gene–disease and gene–drug associations are published constantly.

> **Status: empty — awaiting data.** The rows below are illustrative examples
> (clearly marked) showing the intended format. They are **not** real findings.
>
> _Not medical advice. See disclaimers in the [README](../README.md)._

## What belongs here

- **Variants of Uncertain Significance (VUS)** — the most important category.
- **Conflicting-classification variants** (ClinVar shows disagreement).
- **Low-penetrance / small-effect risk alleles** that aren't individually
  actionable.
- **Findings in genes with emerging but immature evidence** (gene–disease link
  not yet established).
- **Pharmacogenomic variants for drugs you don't currently take** — irrelevant
  now, potentially important if prescribed later.
- **Anything filtered out of the main report for low confidence** that's worth a
  second look after reprocessing or database updates.

## How to maintain it

1. Each finding gets a **revisit date** (suggest every 12 months, or sooner for
   anything borderline).
2. On revisit, re-query the variant against updated **ClinVar / gnomAD /
   PharmGKB / OMIM** and record any classification change in the history notes.
3. When a finding becomes clinically meaningful, **promote it** to
   [`../reports/insights-summary.md`](../reports/insights-summary.md) and mark
   its status here as `Promoted`.
4. Keep the machine-readable [`watch-list.csv`](watch-list.csv) in sync.

## Suggested re-check resources (free)

- **ClinVar** — variant clinical classifications and change history
- **gnomAD** — population allele frequencies (rarity is a clue)
- **PharmGKB / CPIC** — pharmacogenomic guidelines
- **OMIM** — gene–disease relationships
- **ClinGen** — curated gene/variant evidence and validity

---

## Tracked findings

> Legend — **Status:** `Watch` (monitoring), `Promoted` (moved to summary),
> `Resolved-benign` (reclassified, no concern), `Archived` (no longer relevant).

| # | Gene | Variant (HGVS / rsID) | Genotype | Build | Current classification | Why it's parked here | Added | Revisit by | Status | History / notes |
|---|------|----------------------|----------|-------|------------------------|----------------------|-------|------------|--------|-----------------|
| _ex_ | _BRCA2_ | _c.____ / rs____ (EXAMPLE)_ | _het_ | _GRCh38_ | _VUS_ | _Uncertain significance; insufficient evidence to act_ | _YYYY-MM-DD_ | _YYYY-MM-DD_ | _Watch_ | _Example row — not a real finding. Replace once data is added._ |
| _ex_ | _CYP2C19_ | _\*17 (EXAMPLE)_ | _het_ | _GRCh38_ | _PGx, no current Rx_ | _Rapid metabolizer; only matters if a relevant drug is prescribed_ | _YYYY-MM-DD_ | _on Rx change_ | _Watch_ | _Example row — not a real finding._ |

_(Delete the example rows when real findings are entered.)_
