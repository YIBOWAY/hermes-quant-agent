"""Duty-cycle digest intake: hung-sleeve observation or honest failure only.

Seed / preview mark-to-market is not strategy P&L and is rejected. Digests are
format-checked and obviously fake digests (one repeated hex block) never count
as an observation. When a remote-book fetcher is armed, the receipt's sleeve
and digest must match an official hung candidate in the assistant remote book.
"""

from __future__ import annotations

from datetime import date
from typing import Any, Callable, Mapping, Optional

OPS_DIGEST_CONTRACT = "hqa.ops_digest/v1"
_DIGEST_LEN = 64
_SEED_KINDS = frozenset(
    {
        "seed_mtm",
        "preview_seed",
        "preview_seed_mtm",
        "preview_seed_fill",
        "hung_observation_demo",
    }
)


class OpsDigestError(ValueError):
    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


def _as_mapping(value: object) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise OpsDigestError("observation_receipt_required")
    return value


def _looks_like_seed_mtm(payload: Mapping[str, Any]) -> bool:
    for field in ("kind", "source", "price_kind", "preview_label"):
        if str(payload.get(field) or "").strip() in _SEED_KINDS:
            return True
    if payload.get("seed_mtm") is True:
        return True
    metadata = payload.get("metadata")
    if isinstance(metadata, Mapping):
        label = str(metadata.get("preview_label") or metadata.get("source") or "")
        if label in _SEED_KINDS:
            return True
        if str(metadata.get("price_kind") or "").strip() in _SEED_KINDS:
            return True
        if metadata.get("fossil") is True:
            return True
        if metadata.get("official_observation") is False:
            return True
    return False


def _require_digest(value: object) -> str:
    cleaned = str(value or "").strip().lower()
    if len(cleaned) != _DIGEST_LEN or any(ch not in "0123456789abcdef" for ch in cleaned):
        raise OpsDigestError("observation_digest_required")
    if len(set(cleaned)) == 1:
        raise OpsDigestError("observation_digest_fake")
    block = cleaned[:8]
    if len(set(block)) > 1 and cleaned == block * (_DIGEST_LEN // 8):
        raise OpsDigestError("observation_digest_fake")
    return cleaned


def _verify_against_book(
    document: Mapping[str, Any],
    *,
    sleeve_id: str,
    digest: str,
    book_fetch: Callable[[], Mapping[str, Any]],
) -> None:
    try:
        book = book_fetch()
    except Exception as exc:  # noqa: BLE001 - the armed check fails closed
        raise OpsDigestError("observation_book_unavailable") from exc
    if not isinstance(book, Mapping):
        raise OpsDigestError("observation_book_unavailable")
    candidates = book.get("candidates")
    rows = [row for row in candidates if isinstance(row, Mapping)] if isinstance(
        candidates, list
    ) else []
    matching = [
        row for row in rows if str(row.get("sleeve_id") or "") == sleeve_id
    ]
    if not matching:
        raise OpsDigestError("observation_book_sleeve_unknown")
    official = [
        row
        for row in matching
        if row.get("fossil") is not True
        and row.get("official_observation") is not False
        and str(row.get("status") or "") == "hung"
    ]
    if not official:
        raise OpsDigestError("observation_book_sleeve_not_official")
    digests = {
        str(row.get(key) or "").strip().lower()
        for row in official
        for key in ("source_digest", "candidate_code_digest")
    }
    if digest not in digests:
        raise OpsDigestError("observation_book_digest_mismatch")


def ingest_observation(
    payload: object,
    *,
    book_fetch: Optional[Callable[[], Mapping[str, Any]]] = None,
) -> dict[str, Any]:
    """Accept a hung-sleeve observation or honest failure. Reject seed MTM.

    ``book_fetch`` is an optional armed cross-check against the platform's
    assistant remote book; when provided, the sleeve must be an official hung
    candidate whose digests match the receipt. The check fails closed.
    """
    document = _as_mapping(payload)
    if _looks_like_seed_mtm(document):
        raise OpsDigestError("seed_mtm_rejected")
    kind = str(document.get("kind") or "").strip()
    if kind == "observation_absence":
        day = str(document.get("date") or "").strip()
        try:
            parsed = date.fromisoformat(day)
        except ValueError:
            raise OpsDigestError("observation_absence_date_required") from None
        return {
            "contract": OPS_DIGEST_CONTRACT,
            "status": "accepted",
            "kind": "observation_absence",
            "date": parsed.isoformat(),
            "label_zh": "昨日观察：缺席（未运行）",
            "counts_as_observation_day": False,
            "is_no_signal": False,
        }
    if kind == "honest_failure":
        reason = str(document.get("reason") or document.get("code") or "").strip()
        if not reason:
            raise OpsDigestError("honest_failure_reason_required")
        return {
            "contract": OPS_DIGEST_CONTRACT,
            "status": "accepted",
            "kind": "honest_failure",
            "reason": reason,
        }
    if kind == "hung_observation":
        sleeve_id = str(document.get("sleeve_id") or "").strip()
        if not sleeve_id.startswith("sleeve-"):
            raise OpsDigestError("hung_sleeve_required")
        digest = _require_digest(
            document.get("source_digest") or document.get("candidate_code_digest")
        )
        if book_fetch is not None:
            _verify_against_book(
                document, sleeve_id=sleeve_id, digest=digest, book_fetch=book_fetch
            )
        receipt = {
            "contract": OPS_DIGEST_CONTRACT,
            "status": "accepted",
            "kind": "hung_observation",
            "sleeve_id": sleeve_id,
            "source_digest": digest,
        }
        if book_fetch is not None:
            receipt["book_verified"] = True
        return receipt
    raise OpsDigestError("observation_receipt_required")


ABSENT_YESTERDAY_LABEL_ZH = "昨日观察：缺席（未运行）"


def render_yesterday(payload: object) -> dict[str, Any]:
    """Format a calendar or absence receipt for the duty digest. Never counts as a day."""
    document = _as_mapping(payload)
    yesterday = document.get("yesterday")
    if isinstance(yesterday, Mapping):
        status = str(yesterday.get("status") or "").strip()
        day = str(yesterday.get("date") or "").strip()
        label = str(yesterday.get("label_zh") or "").strip()
        if status == "absent":
            try:
                day = date.fromisoformat(day).isoformat()
            except ValueError:
                raise OpsDigestError("observation_absence_date_required") from None
            return {
                "contract": OPS_DIGEST_CONTRACT,
                "kind": "observation_absence",
                "date": day,
                "label_zh": label or ABSENT_YESTERDAY_LABEL_ZH,
                "counts_as_observation_day": False,
                "is_no_signal": False,
            }
        return {
            "contract": OPS_DIGEST_CONTRACT,
            "kind": "yesterday_observation",
            "date": day,
            "status": status,
            "label_zh": label,
            "counts_as_observation_day": yesterday.get("counts_as_observation_day") is True,
            "is_no_signal": yesterday.get("is_no_signal") is True,
        }
    return ingest_observation(document)


__all__ = [
    "ABSENT_YESTERDAY_LABEL_ZH",
    "OPS_DIGEST_CONTRACT",
    "OpsDigestError",
    "ingest_observation",
    "render_yesterday",
]
