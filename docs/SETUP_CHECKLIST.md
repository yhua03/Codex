# Setup Checklist — things only you can do

Everything in this list requires your credentials or authority. The code is
ready to consume each item as soon as it exists. Items are ordered by when the
project needs them.

## 1. Anthropic API key (needed for Phase 2 — real extraction)

- [ ] Create an account / org at https://platform.claude.com
- [ ] Create an API key, set it locally: `export ANTHROPIC_API_KEY=sk-ant-...`
- [ ] Decide a monthly budget cap in the console (extraction at PoC scale is
      cheap — expect single-digit dollars per full run over a few hundred docs)

## 2. Legal / IT sign-off on data access scope (start now — longest lead time)

- [ ] Write down the exact scope for the Full-Life PoC: which SharePoint
      site(s), which mailboxes or distribution lists
- [ ] Get sign-off from whoever owns legal/compliance at Gordian and at
      Full-Life (employee privacy, MNPI handling, confidentiality)
- [ ] Decide where extracted data may live (Azure region/tenant requirements)

## 3. Azure subscription + AD app registration (needed for Phase 1 — real SharePoint)

- [ ] Azure subscription with billing set up
- [ ] App registration in the Microsoft 365 tenant that hosts Full-Life's data:
  - [ ] Application permissions: `Sites.Selected` (then grant the specific
        site(s) via the SharePoint admin API) — avoid `Sites.Read.All`
  - [ ] If ingesting mail: `Mail.Read` restricted with an
        [application access policy](https://learn.microsoft.com/en-us/graph/auth-limit-mailbox-access)
        to the designated mailboxes only
  - [ ] Admin consent granted by a tenant admin
- [ ] Client secret or certificate stored in Azure Key Vault (never in the repo)

## 4. Delivery (needed for Phase 3 — scheduled digests)

- [ ] A service mailbox (e.g. portfolio-brain@gordian.vc) the system sends from,
      or an Azure Communication Services email resource
- [ ] The CEO's preferred cadence and delivery time (e.g. Monday 06:00 local)

## What you do NOT need yet

- Real SharePoint access — the pipeline currently runs on sample data.
- A database — runs write files; a store comes with the dashboard phase.
- A domain, SSL, or any deployed infrastructure.
