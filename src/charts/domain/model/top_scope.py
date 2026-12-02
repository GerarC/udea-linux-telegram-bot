from enum import Enum


class TopScope(Enum):
    """Which ranking panels /grafica top should include."""

    MONTH = "mes"
    ALL_TIME = "total"
    BOTH = "ambos"
