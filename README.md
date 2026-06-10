# Gordian Portfolio Brain

An executive intelligence system for Gordian Ventures: it ingests portfolio-company
documents (SharePoint, email — starting with local sample data), extracts
milestone-relevant signals with Claude, and produces scheduled per-company briefing
digests for the CEO. A dashboard layer comes after the digest engine is proven.

**Current scope (v0):** one portfolio company — Full-Life Technology — running
against synthetic sample data with the real pipeline. The SharePoint/Graph
connector and Claude extractor are swappable drop-ins behind interfaces, so moving
to real data requires no rework of the pipeline.

## Quick start

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Run the full pipeline against the synthetic Full-Life sample data
# (mock extractor — no API key needed)
gordian run --company full-life --source ../sample_data/full_life \
    --extractor mock --out ../out

# With a real Anthropic API key (uses Claude for extraction)
export ANTHROPIC_API_KEY=sk-ant-...
gordian run --company full-life --source ../sample_data/full_life \
    --extractor claude --out ../out

# Tests
pytest
```

The run produces `out/digest_full-life_<date>.html` (the email-ready brief) and a
matching `.md` file.

## Layout

```
backend/src/gordian/
  models.py          # Milestone data model (Pydantic) — the core schema
  connectors/        # Document sources: local files now, SharePoint/Graph later
  extraction/        # Claude-powered milestone extraction (+ mock for offline dev)
  digest/            # Digest assembly + HTML/Markdown rendering
  pipeline.py        # Orchestration: ingest -> extract -> dedupe -> digest
  cli.py             # `gordian` command-line entry point
sample_data/full_life/   # SYNTHETIC sample documents (clearly marked, not real data)
docs/ARCHITECTURE.md     # System design, phases, and the road to Azure
docs/SETUP_CHECKLIST.md  # Everything you (not Claude) must set up: Azure, Graph, keys
```

## Principles

1. **Show sources, flag staleness.** Every milestone in a digest carries its source
   document and last-modified date. An executive brain that is confidently wrong
   once gets turned off forever.
2. **Digest before dashboard.** Ship value to the CEO's inbox first; build the
   visualization layer on a validated data model.
3. **Scoped access.** When real SharePoint is wired up, access is granted per-site /
   per-mailbox via an Azure AD app registration — never blanket tenant-wide reads.
