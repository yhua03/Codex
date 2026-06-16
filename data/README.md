# data/ — local-only genomic data

**Files placed in this directory are gitignored and will not be committed.**
That is intentional: raw genomic data is large and irreversibly sensitive.

Place your raw/processed WGS files here locally so tooling can find them, e.g.:

- `sample.vcf.gz` (+ `sample.vcf.gz.tbi` index) — annotated variant calls
- `sample.bam` / `sample.cram` (+ index) — alignments, if available
- The lab's **PDF clinical report**, if you received one
- Any direct-to-consumer raw export (e.g. 23andMe / AncestryDNA `.txt`)

If you want a finding interpreted, you can either keep the files here and point
to them, or paste the relevant excerpt (gene, variant, genotype, classification)
directly into the conversation.

Recommended: keep an **encrypted** archive of these files somewhere durable —
this `data/` folder lives only in the ephemeral working environment.
