# Personal Whole Genome Sequencing (WGS) Workspace

This repository is a private workspace for organizing, interpreting, and
**longitudinally tracking** insights from a personal whole genome sequencing
(WGS) result.

It is built around two goals:

1. **Summarize what is actionable or meaningful *today*** — see
   [`reports/insights-summary.md`](reports/insights-summary.md).
2. **Keep a living record of findings that are *not* meaningful today but may
   become useful in the future** — see
   [`tracking/watch-list.md`](tracking/watch-list.md). This is the heart of the
   workspace: genomic interpretation changes constantly, and a variant labeled
   "uncertain significance" now may be reclassified as benign or pathogenic in a
   few years.

> ⚠️ **Status: no genomic data has been added yet.**
> The report and data files are not present in this repository. Once you add
> them (see [`docs/how-to-add-data.md`](docs/how-to-add-data.md)), the summary
> and tracker can be populated.

---

## ⚠️ Important disclaimers

- **This is not medical advice.** Nothing here is a clinical diagnosis or a
  substitute for a qualified clinician or board-certified genetic counselor.
- **Confirm before acting.** Direct-to-consumer and research-grade variant calls
  can have false positives. Any clinically significant finding should be
  **confirmed in a CLIA/CAP-certified (or equivalent) laboratory** before it
  informs a medical decision.
- **See a genetic counselor** for anything actionable (e.g., a pathogenic
  variant in a cancer-predisposition gene, a pharmacogenomic flag, or carrier
  status relevant to family planning).
- **Risk ≠ destiny.** Most common-variant risk scores are probabilistic and
  modest; lifestyle and environment usually matter more.

## 🔒 Privacy & security

Genomic data is among the most sensitive personal data that exists — it is
identifying, immutable, and partly shared with blood relatives.

- **Raw genomic data (VCF/BAM/CRAM/FASTQ) should NOT be committed to git.**
  These files are large and irreversibly sensitive. The [`.gitignore`](.gitignore)
  in this repo is configured to exclude them. Store them encrypted, off-repo.
- Keep this repository **private**.
- Prefer committing only **derived, de-identified notes** (e.g., "gene X carries
  a VUS") rather than raw coordinates and genotypes when reasonable.

---

## Repository layout

```
.
├── README.md                     # You are here
├── .gitignore                    # Blocks raw genomic data from being committed
├── data/                         # (gitignored) Drop raw WGS files here locally
│   └── README.md                 # What to put here
├── docs/
│   └── how-to-add-data.md        # What to provide and how to share it safely
├── reports/
│   └── insights-summary.md       # The "what matters now" report (template)
└── tracking/
    ├── watch-list.md             # Living tracker of not-yet-meaningful findings
    └── watch-list.csv            # Machine-readable companion to the tracker
```

## How to use this workspace

1. Add your data following [`docs/how-to-add-data.md`](docs/how-to-add-data.md).
2. Ask for the insights summary to be generated into
   [`reports/insights-summary.md`](reports/insights-summary.md).
3. Findings with no current clinical meaning get logged in
   [`tracking/watch-list.md`](tracking/watch-list.md) with a **revisit date** so
   they can be re-checked against updated databases later.
