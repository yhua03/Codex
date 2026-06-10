"""End-to-end pipeline tests against the synthetic Full-Life sample data.

These run with the mock extractor — no network, no API key.
"""

from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

from gordian import pipeline
from gordian.connectors.local_files import LocalFilesConnector
from gordian.digest.builder import build_digest, dedupe, render_html, render_markdown
from gordian.extraction.extractor import MockExtractor
from gordian.models import (
    Company,
    Confidence,
    Milestone,
    MilestoneCategory,
    MilestoneStatus,
    SourceRef,
)

SAMPLE_DATA = Path(__file__).resolve().parents[2] / "sample_data" / "full_life"
COMPANY = Company(id="full-life", name="Full-Life Technology")


@pytest.fixture()
def digest():
    connector = LocalFilesConnector(SAMPLE_DATA)
    extractor = MockExtractor(SAMPLE_DATA)
    return pipeline.run(COMPANY, connector, extractor)


def test_pipeline_extracts_all_sample_milestones(digest):
    total = sum(len(v) for v in digest.by_program.values())
    assert total == 11
    assert set(digest.by_program) == {"Corporate", "FL-101", "FL-202"}


def test_attention_section_flags_risk_and_delay(digest):
    titles = {m.title for m in digest.needs_attention}
    assert "Second Lu-177 supplier qualification" in titles  # delayed
    assert "FDA briefing book submission" in titles  # at_risk


def test_every_milestone_has_a_source(digest):
    for items in digest.by_program.values():
        for m in items:
            assert m.source is not None
            assert m.source.document_name
            assert m.source.last_modified is not None


def test_renderers_produce_output(digest):
    html = render_html(digest)
    md = render_markdown(digest)
    assert "Full-Life Technology" in html
    assert "Needs attention" in html
    assert "FL-101" in md


def _milestone(title: str, modified: datetime, status=MilestoneStatus.ON_TRACK):
    return Milestone(
        title=title,
        program="FL-101",
        category=MilestoneCategory.CLINICAL,
        status=status,
        summary="x",
        confidence=Confidence.HIGH,
        source=SourceRef(document_id="d", document_name="d.md", last_modified=modified),
    )


def test_dedupe_keeps_freshest_claim():
    old = _milestone("Interim readout", datetime(2026, 5, 1, tzinfo=timezone.utc))
    new = _milestone(
        "Interim readout",
        datetime(2026, 6, 1, tzinfo=timezone.utc),
        status=MilestoneStatus.AT_RISK,
    )
    kept = dedupe([old, new])
    assert len(kept) == 1
    assert kept[0].status == MilestoneStatus.AT_RISK


def test_stale_sources_are_flagged_in_markdown():
    stale_time = datetime.now(timezone.utc) - timedelta(days=40)
    m = _milestone("Old claim", stale_time)
    d = build_digest(COMPANY, [m], today=date.today())
    md = render_markdown(d)
    assert "⚠ source" in md
