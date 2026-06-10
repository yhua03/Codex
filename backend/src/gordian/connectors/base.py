"""Connector interface: anything that yields SourceDocuments.

The pipeline depends only on this protocol. LocalFilesConnector serves
development and the sample-data PoC; SharePointConnector (Microsoft Graph)
drops in behind the same interface once Azure AD access is granted.
"""

from __future__ import annotations

from typing import Iterable, Protocol

from gordian.models import SourceDocument


class Connector(Protocol):
    def documents(self) -> Iterable[SourceDocument]:
        """Yield every document in scope for this source."""
        ...
