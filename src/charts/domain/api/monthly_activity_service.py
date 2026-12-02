from typing import Protocol

from charts.domain.model.monthly_activity import MonthlyActivity


class MonthlyActivityService(Protocol):
    """Inbound port: message totals for the last few months."""

    async def get_monthly_activity(self, chat_id: int) -> list[MonthlyActivity]:
        """Returns one entry per month, oldest first, including months with zero messages."""
        ...
