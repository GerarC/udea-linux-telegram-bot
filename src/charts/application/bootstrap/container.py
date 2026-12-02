from dependency_injector import containers, providers

from charts.domain.usecase.heatmap_usecase import HeatmapUsecase
from charts.domain.usecase.monthly_activity_usecase import MonthlyActivityUsecase
from charts.domain.usecase.top_usecase import TopUsecase
from charts.infrastructure.configuration.settings import load_charts_settings
from charts.infrastructure.output.chart.heatmap_renderer import HeatmapRenderer
from charts.infrastructure.output.chart.monthly_activity_renderer import MonthlyActivityRenderer
from charts.infrastructure.output.chart.top_ranking_renderer import TopRankingRenderer
from charts.infrastructure.output.postgres.adapter.chart_data_adapter import PostgresChartDataAdapter

_settings = load_charts_settings()


class ChartsContainer(containers.DeclarativeContainer):
    """Wiring for the read-only charts feature - no tables of its own, no schema resource."""

    pool = providers.Dependency()

    chart_data_port = providers.Singleton(PostgresChartDataAdapter, pool=pool)

    heatmap_usecase = providers.Factory(
        HeatmapUsecase,
        chart_data_port=chart_data_port,
        timezone=_settings.timezone,
    )

    monthly_activity_usecase = providers.Factory(
        MonthlyActivityUsecase,
        chart_data_port=chart_data_port,
        timezone=_settings.timezone,
    )

    top_usecase = providers.Factory(
        TopUsecase,
        chart_data_port=chart_data_port,
        top_limit=_settings.top_limit,
        timezone=_settings.timezone,
    )

    # NOTE: one rendering strategy per chart type - selected by the command and
    # injected as ChartRendererPort[ChartT], so the handler never touches matplotlib.
    heatmap_renderer = providers.Singleton(HeatmapRenderer)
    monthly_activity_renderer = providers.Singleton(MonthlyActivityRenderer)
    top_ranking_renderer = providers.Singleton(TopRankingRenderer)
