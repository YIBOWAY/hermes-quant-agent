"""Paper-replication backtest windows must end at the publication date.

An LLM's training corpus may already "know" a paper's conclusions, so any
in-sample window after publication is contaminated. The replication window
is therefore cut at ``published_at``; anything after that may only run as a
labelled out-of-sample check.
"""

from __future__ import annotations

import datetime

PAPER_CONTAMINATION_NOTE = (
    "post-publication window is OOS: the training corpus may already know this paper"
)


def effective_paper_window(
    start: str,
    end: str,
    published_at: str,
) -> tuple[str, str, str]:
    """Return (start, cut_end, note). ``cut_end`` is min(end, published_at).

    Raises ValueError when the publication date leaves no in-sample room or
    when any input is not an ISO date.
    """
    try:
        start_date = datetime.date.fromisoformat(start)
        end_date = datetime.date.fromisoformat(end)
        published = datetime.date.fromisoformat(published_at)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"paper window dates must be ISO: {exc}") from exc
    cut = min(end_date, published)
    if cut <= start_date:
        raise ValueError(
            f"paper window leaves no in-sample room: start {start_date} "
            f"vs publication {published}"
        )
    note = PAPER_CONTAMINATION_NOTE if end_date > published else ""
    return start, cut.isoformat(), note


__all__ = ["PAPER_CONTAMINATION_NOTE", "effective_paper_window"]
