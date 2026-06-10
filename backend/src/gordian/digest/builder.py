"""Assemble extracted milestones into an executive digest and render it.

Sections are chosen for how a CEO scans a brief:
  1. Needs attention   — at-risk / delayed items first.
  2. Upcoming          — dated items in the next `horizon_days`.
  3. Recently completed.
  4. Full picture      — everything else, grouped by program.

Every line carries its source document and age; items whose source is older
than `stale_after_days` are flagged rather than silently presented as current.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape
from pydantic import BaseModel

from gordian.models import Company, Milestone, MilestoneStatus

_TEMPLATES = Path(__file__).parent / "templates"


class Digest(BaseModel):
    company: Company
    generated_at: datetime
    horizon_days: int
    needs_attention: list[Milestone]
    upcoming: list[Milestone]
    recently_completed: list[Milestone]
    by_program: dict[str, list[Milestone]]
    notes: list[str]
    stale_after_days: int


def dedupe(milestones: list[Milestone]) -> list[Milestone]:
    """Keep the freshest claim per (program, title); newest source wins."""
    best: dict[tuple[str, str], Milestone] = {}
    for m in milestones:
        key = m.dedupe_key()
        prior = best.get(key)
        if prior is None or _source_time(m) >= _source_time(prior):
            best[key] = m
    return list(best.values())


def _source_time(m: Milestone) -> datetime:
    if m.source and m.source.last_modified:
        return m.source.last_modified
    return datetime.min.replace(tzinfo=timezone.utc)


def build_digest(
    company: Company,
    milestones: list[Milestone],
    notes: list[str] | None = None,
    today: date | None = None,
    horizon_days: int = 60,
    recent_days: int = 30,
    stale_after_days: int = 21,
) -> Digest:
    today = today or date.today()
    milestones = dedupe(milestones)
    horizon = today + timedelta(days=horizon_days)
    recent_cutoff = today - timedelta(days=recent_days)

    needs_attention = [
        m
        for m in milestones
        if m.status in (MilestoneStatus.AT_RISK, MilestoneStatus.DELAYED)
    ]
    upcoming = sorted(
        (
            m
            for m in milestones
            if m.status not in (MilestoneStatus.COMPLETED,)
            and m.target_date is not None
            and today <= m.target_date <= horizon
        ),
        key=lambda m: m.target_date,
    )
    recently_completed = sorted(
        (
            m
            for m in milestones
            if m.status == MilestoneStatus.COMPLETED
            and (m.completed_date is None or m.completed_date >= recent_cutoff)
        ),
        key=lambda m: m.completed_date or recent_cutoff,
        reverse=True,
    )

    by_program: dict[str, list[Milestone]] = {}
    for m in sorted(milestones, key=lambda m: (m.target_date or date.max)):
        by_program.setdefault(m.program or "Corporate", []).append(m)

    return Digest(
        company=company,
        generated_at=datetime.now(timezone.utc),
        horizon_days=horizon_days,
        needs_attention=needs_attention,
        upcoming=upcoming,
        recently_completed=recently_completed,
        by_program=dict(sorted(by_program.items())),
        notes=notes or [],
        stale_after_days=stale_after_days,
    )


def _env() -> Environment:
    env = Environment(
        loader=FileSystemLoader(_TEMPLATES),
        autoescape=select_autoescape(["html", "j2"]),
    )
    env.filters["source_age_days"] = source_age_days
    return env


def source_age_days(m: Milestone, now: datetime | None = None) -> int | None:
    if not (m.source and m.source.last_modified):
        return None
    now = now or datetime.now(timezone.utc)
    return (now - m.source.last_modified).days


def render_html(digest: Digest) -> str:
    return _env().get_template("digest.html.j2").render(d=digest)


def render_markdown(digest: Digest) -> str:
    lines = [
        f"# {digest.company.name} — Portfolio Brief",
        f"_Generated {digest.generated_at:%Y-%m-%d %H:%M} UTC_",
        "",
    ]

    def block(title: str, items: list[Milestone]) -> None:
        if not items:
            return
        lines.append(f"## {title}")
        for m in items:
            when = f" — target {m.target_date:%b %d, %Y}" if m.target_date else ""
            done = f" — completed {m.completed_date:%b %d, %Y}" if m.completed_date else ""
            prog = f"[{m.program}] " if m.program else ""
            lines.append(f"- **{prog}{m.title}** ({m.status.value}){when}{done}")
            lines.append(f"  - {m.summary}")
            if m.source:
                age = source_age_days(m)
                stale = (
                    f" — ⚠ source {age}d old"
                    if age is not None and age > digest.stale_after_days
                    else ""
                )
                lines.append(f"  - _Source: {m.source.document_name}{stale}_")
        lines.append("")

    block("Needs attention", digest.needs_attention)
    block(f"Upcoming (next {digest.horizon_days} days)", digest.upcoming)
    block("Recently completed", digest.recently_completed)
    lines.append("## Full picture by program")
    for program, items in digest.by_program.items():
        block(program, items)
    if digest.notes:
        lines.append("## Extraction notes")
        lines.extend(f"- {n}" for n in digest.notes)
    return "\n".join(lines)
