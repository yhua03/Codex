# Architecture — Gordian Portfolio Brain

## What this system is

A pipeline that turns portfolio-company documents into a trustworthy executive
brief, on a schedule. Three stages, each behind an interface:

```
 ┌─────────────┐     ┌──────────────┐     ┌──────────────┐     ┌─────────────┐
 │  Connectors  │ --> │  Extraction   │ --> │  Aggregation  │ --> │   Delivery   │
 │ (documents)  │     │ (Claude API)  │     │ (dedupe/sort) │     │ (digest/...)│
 └─────────────┘     └──────────────┘     └──────────────┘     └─────────────┘
  LocalFiles  now      ClaudeExtractor      build_digest()       HTML + MD now
  SharePoint  next     (structured          staleness flags      email next
  Mail (Graph) later    outputs)            source refs          dashboard later
```

### Connectors (`gordian/connectors/`)
Anything that yields `SourceDocument`s. `LocalFilesConnector` covers sample data
and manual export dumps. `SharePointConnector` is a documented stub: it will use
Microsoft Graph (MSAL client-credentials, delta queries for incremental sync)
once Azure AD access is granted — see `docs/SETUP_CHECKLIST.md`.

### Extraction (`gordian/extraction/`)
One Claude call per document (`claude-opus-4-8`, structured outputs via
`messages.parse`, adaptive thinking, static cached system prompt). Output is a
list of `Milestone`s, each with category, status, dates, a confidence rating,
and a verbatim supporting excerpt. The model is explicitly instructed not to
infer optimism and to record ambiguity in `notes` rather than guess.

`MockExtractor` replays fixture extractions so the pipeline runs end-to-end
without an API key. It exists for development and tests only.

### Aggregation (`gordian/digest/builder.py`)
Dedupes claims (freshest source wins per program+title), buckets into
*needs attention / upcoming / recently completed / by program*, and flags any
milestone whose source document is older than 21 days. The staleness flag is a
core trust feature, not cosmetic: the brief must never present old information
as current.

### Delivery
HTML (email-ready) and Markdown today, written by the CLI. Next steps in order:
1. Email delivery (Graph `sendMail` from a service mailbox, or ACS Email).
2. Scheduling (Azure Functions timer trigger calling the pipeline).
3. Dashboard (FastAPI + React) reading the same milestone store.

## Trust design rules

1. Every digest line carries its source document and date.
2. Stale sources are visibly flagged.
3. Extraction confidence is recorded per milestone (`high/medium/low`).
4. Ambiguity goes into `notes` shown at the bottom of the brief — never
   silently resolved.

## Road to production (Azure)

| Piece | Azure service | Status |
|---|---|---|
| Pipeline runtime | Functions (timer trigger) or Container Apps job | not started |
| Document access | Microsoft Graph (Sites.Selected, scoped Mail.Read) | blocked on AD setup |
| Secrets | Key Vault (Anthropic key, Graph client secret) | not started |
| Milestone store | Start: blob/JSON per run. Later: Postgres (Azure Database) | local files now |
| Email out | Graph sendMail or Azure Communication Services | not started |
| Dashboard | Static Web Apps (React) + Functions API | phase 4 |

Multi-company support is a config concern, not an architecture change: each
company gets its own connector scope (site IDs, mailboxes) and the pipeline runs
per company. `cli.py`'s `COMPANIES` map becomes a config file when company #2
arrives.
