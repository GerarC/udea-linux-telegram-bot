from datetime import datetime

from duels.domain.model.duel import Duel
from duels.domain.model.duelist import Duelist
from duels.domain.spi.duel_repository_port import DuelRepositoryPort


class FakeDuelRepository(DuelRepositoryPort):
    def __init__(self, members: list[Duelist] | None = None) -> None:
        self.members = {m.username.lower(): m for m in members or []}
        self.duels: dict[int, Duel] = {}
        self.finished: dict[int, tuple[int, int, str | None]] = {}
        self._next_id = 1

    async def find_member(self, chat_id: int, username: str) -> Duelist | None:
        return self.members.get(username.lower())

    async def create_duel(
        self,
        chat_id: int,
        message_id: int,
        player_a: Duelist,
        player_b: Duelist,
        points: int,
        ends_at: datetime,
    ) -> Duel | None:
        if any(d.chat_id == chat_id for d in self.duels.values()):
            return None
        duel = Duel(self._next_id, chat_id, message_id, player_a, player_b, points, ends_at)
        self.duels[duel.id] = duel
        self._next_id += 1
        return duel

    async def get_pending(self) -> list[Duel]:
        return sorted(self.duels.values(), key=lambda d: d.ends_at)

    async def finish_duel(self, duel_id: int, votes_a: int, votes_b: int, winner_side: str | None) -> Duel | None:
        duel = self.duels.pop(duel_id, None)
        if duel is None:
            return None
        self.finished[duel_id] = (votes_a, votes_b, winner_side)
        return duel
