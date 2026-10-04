from __future__ import annotations

import json
import sys
from typing import Optional, Sequence

from hqa import config
from hqa.intent_payload_crypto import CryptoFailure, MacOSKeychainCrypto
from hqa.intent_payloads import IntentPayloadError, IntentPayloadStore

_RETRYABLE_CRYPTO_FAILURES = frozenset(
    {
        "keychain_unavailable",
        "crypto_helper_unavailable",
        "crypto_helper_timeout",
        "crypto_helper_failed",
    }
)


def _emit_error(code: str, retryable: bool) -> None:
    sys.stdout.write(
        json.dumps(
            {
                "error": {
                    "code": code,
                    "message": "intent retention is unavailable",
                    "retryable": retryable,
                }
            },
            separators=(",", ":"),
            sort_keys=True,
        )
        + "\n"
    )


def _store() -> IntentPayloadStore:
    return IntentPayloadStore(
        config.INTENT_PAYLOAD_DIR,
        crypto=MacOSKeychainCrypto(config.INTENT_PAYLOAD_CRYPTO_HELPER),
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    if arguments:
        _emit_error("intent_invalid_arguments", False)
        return 2
    try:
        store = _store()
        result = store.reconcile_expired(limit=100)
    except IntentPayloadError as exc:
        _emit_error(exc.code, exc.retryable)
        return 1 if exc.retryable else 2
    except CryptoFailure as exc:
        retryable = exc.code in _RETRYABLE_CRYPTO_FAILURES
        _emit_error(exc.code, retryable)
        return 1 if retryable else 2
    except (OSError, TypeError, ValueError):
        _emit_error("intent_retention_unavailable", True)
        return 1
    expired_count = len(result["expired"])
    remaining_due = result["remaining_due"]
    pending_tombstone_count = result["pending_tombstone_count"]
    if expired_count or remaining_due or pending_tombstone_count:
        sys.stdout.write(
            json.dumps(
                {
                    "acknowledged_count": 0,
                    "expired_count": expired_count,
                    "pending_tombstone_count": pending_tombstone_count,
                    "remaining_due": remaining_due,
                    "status": "retention_applied",
                },
                separators=(",", ":"),
                sort_keys=True,
            )
            + "\n"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
