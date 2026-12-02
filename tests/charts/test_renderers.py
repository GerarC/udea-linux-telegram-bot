from datetime import date

from charts.domain.model.activity_heatmap import ActivityHeatmap, HeatmapCell
from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.model.ranked_user import RankedUser
from charts.domain.model.top_ranking import TopRanking
from charts.domain.model.top_scope import TopScope
from charts.infrastructure.output.chart.heatmap_renderer import HeatmapRenderer
from charts.infrastructure.output.chart.monthly_activity_renderer import MonthlyActivityRenderer
from charts.infrastructure.output.chart.top_ranking_renderer import TopRankingRenderer

_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _heatmap(message_count: int = 0) -> ActivityHeatmap:
    cells = tuple(
        HeatmapCell(weekday=weekday, hour=hour, message_count=message_count)
        for weekday in range(7)
        for hour in range(24)
    )
    peak = HeatmapCell(weekday=0, hour=21, message_count=message_count) if message_count else None
    return ActivityHeatmap(
        start_date=date(2026, 9, 3),
        end_date=date(2026, 12, 1),
        cells=cells,
        active_days=1 if message_count else 0,
        total_messages=168 * message_count,
        peak=peak,
    )


def _ranking(scope: TopScope) -> TopRanking:
    monthly = (RankedUser(user_id=1, username="ana", full_name="", message_count=42),)
    all_time = (RankedUser(user_id=2, username="", full_name="Bruno", message_count=420),)
    return TopRanking(scope=scope, period_month=date(2026, 12, 1), monthly=monthly, all_time=all_time)


def test_heatmap_renderer_returns_png_bytes():
    assert HeatmapRenderer().render(_heatmap(message_count=3)).startswith(_PNG_SIGNATURE)


def test_monthly_activity_renderer_returns_png_bytes():
    history = [MonthlyActivity(period_month=date(2026, month, 1), message_count=month * 10) for month in range(7, 13)]

    assert MonthlyActivityRenderer().render(history).startswith(_PNG_SIGNATURE)


def test_monthly_activity_renderer_handles_empty_history():
    assert MonthlyActivityRenderer().render([]).startswith(_PNG_SIGNATURE)


def test_top_ranking_renderer_returns_png_bytes_for_every_scope():
    renderer = TopRankingRenderer()

    for scope in (TopScope.BOTH, TopScope.MONTH, TopScope.ALL_TIME):
        assert renderer.render(_ranking(scope)).startswith(_PNG_SIGNATURE)


def test_top_ranking_renderer_handles_empty_panels():
    ranking = TopRanking(scope=TopScope.BOTH, period_month=date(2026, 12, 1), monthly=(), all_time=())

    assert TopRankingRenderer().render(ranking).startswith(_PNG_SIGNATURE)
