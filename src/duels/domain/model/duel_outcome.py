from dataclasses import dataclass

from duels.domain.model.duel import Duel
from duels.domain.model.duelist import Duelist


@dataclass(frozen=True)
class DuelOutcome:
    """Result of resolving a duel: who won and how the group voted."""

    duel: Duel
    winner: Duelist | None
    votes_a: int
    votes_b: int

    @property
    def is_cancelled(self) -> bool:
        return self.votes_a + self.votes_b == 0

    @property
    def is_tie(self) -> bool:
        return self.winner is None and not self.is_cancelled
