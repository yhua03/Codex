# How to add your WGS data

To generate the insights summary and populate the watch list, provide **one or
more** of the following. More is better, but even just the lab's PDF report is
enough to get started.

## Best inputs (in rough order of usefulness)

1. **Annotated VCF** (`.vcf` / `.vcf.gz`) — the single most useful file. Ideally
   annotated with a tool like VEP, SnpEff, or ANNOVAR, and/or cross-referenced
   against ClinVar. Include the `.tbi` index if you have it.
2. **The lab's clinical report (PDF)** — if your sequencing came with a
   human-readable report, this is the fastest path to a meaningful summary.
3. **Direct-to-consumer raw data** (23andMe / AncestryDNA / Nebula / Dante
   `.txt` or `.vcf`) — usable, though genotyping arrays cover far fewer positions
   than true WGS.
4. **Pharmacogenomic (PGx) report** — if provided separately (e.g. CYP2D6,
   CYP2C19, DPYD, TPMT, SLCO1B1 star alleles).
5. **Polygenic risk scores (PRS)**, if your provider supplied them.

## Where to put them

- Drop files into [`../data/`](../data/) (gitignored, local-only), **or**
- Paste the relevant excerpt directly into the conversation (gene, rsID /
  HGVS notation, genotype, and any classification the lab assigned).

## Metadata that improves interpretation

If known, note:

- **Reference genome build** (GRCh37/hg19 vs GRCh38/hg38) — coordinates differ
  between builds, so this matters.
- **Sequencing platform & depth** (e.g. Illumina 30x).
- **Ancestry** — many risk estimates are ancestry-dependent.
- **Sex** — relevant for X/Y interpretation.
- **Relevant family history** — sharpens interpretation of hereditary findings.

## Privacy reminder

Raw genomic files are blocked from git by [`../.gitignore`](../.gitignore).
Keep this repository private and store an encrypted backup of raw data off-repo.
