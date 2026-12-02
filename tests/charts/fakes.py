from datetime import date

from charts.domain.model.daily_activity import DailyActivity
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.model.ranked_user import RankedUser


class FakeChartDataPort:
    """Duck-typed stand-in for ChartDataPort - returns the configured read models as-is."""

    def __init__(
        self,
        daily_activity: list[DailyActivity] | None = None,
        monthly_history: list[MonthlyActivity] | None = None,
        monthly_ranking: list[RankedUser] | None = None,
        all_time_ranking: list[RankedUser] | None = None,
    ) -> None:
        self.daily_activity = daily_activity or []
        self.monthly_history = monthly_history or []
        self.monthly_ranking = monthly_ranking or []
        self.all_time_ranking = all_time_ranking or []
        self.calls: list[tuple] = []

    async def get_daily_activity(self, chat_id: int, since_date: date) -> list[DailyActivity]:
        self.calls.append(("daily_activity", chat_id, since_date))
        return self.daily_activity

    async def get_chat_monthly_history(self, chat_id: int, since_month: date) -> list[MonthlyActivity]:
        self.calls.append(("monthly_history", chat_id, since_month))
        return self.monthly_history

    async def get_monthly_ranking(self, chat_id: int, period_month: date, limit: int) -> list[RankedUser]:
        self.calls.append(("monthly_ranking", chat_id, period_month, limit))
        return self.monthly_ranking[:limit]

    async def get_all_time_ranking(self, chat_id: int, limit: int) -> list[RankedUser]:
        self.calls.append(("all_time_ranking", chat_id, limit))
        return self.all_time_ranking[:limit]
