import io
import threading
from abc import ABC, abstractmethod

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from charts.domain.spi.chart_renderer_port import ChartRendererPort

# NOTE: single sequential hue (magnitude, one series - no legend needed) and muted
# chart chrome, matching the project's dataviz palette.
BAR_COLOR = "#2a78d6"
SURFACE_COLOR = "#fcfcfb"
PRIMARY_INK = "#0b0b0b"
SECONDARY_INK = "#52514e"
MUTED_INK = "#898781"
GRIDLINE_COLOR = "#e1e0d9"
BASELINE_COLOR = "#c3c2b7"

# NOTE: matplotlib is not thread-safe and PTB runs handlers concurrently. Rendering
# happens through asyncio.to_thread, so this lock serializes the drawing without
# blocking the event loop.
_RENDER_LOCK = threading.Lock()


def new_figure(figsize: tuple[float, float], dpi: int = 160) -> Figure:
    # NOTE: object-oriented API instead of pyplot - each renderer owns its Figure,
    # with no global current-figure state shared between concurrent handlers.
    figure = Figure(figsize=figsize, dpi=dpi, facecolor=SURFACE_COLOR)
    FigureCanvasAgg(figure)
    return figure


class MatplotlibChartRenderer[ChartT](ChartRendererPort[ChartT], ABC):
    """Shared Matplotlib plumbing: subclasses only implement _draw."""

    def render(self, chart: ChartT) -> bytes:
        with _RENDER_LOCK:
            figure = self._draw(chart)
            buffer = io.BytesIO()
            figure.savefig(buffer, format="png", facecolor=figure.get_facecolor())
            return buffer.getvalue()

    @abstractmethod
    def _draw(self, chart: ChartT) -> Figure:
        raise NotImplementedError
