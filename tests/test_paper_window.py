from __future__ import annotations

import pytest

from hqa import paper_window


def test_window_is_cut_to_publication_date_with_contamination_note() -> None:
    start, end, note = paper_window.effective_paper_window(
        "2024-01-02", "2025-06-30", "2024-12-31"
    )
    assert (start, end) == ("2024-01-02", "2024-12-31")
    assert "OOS" in note and "corpus" in note


def test_window_untouched_when_end_before_publication() -> None:
    start, end, note = paper_window.effective_paper_window(
        "2024-01-02", "2024-06-30", "2024-12-31"
    )
    assert (start, end) == ("2024-01-02", "2024-06-30")
    assert note == ""


def test_window_with_no_insample_room_is_rejected() -> None:
    with pytest.raises(ValueError) as exc:
        paper_window.effective_paper_window(
            "2024-06-01", "2025-06-30", "2024-01-01"
        )
    assert "paper window" in str(exc.value)


def test_invalid_publication_date_is_rejected() -> None:
    with pytest.raises(ValueError):
        paper_window.effective_paper_window("2024-01-02", "2025-06-30", "not-a-date")


def test_contamination_note_is_stable_string() -> None:
    assert paper_window.PAPER_CONTAMINATION_NOTE.startswith(
        "post-publication window is OOS"
    )
