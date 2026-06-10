"""Command-line entry point.

    gordian run --company full-life --source ../sample_data/full_life \
        --extractor mock --out ../out
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import date
from pathlib import Path

from gordian import pipeline
from gordian.connectors.local_files import LocalFilesConnector
from gordian.digest.builder import render_html, render_markdown
from gordian.extraction.extractor import ClaudeExtractor, MockExtractor
from gordian.models import Company

COMPANIES = {
    "full-life": Company(id="full-life", name="Full-Life Technology"),
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="gordian")
    sub = parser.add_subparsers(dest="command", required=True)

    run_p = sub.add_parser("run", help="Run the digest pipeline for one company")
    run_p.add_argument("--company", required=True, choices=sorted(COMPANIES))
    run_p.add_argument("--source", required=True, help="Directory of source documents")
    run_p.add_argument("--extractor", choices=["claude", "mock"], default="claude")
    run_p.add_argument("--out", default="out", help="Output directory")
    run_p.add_argument("-v", "--verbose", action="store_true")

    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )

    company = COMPANIES[args.company]
    connector = LocalFilesConnector(args.source)
    if args.extractor == "mock":
        extractor = MockExtractor(args.source)
    else:
        extractor = ClaudeExtractor()

    digest = pipeline.run(company, connector, extractor)

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = f"digest_{company.id}_{date.today():%Y-%m-%d}"
    html_path = out_dir / f"{stem}.html"
    md_path = out_dir / f"{stem}.md"
    html_path.write_text(render_html(digest), encoding="utf-8")
    md_path.write_text(render_markdown(digest), encoding="utf-8")

    total = sum(len(v) for v in digest.by_program.values())
    print(f"{company.name}: {total} milestone(s) across {len(digest.by_program)} program group(s)")
    print(f"  needs attention: {len(digest.needs_attention)}")
    print(f"  upcoming ({digest.horizon_days}d): {len(digest.upcoming)}")
    print(f"  wrote {html_path} and {md_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
