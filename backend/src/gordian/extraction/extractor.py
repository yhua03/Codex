"""Milestone extractors.

ClaudeExtractor is the production path: one structured-output call per document
via the Anthropic SDK. MockExtractor replays fixture extractions from a JSON
file so the full pipeline runs (and is testable) without an API key — it is a
stand-in for development against sample data, nothing more.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Protocol

from pydantic import BaseModel, Field

from gordian.extraction import prompts
from gordian.models import ExtractionResult, Milestone, SourceDocument, SourceRef

MODEL = "claude-opus-4-8"


class Extractor(Protocol):
    def extract(self, doc: SourceDocument) -> ExtractionResult: ...


class _ExtractedMilestones(BaseModel):
    """Schema Claude fills in. SourceRef is attached by us afterwards, since the
    model shouldn't be asked to restate document metadata we already know —
    except the supporting excerpt, which only it can choose."""

    milestones: list[Milestone] = Field(default_factory=list)
    notes: str | None = None


class ClaudeExtractor:
    def __init__(self, client=None, model: str = MODEL):
        if client is None:
            import anthropic

            client = anthropic.Anthropic()
        self.client = client
        self.model = model

    def extract(self, doc: SourceDocument) -> ExtractionResult:
        response = self.client.messages.parse(
            model=self.model,
            max_tokens=16000,
            thinking={"type": "adaptive"},
            system=[
                {
                    "type": "text",
                    "text": prompts.SYSTEM_PROMPT,
                    "cache_control": {"type": "ephemeral"},
                }
            ],
            messages=[
                {
                    "role": "user",
                    "content": prompts.user_prompt(doc.name, doc.content),
                }
            ],
            output_format=_ExtractedMilestones,
        )
        extracted: _ExtractedMilestones = response.parsed_output
        for m in extracted.milestones:
            excerpt = m.source.excerpt if m.source else None
            m.source = SourceRef(
                document_id=doc.id,
                document_name=doc.name,
                last_modified=doc.last_modified,
                excerpt=excerpt,
            )
        return ExtractionResult(
            document_id=doc.id,
            milestones=extracted.milestones,
            notes=extracted.notes,
        )


class MockExtractor:
    """Replays extractions from `_mock_extractions.json` next to the source data.

    The fixture maps document id -> {"milestones": [...], "notes": ...} using the
    same schema as the real extractor's output.
    """

    FIXTURE_NAME = "_mock_extractions.json"

    def __init__(self, source_root: str | Path):
        fixture = Path(source_root) / self.FIXTURE_NAME
        if not fixture.is_file():
            raise FileNotFoundError(
                f"Mock fixture not found: {fixture}. The mock extractor only works "
                "against sample data that ships fixture extractions."
            )
        self._by_doc: dict = json.loads(fixture.read_text(encoding="utf-8"))

    def extract(self, doc: SourceDocument) -> ExtractionResult:
        entry = self._by_doc.get(doc.id, {})
        milestones = [Milestone.model_validate(m) for m in entry.get("milestones", [])]
        for m in milestones:
            excerpt = m.source.excerpt if m.source else None
            m.source = SourceRef(
                document_id=doc.id,
                document_name=doc.name,
                last_modified=doc.last_modified,
                excerpt=excerpt,
            )
        return ExtractionResult(
            document_id=doc.id, milestones=milestones, notes=entry.get("notes")
        )
