from typing import Protocol

from duels.domain.model.parsed_duel import ParsedDuel
from duels.domain.model.prepared_duel import PreparedDuel


class DuelPreparationService(Protocol):
    """Inbound port for the duels feature: resolving players and computing the end time."""

    async def prepare_duel(self, chat_id: int, parsed: ParsedDuel) -> PreparedDuel:
        """Resolves both @usernames against group_members, raising DuelValidationError if they can't duel."""
        ...
