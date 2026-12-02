from dataclasses import dataclass
from datetime import datetime

from duels.domain.model.duelist import Duelist


@dataclass(frozen=True)
class PreparedDuel:
    """A duel whose players were resolved and whose end time was computed.

    It exists only between resolving the participants and registering the duel
    (the Telegram poll has to be sent in between, and its message id is needed
    for the registration).
    """

    player_a: Duelist
    player_b: Duelist
    points: int
    minutes: int
    ends_at: datetime
