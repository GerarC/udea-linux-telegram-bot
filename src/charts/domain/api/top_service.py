from typing import Protocol

from charts.domain.model.top_ranking import TopRanking
from charts.domain.model.top_scope import TopScope


class TopService(Protocol):
    """Inbound port: the most active users for a month and/or all time."""

    async def get_top(self, chat_id: int, scope: TopScope = TopScope.BOTH) -> TopRanking:
        """Returns the requested ranking panels, each with at most the configured top limit."""
        ...
