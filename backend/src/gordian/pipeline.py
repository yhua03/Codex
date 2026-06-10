"""Orchestration: ingest -> extract -> aggregate -> digest."""

from __future__ import annotations

import logging

from gordian.connectors.base import Connector
from gordian.digest.builder import Digest, build_digest
from gordian.extraction.extractor import Extractor
from gordian.models import Company, Milestone

log = logging.getLogger(__name__)


def run(company: Company, connector: Connector, extractor: Extractor) -> Digest:
    milestones: list[Milestone] = []
    notes: list[str] = []
    doc_count = 0

    for doc in connector.documents():
        doc_count += 1
        result = extractor.extract(doc)
        log.info("extracted %d milestone(s) from %s", len(result.milestones), doc.id)
        milestones.extend(result.milestones)
        if result.notes:
            notes.append(f"{doc.name}: {result.notes}")

    log.info(
        "processed %d document(s), %d milestone(s) before dedupe",
        doc_count,
        len(milestones),
    )
    return build_digest(company, milestones, notes=notes)
