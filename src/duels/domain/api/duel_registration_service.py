from typing import Protocol

from duels.domain.model.duel import Duel
from duels.domain.model.prepared_duel import PreparedDuel


class DuelRegistrationService(Protocol):
    """Inbound port for the duels feature: persisting a duel once its poll exists."""

    async def register_duel(self, chat_id: int, message_id: int, prepared: PreparedDuel) -> Duel | None:
        """Returns None when the chat already has an active duel."""
        ...
