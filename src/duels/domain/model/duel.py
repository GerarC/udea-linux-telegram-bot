from dataclasses import dataclass
from datetime import datetime

from duels.domain.model.duelist import Duelist


@dataclass(frozen=True)
class Duel:
    """A persisted, still-active duel."""

    id: int
    chat_id: int
    message_id: int
    player_a: Duelist
    player_b: Duelist
    points: int
    ends_at: datetime
