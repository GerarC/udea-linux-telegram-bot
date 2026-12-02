from typing import Protocol

from duels.domain.model.duel_outcome import DuelOutcome


class DuelResolutionService(Protocol):
    """Inbound port for the duels feature: closing a duel with the poll's final tally."""

    async def resolve_duel(self, duel_id: int, votes_a: int, votes_b: int) -> DuelOutcome | None:
        """Returns None when the duel was already resolved (or doesn't exist)."""
        ...
