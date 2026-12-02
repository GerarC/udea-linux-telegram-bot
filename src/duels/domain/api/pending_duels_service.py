from typing import Protocol

from duels.domain.model.duel import Duel


class PendingDuelsService(Protocol):
    """Inbound port for the duels feature: lists duels still waiting to be resolved."""

    async def get_pending_duels(self) -> list[Duel]: ...
