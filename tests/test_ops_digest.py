from __future__ import annotations

import pytest

from hqa.ops_digest import OpsDigestError, ingest_observation


REAL_DIGEST = "447141c1b769e8eeefc8f87148984f6b0e0f9fb94456a40f981e91362273af1c"
SLEEVE = "sleeve-6dc471756791"


def _observation(**overrides):
    payload = {
        "kind": "hung_observation",
        "sleeve_id": SLEEVE,
        "source_digest": REAL_DIGEST,
        "candidate_code_digest": REAL_DIGEST,
    }
    payload.update(overrides)
    return payload


def test_honest_hung_observation_is_accepted() -> None:
    receipt = ingest_observation(_observation())
    assert receipt["status"] == "accepted"
    assert receipt["source_digest"] == REAL_DIGEST


def test_render_yesterday_prints_absence_and_skips_recorded() -> None:
    from hqa.ops_digest import render_yesterday

    absent = render_yesterday(
        {
            "yesterday": {
                "date": "2026-08-18",
                "status": "absent",
                "label_zh": "昨日观察：缺席（未运行）",
                "counts_as_observation_day": False,
                "is_no_signal": False,
            }
        }
    )
    assert absent["label_zh"] == "昨日观察：缺席（未运行）"
    assert absent["counts_as_observation_day"] is False
    assert absent["is_no_signal"] is False

    recorded = render_yesterday(
        {
            "yesterday": {
                "date": "2026-08-18",
                "status": "recorded",
                "label_zh": "昨日观察：已入账",
                "counts_as_observation_day": True,
                "is_no_signal": False,
            }
        }
    )
    assert recorded["label_zh"] != "昨日观察：缺席（未运行）"
    assert recorded["counts_as_observation_day"] is True


def test_observation_absence_is_accepted_but_not_an_observation_day() -> None:
    receipt = ingest_observation(
        {"kind": "observation_absence", "date": "2026-08-18"}
    )
    assert receipt["status"] == "accepted"
    assert receipt["kind"] == "observation_absence"
    assert receipt["date"] == "2026-08-18"
    assert receipt["label_zh"] == "昨日观察：缺席（未运行）"
    assert receipt["counts_as_observation_day"] is False
    assert receipt["is_no_signal"] is False
    assert "reason" not in receipt or receipt.get("reason") in (None, "")


def test_render_yesterday_rejects_absence_with_invalid_date() -> None:
    from hqa.ops_digest import render_yesterday

    with pytest.raises(OpsDigestError) as exc:
        render_yesterday({"yesterday": {"status": "absent", "date": "not-a-date"}})

    assert exc.value.code == "observation_absence_date_required"


def test_honest_failure_requires_reason() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation({"kind": "honest_failure"})
    assert exc.value.code == "honest_failure_reason_required"


def test_self_declared_seed_kind_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation({"kind": "seed_mtm"})
    assert exc.value.code == "seed_mtm_rejected"


def test_metadata_fossil_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(_observation(metadata={"fossil": True}))
    assert exc.value.code == "seed_mtm_rejected"


def test_metadata_official_observation_false_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(
            _observation(metadata={"official_observation": False})
        )
    assert exc.value.code == "seed_mtm_rejected"


def test_seed_price_kind_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(
            _observation(price_kind="preview_seed", mtm_delta=123.45)
        )
    assert exc.value.code == "seed_mtm_rejected"


def test_seed_source_alongside_hung_kind_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(_observation(source="preview_seed"))
    assert exc.value.code == "seed_mtm_rejected"


def test_metadata_seed_price_kind_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(
            _observation(metadata={"price_kind": "preview_seed_fill"})
        )
    assert exc.value.code == "seed_mtm_rejected"


def test_all_same_hex_digest_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(_observation(source_digest="b" * 64))
    assert exc.value.code == "observation_digest_fake"


def test_repeated_block_digest_pattern_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(_observation(source_digest="deadbeef" * 8))
    assert exc.value.code == "observation_digest_fake"


def test_non_hex_or_short_digest_is_rejected() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(_observation(source_digest="zzz"))
    assert exc.value.code == "observation_digest_required"


def _book(candidates):
    return {
        "contract": "hqa.assistant_remote_book/v1",
        "candidates": candidates,
        "fossils": [],
        "hung_count": len(candidates),
    }


def _book_candidate(**overrides):
    row = {
        "candidate_id": "artifact-447141c1b769e8ee",
        "status": "hung",
        "sleeve_id": SLEEVE,
        "source_digest": REAL_DIGEST,
        "candidate_code_digest": REAL_DIGEST,
        "fossil": None,
    }
    row.update(overrides)
    return row


def test_book_check_accepts_matching_official_sleeve() -> None:
    receipt = ingest_observation(
        _observation(),
        book_fetch=lambda: _book([_book_candidate()]),
    )
    assert receipt["status"] == "accepted"
    assert receipt["book_verified"] is True


def test_book_check_rejects_digest_mismatch() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(
            _observation(),
            book_fetch=lambda: _book(
                [
                    _book_candidate(
                        source_digest="c" * 64,
                        candidate_code_digest="c" * 64,
                    )
                ]
            ),
        )
    assert exc.value.code == "observation_book_digest_mismatch"


def test_book_check_rejects_unknown_sleeve() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(
            _observation(sleeve_id="sleeve-not-in-book"),
            book_fetch=lambda: _book([_book_candidate()]),
        )
    assert exc.value.code == "observation_book_sleeve_unknown"


def test_book_check_rejects_fossil_sleeve() -> None:
    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(
            _observation(),
            book_fetch=lambda: _book(
                [_book_candidate(fossil=True, official_observation=False)]
            ),
        )
    assert exc.value.code == "observation_book_sleeve_not_official"


def test_book_check_fails_closed_when_book_unreadable() -> None:
    def _boom():
        raise OSError("book endpoint down")

    with pytest.raises(OpsDigestError) as exc:
        ingest_observation(_observation(), book_fetch=_boom)
    assert exc.value.code == "observation_book_unavailable"
