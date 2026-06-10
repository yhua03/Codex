"""Reads a local directory of documents — sample data or a manual export dump."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from gordian.models import SourceDocument

TEXT_SUFFIXES = {".md", ".txt", ".eml", ".csv"}


class LocalFilesConnector:
    def __init__(self, root: str | Path):
        self.root = Path(root)
        if not self.root.is_dir():
            raise FileNotFoundError(f"Source directory not found: {self.root}")

    def documents(self) -> Iterable[SourceDocument]:
        for path in sorted(self.root.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
                continue
            if path.name.startswith("_"):  # convention: _mock_extractions.json etc.
                continue
            yield SourceDocument(
                id=str(path.relative_to(self.root)),
                name=path.name,
                path=str(path),
                doc_type=path.suffix.lstrip(".").lower(),
                last_modified=datetime.fromtimestamp(
                    path.stat().st_mtime, tz=timezone.utc
                ),
                content=path.read_text(encoding="utf-8"),
            )
