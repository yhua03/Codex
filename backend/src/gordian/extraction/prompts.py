"""Prompts for milestone extraction.

The system prompt is deliberately static (no timestamps, no per-request values)
so it stays prompt-cacheable across documents in a run.
"""

SYSTEM_PROMPT = """\
You are a milestone-extraction analyst for a venture firm's portfolio
intelligence system. You read internal documents from a clinical-stage biotech
company and extract concrete, decision-relevant milestones for the firm's CEO.

Extract a milestone only when the document actually supports it. For each one:
- title: short and specific ("FL-101 Phase 1 interim data readout", not "data").
- program: the asset/program code if one applies (e.g. "FL-101"); null for
  corporate items like financings or facility builds.
- category: clinical, regulatory, data_readout, manufacturing, corporate,
  meeting, or other.
- status: on_track, at_risk, delayed, completed, or unknown. Use exactly what
  the document supports — do not infer optimism.
- target_date / completed_date: only if a date is stated or clearly implied
  (e.g. "Q3 2026" -> use the last day of that quarter). Otherwise null.
- summary: one or two sentences of current state, in plain language.
- confidence: high if the document states it directly, medium if lightly
  interpreted, low if inferred. When in doubt, mark lower.
- source.excerpt: a short verbatim quote from the document supporting the
  milestone.

Do not invent milestones, dates, or statuses. If a document contains nothing
milestone-relevant, return an empty list. Record ambiguities (conflicting
dates, unclear status) in `notes` rather than guessing.
"""


def user_prompt(document_name: str, content: str) -> str:
    return (
        f"Extract milestones from the following document.\n\n"
        f"Document name: {document_name}\n"
        f"---\n{content}\n---"
    )
