"""Backend-API paper-account snapshot source for the duty portfolio-risk read.

The duty chain must read the same canonical Postgres paper account that the
platform UI and morning brief serve. The live backend exposes it at
``/api/paper/account/snapshot``. The legacy ``quant-system paper account-show``
CLI reads the file-backed mirror account and is demoted to an explicit
ledger-split probe (see portfolio_risk).

This module is stdlib-only like the rest of hqa and fails closed: only
loopback HTTP, only the default account, and any failure maps to the shared
``{"error": {"code", "message"}}`` document instead of a substitute ledger.
"""

from __future__ import annotations

import json
import math
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable, Optional

DEFAULT_BASE_URL = "http://127.0.0.1:8765"
_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
_DEFAULT_TIMEOUT_SECONDS = 10.0
_ENV_BASE_URL = "HQA_PAPER_SNAPSHOT_BASE_URL"
_ENV_TIMEOUT = "HQA_PAPER_SNAPSHOT_TIMEOUT"


class PaperAccountSourceError(ValueError):
    """The configured backend snapshot source is unusable (fail closed)."""

    def __init__(self, message: str, *, code: str = "paper_snapshot_source_misconfigured") -> None:
        super().__init__(message)
        self.code = code


def _error_document(code: str, message: str) -> str:
    return json.dumps({"error": {"code": code, "message": message}})


def backend_snapshot_url(
    base_url: Optional[str] = None,
    *,
    env: Optional[dict[str, str]] = None,
) -> str:
    """Resolve and validate the loopback backend base URL."""
    environment = os.environ if env is None else env
    raw = (base_url or environment.get(_ENV_BASE_URL) or DEFAULT_BASE_URL).strip()
    if not raw:
        raise PaperAccountSourceError("backend snapshot base URL is empty")
    if raw.endswith("/"):
        raw = raw[:-1]
    try:
        parts = urllib.parse.urlsplit(raw)
        _ = parts.port
    except ValueError as exc:
        raise PaperAccountSourceError(
            "backend snapshot base URL is malformed"
        ) from exc
    if parts.scheme != "http":
        raise PaperAccountSourceError(
            "backend snapshot base URL must use plain http on loopback"
        )
    host = parts.hostname or ""
    if host.lower() not in _LOOPBACK_HOSTS:
        raise PaperAccountSourceError(
            "backend snapshot base URL must stay on loopback",
            code="paper_snapshot_source_not_loopback",
        )
    if parts.username or parts.password:
        raise PaperAccountSourceError(
            "backend snapshot base URL must not carry credentials",
            code="paper_snapshot_source_not_loopback",
        )
    if parts.query or parts.fragment or parts.path not in ("", "/"):
        raise PaperAccountSourceError(
            "backend snapshot base URL must be origin-only"
        )
    return raw


def _timeout_from_env(
    timeout: Optional[float], env: dict[str, str]
) -> float:
    if timeout is None:
        raw: object = env.get(_ENV_TIMEOUT, "").strip()
        if raw == "":
            return _DEFAULT_TIMEOUT_SECONDS
    else:
        raw = timeout
    try:
        value = float(raw)
    except (TypeError, ValueError) as exc:
        raise PaperAccountSourceError(
            f"{_ENV_TIMEOUT} must be a positive number of seconds"
        ) from exc
    if isinstance(raw, bool) or not math.isfinite(value) or value <= 0:
        raise PaperAccountSourceError(
            f"{_ENV_TIMEOUT} must be a positive number of seconds"
        )
    return value


def fetch_backend_snapshot(
    account_id: str = "default",
    *,
    base_url: Optional[str] = None,
    timeout: Optional[float] = None,
    _urlopen: Optional[Callable[..., object]] = None,
) -> tuple[int, str]:
    """Fetch the canonical account snapshot; return an exit-code and JSON text.

    HTTP 200 maps to ``(0, body)`` so portfolio_risk can parse it exactly like
    the old CLI output. Every failure maps to ``(1, error_document)``; nothing
    is ever substituted for the canonical ledger.
    """
    if account_id != "default":
        return (
            1,
            _error_document(
                "paper_snapshot_source_account_unsupported",
                "backend snapshot API only serves the default duty account",
            ),
        )
    try:
        url = backend_snapshot_url(base_url)
        seconds = _timeout_from_env(timeout, os.environ)
    except PaperAccountSourceError as exc:
        return (1, _error_document(exc.code, str(exc)))
    request_url = f"{url}/api/paper/account/snapshot"
    opener = _urlopen or urllib.request.build_opener(
        urllib.request.ProxyHandler({})
    ).open
    try:
        with opener(request_url, timeout=seconds) as response:
            body = response.read()
    except urllib.error.HTTPError as exc:
        return (
            1,
            _error_document(
                f"paper_account_snapshot_http_{exc.code}",
                f"backend snapshot API returned HTTP {exc.code}",
            ),
        )
    except (urllib.error.URLError, OSError, ValueError) as exc:
        return (
            1,
            _error_document(
                "paper_account_snapshot_command_failed",
                f"backend snapshot API request failed: {exc}",
            ),
        )
    try:
        text = body.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        return (
            1,
            _error_document(
                "paper_account_snapshot_command_failed",
                f"backend snapshot API returned non-UTF-8 body: {exc}",
            ),
        )
    if not text.strip():
        return (
            1,
            _error_document(
                "paper_account_snapshot_command_failed",
                "backend snapshot API returned an empty body",
            ),
        )
    return (0, text)


__all__ = [
    "DEFAULT_BASE_URL",
    "PaperAccountSourceError",
    "backend_snapshot_url",
    "fetch_backend_snapshot",
]
