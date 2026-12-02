from datetime import date

from matplotlib.figure import Figure

from charts.domain.model.ranked_user import RankedUser
from charts.domain.model.top_ranking import TopRanking
from charts.domain.model.top_scope import TopScope
from charts.domain.utils.constants import MONTH_ABBREVIATIONS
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

_MAX_NAME_LENGTH = 22


def _month_long_label(period_month: date) -> str:
    return f"{MONTH_ABBREVIATIONS[period_month.month - 1]} {period_month.year}"


def _plain_name(user: RankedUser) -> str:
    # NOTE: chart labels are plain text, not Telegram HTML mentions - the caption
    # already tags the winner with display_name_from_record.
    name = f"@{user.username}" if user.username else (user.full_name or f"Usuario {user.user_id}")
    if len(name) <= _MAX_NAME_LENGTH:
        return name
    return f"{name[: _MAX_NAME_LENGTH - 1]}…"


class TopRankingRenderer(MatplotlibChartRenderer[TopRanking]):
    """Strategy: horizontal leaderboards for the month and/or all time."""

    def _draw(self, chart: TopRanking) -> Figure:
        if chart.scope is TopScope.BOTH:
            figure = new_figure((12, 4.8))
            axes = figure.subplots(1, 2)
            panels = [
                (axes[0], chart.monthly, f"Este mes ({_month_long_label(chart.period_month)})"),
                (axes[1], chart.all_time, "Todo el tiempo"),
            ]
        else:
            figure = new_figure((8.5, 4.8))
            ax = figure.add_subplot(111)
            if chart.scope is TopScope.MONTH:
                panels = [(ax, chart.monthly, f"Top desocupados · este mes ({_month_long_label(chart.period_month)})")]
            else:
                panels = [(ax, chart.all_time, "Top desocupados · todo el tiempo")]

        for panel_ax, entries, title in panels:
            self._draw_panel(panel_ax, entries, title)

        figure.tight_layout()
        return figure

    @staticmethod
    def _draw_panel(ax, entries: tuple[RankedUser, ...], title: str) -> None:
        ax.set_facecolor(SURFACE_COLOR)
        ax.set_title(title, color=PRIMARY_INK, fontsize=12, pad=12, loc="left")

        if not entries:
            ax.text(
                0.5,
                0.5,
                "Sin datos",
                transform=ax.transAxes,
                ha="center",
                va="center",
                color=MUTED_INK,
                fontsize=11,
            )
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_visible(False)
            return

        names = [_plain_name(entry) for entry in entries]
        values = [entry.message_count for entry in entries]
        positions = list(range(len(entries)))

        ax.barh(positions, values, color=BAR_COLOR, height=0.62, zorder=3)
        # NOTE: rank #1 on top, like a leaderboard - barh draws y=0 at the bottom.
        ax.invert_yaxis()

        ax.set_yticks(positions)
        ax.set_yticklabels(names, color=SECONDARY_INK, fontsize=9)
        ax.tick_params(axis="y", length=0)
        ax.tick_params(axis="x", colors=MUTED_INK, labelsize=8, length=0)

        max_value = max(values, default=0)
        ax.set_xlim(0, max_value * 1.25 if max_value > 0 else 1)
        for position, value in zip(positions, values, strict=True):
            ax.text(
                value + max_value * 0.02,
                position,
                f"{value:,}",
                va="center",
                ha="left",
                color=SECONDARY_INK,
                fontsize=9,
            )

        ax.xaxis.grid(True, color=GRIDLINE_COLOR, linewidth=1, zorder=0)
        ax.set_axisbelow(True)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_color(BASELINE_COLOR)
