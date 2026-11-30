"""Verify signatures on incoming Insion webhooks."""

import hmac
import re
from typing import Optional


def verify_signature(
    raw_body: bytes,
    signature: Optional[str],
    secret: str,
    previous_signature: Optional[str] = None,
) -> bool:
    """Check either signature header against the unmodified request body."""
    if not secret:
        return False

    expected = hmac.digest(secret.encode("utf-8"), raw_body, "sha256")
    return any(
        candidate is not None
        and re.fullmatch(r"[0-9a-f]{64}", candidate) is not None
        and hmac.compare_digest(expected, bytes.fromhex(candidate))
        for candidate in (signature, previous_signature)
    )
