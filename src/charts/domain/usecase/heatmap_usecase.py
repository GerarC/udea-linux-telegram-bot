from datetime import timedelta
from zoneinfo import ZoneInfo

from charts.domain.api.activity_heatmap_service import ActivityHeatmapService
from charts.domain.model.activity_heatmap import ActivityHeatmap, HeatmapCell
from charts.domain.spi.chart_data_port import ChartDataPort
from charts.domain.utils.clock import today_in
from charts.domain.utils.constants import DEFAULT_TIMEZONE, HEATMAP_WINDOW_DAYS

_WEEKDAYS = 7
_HOURS = 24


class HeatmapUsecase(ActivityHeatmapService):
    def __init__(self, chart_data_port: ChartDataPort, timezone: str = DEFAULT_TIMEZONE) -> None:
        self._chart_data_port = chart_data_port
        self._zone = ZoneInfo(timezone)

    async def get_heatmap(self, chat_id: int) -> ActivityHeatmap:
        end_date = today_in(self._zone)
        start_date = end_date - timedelta(days=HEATMAP_WINDOW_DAYS - 1)
        daily = await self._chart_data_port.get_daily_activity(chat_id, start_date)

        totals = [[0] * _HOURS for _ in range(_WEEKDAYS)]
        active_dates = set()
        total_messages = 0
        for entry in daily:
            # NOTE: the query already filters by date; this keeps the domain honest if
            # a fake/another adapter returns rows outside the requested window.
            if not start_date <= entry.activity_date <= end_date:
                continue
            totals[entry.activity_date.weekday()][entry.hour] += entry.message_count
            if entry.message_count > 0:
                active_dates.add(entry.activity_date)
                total_messages += entry.message_count

        # NOTE: zero-fill all 168 cells so the renderer always gets a complete grid and
        # empty weekday/hour slots don't disappear from the heatmap.
        cells = tuple(
            HeatmapCell(weekday=weekday, hour=hour, message_count=totals[weekday][hour])
            for weekday in range(_WEEKDAYS)
            for hour in range(_HOURS)
        )
        peak = max(cells, key=lambda cell: cell.message_count) if total_messages else None

        return ActivityHeatmap(
            start_date=start_date,
            end_date=end_date,
            cells=cells,
            active_days=len(active_dates),
            total_messages=total_messages,
            peak=peak,
        )
