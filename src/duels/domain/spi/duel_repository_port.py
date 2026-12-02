from datetime import datetime
from typing import Protocol

from duels.domain.model.duel import Duel
from duels.domain.model.duelist import Duelist


class DuelRepositoryPort(Protocol):
    """Outbound port: persists duels and resolves their participants against group_members."""

    async def find_member(self, chat_id: int, username: str) -> Duelist | None:
        """Finds a group member by @username, case-insensitively."""
        ...

    async def create_duel(
        self,
        chat_id: int,
        message_id: int,
        player_a: Duelist,
        player_b: Duelist,
        points: int,
        ends_at: datetime,
    ) -> Duel | None:
        """Returns None when the chat already has an active duel (enforced atomically)."""
        ...

    async def get_pending(self) -> list[Duel]: ...

    async def finish_duel(self, duel_id: int, votes_a: int, votes_b: int, winner_side: str | None) -> Duel | None:
        """Atomically marks an active duel as finished. Returns None if it was already resolved."""
        ...
