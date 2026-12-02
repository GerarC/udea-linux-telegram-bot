from datetime import date
from typing import Protocol

from charts.domain.model.daily_activity import DailyActivity
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.model.ranked_user import RankedUser


class ChartDataPort(Protocol):
    """Outbound port: read-only queries that feed the group charts.

    NOTE: this is a deliberate read model. Charts aggregates data owned by other
    features (activity today, points/banter in later phases) instead of importing
    their domain or duplicating their write path.
    """

    async def get_daily_activity(self, chat_id: int, since_date: date) -> list[DailyActivity]:
        """Returns day+hour rows with messages since since_date (local time), ascending."""
        ...

    async def get_chat_monthly_history(self, chat_id: int, since_month: date) -> list[MonthlyActivity]:
        """Returns one entry per month with at least one message, since_month..current, ascending."""
        ...

    async def get_monthly_ranking(self, chat_id: int, period_month: date, limit: int) -> list[RankedUser]:
        """Returns the top N users by message_count for that month, descending."""
        ...

    async def get_all_time_ranking(self, chat_id: int, limit: int) -> list[RankedUser]:
        """Returns the top N users by total message_count, descending."""
        ...
