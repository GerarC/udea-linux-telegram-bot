from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class DailyActivity:
    """One chat_activity_daily row: messages sent on a local date during a given hour."""

    activity_date: date
    hour: int
    message_count: int
