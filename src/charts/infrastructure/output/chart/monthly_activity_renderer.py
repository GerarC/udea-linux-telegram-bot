from matplotlib.figure import Figure

from charts.domain.model.monthly_activity import MonthlyActivity
from charts.domain.utils.constants import MONTH_ABBREVIATIONS, MONTHLY_ACTIVITY_WINDOW
from charts.infrastructure.output.chart.base import (
    BAR_COLOR,
    BASELINE_COLOR,
    GRIDLINE_COLOR,
    MUTED_INK,
    PRIMARY_INK,
    SECONDARY_INK,
    SURFACE_COLOR,
    MatplotlibChartRenderer,
    new_figure,
)


class MonthlyActivityRenderer(MatplotlibChartRenderer[list[MonthlyActivity]]):
    """Strategy: monthly message totals as vertical bars."""

    def _draw(self, chart: list[MonthlyActivity]) -> Figure:
        labels = [
            f"{MONTH_ABBREVIATIONS[entry.period_month.month - 1]} {entry.period_month.year % 100:02d}"
            for entry in chart
        ]
        values = [entry.message_count for entry in chart]
        if labels:
            # NOTE: the usecase always ends the series on the current (incomplete) month.
            labels[-1] = f"{labels[-1]}*"

        figure = new_figure((7, 4))
        ax = figure.add_subplot(111)
        ax.set_facecolor(SURFACE_COLOR)

        # NOTE: width < 1 leaves air around each bar instead of filling the slot.
        bars = ax.bar(labels, values, width=0.5, color=BAR_COLOR, zorder=3)

        max_value = max(values, default=0)
        headroom = max(max_value * 0.15, 1)
        ax.set_ylim(0, max_value + headroom)

        for bar, value in zip(bars, values, strict=True):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + headroom * 0.1,
                f"{value:,}",
                ha="center",
                va="bottom",
                color=SECONDARY_INK,
                fontsize=10,
            )

        ax.set_title(
            f"Actividad del grupo — últimos {MONTHLY_ACTIVITY_WINDOW} meses (* mes en curso)",
            color=PRIMARY_INK,
            fontsize=13,
            pad=16,
            loc="left",
        )

        ax.tick_params(axis="x", colors=MUTED_INK, labelsize=10, length=0)
        ax.tick_params(axis="y", colors=MUTED_INK, labelsize=9, length=0)
        ax.yaxis.set_visible(max_value > 0)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_color(BASELINE_COLOR)

        ax.yaxis.grid(True, color=GRIDLINE_COLOR, linewidth=1, zorder=0)
        ax.set_axisbelow(True)

        figure.tight_layout()
        return figure
