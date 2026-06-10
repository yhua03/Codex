"""Core data model: companies, programs, milestones, and their sources.

This schema is the contract between every layer of the system — connectors
produce SourceDocuments, extractors produce ExtractionResults, and the digest
builder consumes Milestones. Changing it is a cross-cutting decision.
"""

from __future__ import annotations

from datetime import date, datetime
from enum import Enum

from pydantic import BaseModel, Field


class MilestoneCategory(str, Enum):
    CLINICAL = "clinical"
    REGULATORY = "regulatory"
    DATA_READOUT = "data_readout"
    MANUFACTURING = "manufacturing"
    CORPORATE = "corporate"
    MEETING = "meeting"
    OTHER = "other"


class MilestoneStatus(str, Enum):
    ON_TRACK = "on_track"
    AT_RISK = "at_risk"
    DELAYED = "delayed"
    COMPLETED = "completed"
    UNKNOWN = "unknown"


class Confidence(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class SourceRef(BaseModel):
    """Where a milestone claim came from. Every digest line shows this."""

    document_id: str
    document_name: str
    last_modified: datetime | None = None
    excerpt: str | None = Field(
        default=None,
        description="Short verbatim quote from the source supporting the milestone.",
    )


class Milestone(BaseModel):
    title: str = Field(description="Short, specific milestone name.")
    program: str | None = Field(
        default=None,
        description="Program/asset code this belongs to (e.g. 'FL-101'), or null for corporate items.",
    )
    category: MilestoneCategory
    status: MilestoneStatus
    target_date: date | None = Field(
        default=None, description="Expected/target date, if stated in the source."
    )
    completed_date: date | None = None
    summary: str = Field(description="One or two sentences of current state.")
    confidence: Confidence = Field(
        description="How directly the source supports this milestone. 'low' means inferred."
    )
    source: SourceRef | None = None

    def dedupe_key(self) -> tuple[str, str]:
        return ((self.program or "").lower(), self.title.strip().lower())


class SourceDocument(BaseModel):
    """A document pulled from a connector, ready for extraction."""

    id: str
    name: str
    path: str
    doc_type: str = "text"
    last_modified: datetime | None = None
    content: str


class ExtractionResult(BaseModel):
    """What an extractor returns for a single document."""

    document_id: str
    milestones: list[Milestone] = Field(default_factory=list)
    notes: str | None = Field(
        default=None,
        description="Extractor caveats, e.g. ambiguous dates or conflicting statements.",
    )


class Company(BaseModel):
    id: str
    name: str
