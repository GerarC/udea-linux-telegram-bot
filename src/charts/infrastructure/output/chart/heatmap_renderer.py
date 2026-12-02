from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle

from charts.domain.model.activity_heatmap import ActivityHeatmap
from charts.domain.utils.constants import HEATMAP_WINDOW_DAYS, WEEKDAY_SHORT_LABELS
from charts.infrastructure.output.chart.base import (
    MUTED_INK,
    PRIMARY_INK,
    SECONDARY_INK,
    SURFACE_COLOR,
    MatplotlibChartRenderer,
    new_figure,
)

_HEATMAP_CMAP = LinearSegmentedColormap.from_list(
    "activity_heatmap", ["#f3f7fc", "#c9ddf4", "#6aa5e0", "#2a78d6", "#0d3c6e"]
)


class HeatmapRenderer(MatplotlibChartRenderer[ActivityHeatmap]):
    """Strategy: messages by weekday and hour as a 7x24 heatmap."""

    def _draw(self, chart: ActivityHeatmap) -> Figure:
        matrix = [[0] * 24 for _ in range(7)]
        for cell in chart.cells:
            matrix[cell.weekday][cell.hour] = cell.message_count
        max_value = max((cell.message_count for cell in chart.cells), default=0)

        figure = new_figure((10, 4.4))
        ax = figure.add_subplot(111)
        ax.set_facecolor(SURFACE_COLOR)

        image = ax.imshow(
            matrix,
            aspect="auto",
            interpolation="nearest",
            cmap=_HEATMAP_CMAP,
            vmin=0,
            vmax=max(max_value, 1),
        )

        ax.set_xticks(range(0, 24, 3))
        ax.set_xticklabels([f"{hour:02d}" for hour in range(0, 24, 3)])
        ax.set_yticks(range(7))
        ax.set_yticklabels(WEEKDAY_SHORT_LABELS)
        ax.tick_params(axis="both", colors=MUTED_INK, labelsize=9, length=0)

        # NOTE: thin surface-colored gridlines separate cells without adding
        # another visual encoding on top of color intensity.
        ax.set_xticks([hour - 0.5 for hour in range(1, 24)], minor=True)
        ax.set_yticks([weekday - 0.5 for weekday in range(1, 7)], minor=True)
        ax.grid(which="minor", color=SURFACE_COLOR, linewidth=1.4)
        ax.tick_params(which="minor", length=0)

        for spine in ax.spines.values():
            spine.set_visible(False)

        if chart.peak is not None and chart.peak.message_count > 0:
            ax.add_patch(
                Rectangle(
                    (chart.peak.hour - 0.5, chart.peak.weekday - 0.5),
                    1,
                    1,
                    fill=False,
                    edgecolor=PRIMARY_INK,
                    linewidth=1.6,
                    zorder=4,
                )
            )

        colorbar = figure.colorbar(image, ax=ax, fraction=0.025, pad=0.015)
        colorbar.set_label("mensajes", color=SECONDARY_INK, fontsize=9)
        colorbar.ax.tick_params(colors=MUTED_INK, labelsize=8)
        colorbar.outline.set_visible(False)

        ax.set_title(
            f"Actividad por hora y día · últimos {HEATMAP_WINDOW_DAYS} días",
            color=PRIMARY_INK,
            fontsize=13,
            pad=14,
            loc="left",
        )

        figure.tight_layout()
        return figure
