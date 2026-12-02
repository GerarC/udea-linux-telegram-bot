from datetime import date, datetime
from zoneinfo import ZoneInfo


def now_in(zone: ZoneInfo) -> datetime:
    return datetime.now(zone)


def today_in(zone: ZoneInfo) -> date:
    return now_in(zone).date()


def current_month(zone: ZoneInfo) -> date:
    today = today_in(zone)
    return date(today.year, today.month, 1)


def months_back(period_month: date, n: int) -> date:
    month_index = period_month.year * 12 + (period_month.month - 1) - n
    return date(month_index // 12, month_index % 12 + 1, 1)
