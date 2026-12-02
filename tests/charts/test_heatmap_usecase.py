from datetime import date

import charts.domain.usecase.heatmap_usecase as heatmap_usecase_module
from charts.domain.model.activity_heatmap import HeatmapCell
from charts.domain.model.daily_activity import DailyActivity
from charts.domain.usecase.heatmap_usecase import HeatmapUsecase
from tests.charts.fakes import FakeChartDataPort


def _cells_by_weekday_and_hour(heatmap) -> dict[tuple[int, int], int]:
    return {(cell.weekday, cell.hour): cell.message_count for cell in heatmap.cells}


async def test_builds_a_zero_filled_weekday_hour_grid(monkeypatch):
    monkeypatch.setattr(heatmap_usecase_module, "today_in", lambda zone: date(2026, 12, 1))
    port = FakeChartDataPort(
        daily_activity=[
            DailyActivity(activity_date=date(2026, 11, 30), hour=21, message_count=5),  # Monday
            DailyActivity(activity_date=date(2026, 11, 23), hour=21, message_count=3),  # Monday
            DailyActivity(activity_date=date(2026, 12, 1), hour=9, message_count=2),  # Tuesday
        ]
    )
    usecase = HeatmapUsecase(chart_data_port=port, timezone="America/Bogota")

    heatmap = await usecase.get_heatmap(chat_id=1)

    cells = _cells_by_weekday_and_hour(heatmap)
    assert heatmap.start_date == date(2026, 9, 3)
    assert heatmap.end_date == date(2026, 12, 1)
    assert len(heatmap.cells) == 168
    assert cells[(0, 21)] == 8
    assert cells[(1, 9)] == 2
    assert cells[(3, 3)] == 0
    assert heatmap.active_days == 3
    assert heatmap.total_messages == 10
    assert heatmap.peak == HeatmapCell(weekday=0, hour=21, message_count=8)
    assert port.calls == [("daily_activity", 1, date(2026, 9, 3))]


async def test_ignores_rows_outside_the_window(monkeypatch):
    monkeypatch.setattr(heatmap_usecase_module, "today_in", lambda zone: date(2026, 12, 1))
    port = FakeChartDataPort(
        daily_activity=[
            DailyActivity(activity_date=date(2026, 9, 2), hour=12, message_count=99),  # day before window
            DailyActivity(activity_date=date(2026, 11, 15), hour=12, message_count=4),  # Sunday, in window
            DailyActivity(activity_date=date(2026, 12, 2), hour=12, message_count=50),  # day after window
        ]
    )
    usecase = HeatmapUsecase(chart_data_port=port)

    heatmap = await usecase.get_heatmap(chat_id=1)

    assert heatmap.total_messages == 4
    assert heatmap.active_days == 1
    assert heatmap.peak == HeatmapCell(weekday=6, hour=12, message_count=4)


async def test_empty_activity_returns_all_zero_cells_and_no_peak(monkeypatch):
    monkeypatch.setattr(heatmap_usecase_module, "today_in", lambda zone: date(2026, 1, 1))
    usecase = HeatmapUsecase(chart_data_port=FakeChartDataPort())

    heatmap = await usecase.get_heatmap(chat_id=1)

    assert len(heatmap.cells) == 168
    assert all(cell.message_count == 0 for cell in heatmap.cells)
    assert heatmap.active_days == 0
    assert heatmap.total_messages == 0
    assert heatmap.peak is None
