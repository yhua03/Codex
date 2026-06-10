"""SharePoint connector via Microsoft Graph — placeholder until access is granted.

Prerequisites (see docs/SETUP_CHECKLIST.md):
  1. Azure AD app registration with admin-consented *application* permissions,
     scoped as narrowly as possible:
       - Sites.Selected         (per-site grants — preferred over Sites.Read.All)
       - Mail.Read on designated mailboxes only (via application access policy)
  2. Client credentials (client ID + secret/cert) in a secret store, not in code.

Implementation sketch when this is activated:
  - Auth: MSAL client-credentials flow -> Graph bearer token.
  - Documents: GET /sites/{site-id}/drive/root/delta to enumerate changed files
    incrementally; download supported types; convert (docx/pptx/xlsx/pdf) to text.
  - Mail: GET /users/{mailbox}/messages?$filter=receivedDateTime ge {cursor}.
  - Yield each as a SourceDocument, identical to LocalFilesConnector output,
    so the rest of the pipeline is unchanged.
"""

from __future__ import annotations

from typing import Iterable

from gordian.models import SourceDocument


class SharePointConnector:
    def __init__(self, site_id: str):
        self.site_id = site_id

    def documents(self) -> Iterable[SourceDocument]:
        raise NotImplementedError(
            "SharePoint access is not configured yet. "
            "Complete docs/SETUP_CHECKLIST.md (Azure AD app registration + Graph "
            "permissions), then implement this connector against Microsoft Graph."
        )
