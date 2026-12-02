from typing import Protocol


class ChartRendererPort[ChartT](Protocol):
    """Outbound port: turns one chart read model into a PNG image."""

    def render(self, chart: ChartT) -> bytes:
        """Renders the chart and returns the PNG bytes."""
        ...
