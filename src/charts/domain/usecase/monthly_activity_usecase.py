from zoneinfo import ZoneInfo

from charts.domain.api.monthly_activity_service import MonthlyActivityService
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.spi.chart_data_port import ChartDataPort
from charts.domain.utils.clock import current_month, months_back
from charts.domain.utils.constants import DEFAULT_TIMEZONE, MONTHLY_ACTIVITY_WINDOW


class MonthlyActivityUsecase(MonthlyActivityService):
    def __init__(self, chart_data_port: ChartDataPort, timezone: str = DEFAULT_TIMEZONE) -> None:
        self._chart_data_port = chart_data_port
        self._zone = ZoneInfo(timezone)

    async def get_monthly_activity(self, chat_id: int) -> list[MonthlyActivity]:
        current = current_month(self._zone)
        since = months_back(current, MONTHLY_ACTIVITY_WINDOW - 1)
        history = await self._chart_data_port.get_chat_monthly_history(chat_id, since)
        counts_by_month = {entry.period_month: entry.message_count for entry in history}

        months = [months_back(current, offset) for offset in range(MONTHLY_ACTIVITY_WINDOW - 1, -1, -1)]
        return [MonthlyActivity(period_month=month, message_count=counts_by_month.get(month, 0)) for month in months]
