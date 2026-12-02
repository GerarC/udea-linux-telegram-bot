import asyncio
from zoneinfo import ZoneInfo

from charts.domain.api.top_service import TopService
from charts.domain.model.ranked_user import RankedUser
from charts.domain.model.top_ranking import TopRanking
from charts.domain.model.top_scope import TopScope
from charts.domain.spi.chart_data_port import ChartDataPort
from charts.domain.utils.clock import current_month
from charts.domain.utils.constants import DEFAULT_TIMEZONE, DEFAULT_TOP_LIMIT


class TopUsecase(TopService):
    def __init__(
        self,
        chart_data_port: ChartDataPort,
        top_limit: int = DEFAULT_TOP_LIMIT,
        timezone: str = DEFAULT_TIMEZONE,
    ) -> None:
        self._chart_data_port = chart_data_port
        self._top_limit = top_limit
        self._zone = ZoneInfo(timezone)

    async def get_top(self, chat_id: int, scope: TopScope = TopScope.BOTH) -> TopRanking:
        period_month = current_month(self._zone)
        monthly: list[RankedUser] = []
        all_time: list[RankedUser] = []

        if scope is TopScope.BOTH:
            # NOTE: independent reads - run them concurrently instead of two serial
            # round-trips to Postgres.
            monthly, all_time = await asyncio.gather(
                self._chart_data_port.get_monthly_ranking(chat_id, period_month, self._top_limit),
                self._chart_data_port.get_all_time_ranking(chat_id, self._top_limit),
            )
        elif scope is TopScope.MONTH:
            monthly = await self._chart_data_port.get_monthly_ranking(chat_id, period_month, self._top_limit)
        elif scope is TopScope.ALL_TIME:
            all_time = await self._chart_data_port.get_all_time_ranking(chat_id, self._top_limit)

        return TopRanking(
            scope=scope,
            period_month=period_month,
            monthly=tuple(monthly),
            all_time=tuple(all_time),
        )
