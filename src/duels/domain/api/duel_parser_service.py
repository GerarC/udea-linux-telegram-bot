from typing import Protocol

from duels.domain.model.parsed_duel import ParsedDuel


class DuelParserService(Protocol):
    """Inbound port for the duels feature: parsing/validating /duelo arguments."""

    def parse_duel(self, args: list[str]) -> ParsedDuel:
        """Parses '@a @b <points> [minutes]', raising DuelValidationError if invalid."""
        ...
