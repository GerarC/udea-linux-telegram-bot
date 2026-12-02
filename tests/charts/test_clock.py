from datetime import date, datetime
from zoneinfo import ZoneInfo

import charts.domain.utils.clock as clock


def test_now_in_returns_a_timezone_aware_datetime():
    now = clock.now_in(ZoneInfo("America/Bogota"))

    assert now.tzinfo is not None


def test_today_in_returns_the_local_date(monkeypatch):
    monkeypatch.setattr(clock, "now_in", lambda zone: datetime(2026, 12, 1, 23, 30, tzinfo=zone))

    assert clock.today_in(ZoneInfo("America/Bogota")) == date(2026, 12, 1)


def test_current_month_is_the_first_of_the_current_calendar_month(monkeypatch):
    monkeypatch.setattr(clock, "today_in", lambda zone: date(2026, 12, 15))

    assert clock.current_month(ZoneInfo("America/Bogota")) == date(2026, 12, 1)


def test_months_back_zero_returns_same_month():
    assert clock.months_back(date(2026, 9, 1), 0) == date(2026, 9, 1)


def test_months_back_within_same_year():
    assert clock.months_back(date(2026, 9, 1), 3) == date(2026, 6, 1)


def test_months_back_across_year_boundary():
    assert clock.months_back(date(2026, 2, 1), 3) == date(2025, 11, 1)
