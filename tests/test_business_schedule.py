from datetime import datetime

import pytest

from hqa.business_schedule import calendar, matches


def test_calendar_and_no_catchup():
    expr = '15,25 8 * * 2-6'
    assert len(calendar(expr)) == 10
    assert matches(expr, datetime(2026, 9, 22, 8, 15))
    assert not matches(expr, datetime(2026, 9, 22, 8, 16))
    assert not matches(expr, datetime(2026, 9, 21, 8, 15))


def test_sunday_and_steps():
    assert matches('*/30 21-23,0-4 * * *', datetime(2026, 9, 21, 0, 30))
    assert not matches('*/30 21-23,0-4 * * *', datetime(2026, 9, 21, 12, 30))
    assert matches('0,10 9 * * 0', datetime(2026, 9, 20, 9, 10))


def test_unsupported_day_month_never_silently_changes_semantics():
    with pytest.raises(ValueError):
        calendar('0 9 1 * 1')
