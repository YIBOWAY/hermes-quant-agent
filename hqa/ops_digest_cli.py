"""CLI for hqa ops digest intake.

Usage:
  python -m hqa.ops_digest_cli ingest < receipt.json

The sleeve/digest cross-check against the assistant remote book is ARMED BY
DEFAULT on the duty loopback book (http://127.0.0.1:8765/api/assistant/
remote/book) so the automated duty path never accepts an unbooked sleeve.
Set HQA_OPS_DIGEST_BOOK_URL to another loopback book URL, or to "off" to
disarm for sealed tests. The CLI stays a read-only validator: one short
loopback-only GET, writes nothing.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request

from hqa.ops_digest import OpsDigestError, ingest_observation, render_yesterday

_BOOK_URL_ENV = "HQA_OPS_DIGEST_BOOK_URL"
_DEFAULT_BOOK_URL = "http://127.0.0.1:8765/api/assistant/remote/book"
_DISABLED_VALUES = frozenset({"off", "none", "disabled"})
_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
_BOOK_TIMEOUT_SECONDS = 8.0


def _armed_book_fetch() -> object | None:
    """Return a loopback book fetcher, or None when the check is disarmed."""
    raw = os.environ.get(_BOOK_URL_ENV, "").strip().lower()
    if raw in _DISABLED_VALUES:
        return None
    url = raw or _DEFAULT_BOOK_URL
    parts = urllib.parse.urlsplit(url)
    host = (parts.hostname or "").lower()
    if (
        parts.scheme != "http"
        or host not in _LOOPBACK_HOSTS
        or parts.username
        or parts.password
    ):
        raise OpsDigestError("observation_book_unavailable")

    def _fetch() -> dict:
        with urllib.request.urlopen(url, timeout=_BOOK_TIMEOUT_SECONDS) as response:
            body = response.read()
        payload = json.loads(body.decode("utf-8", errors="strict"))
        if not isinstance(payload, dict):
            raise OpsDigestError("observation_book_unavailable")
        return payload

    return _fetch


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] not in {"ingest", "yesterday"}:
        sys.stderr.write(
            "usage: python -m hqa.ops_digest_cli ingest|yesterday < receipt.json\n"
        )
        return 2
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        sys.stdout.write(json.dumps({"ok": False, "code": "observation_receipt_required"}) + "\n")
        return 2
    if args[0] == "yesterday":
        try:
            receipt = render_yesterday(payload)
        except OpsDigestError as exc:
            sys.stdout.write(json.dumps({"ok": False, "code": exc.code}) + "\n")
            return 2
        sys.stdout.write(json.dumps({"ok": True, **receipt}, sort_keys=True) + "\n")
        return 0
    try:
        book_fetch = _armed_book_fetch()
    except OpsDigestError:
        sys.stdout.write(json.dumps({"ok": False, "code": "observation_book_unavailable"}) + "\n")
        return 2
    try:
        receipt = ingest_observation(payload, book_fetch=book_fetch)
    except OpsDigestError as exc:
        sys.stdout.write(json.dumps({"ok": False, "code": exc.code}) + "\n")
        return 2
    sys.stdout.write(json.dumps({"ok": True, **receipt}, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
