from dataclasses import dataclass


@dataclass(frozen=True)
class Duelist:
    """A resolved group member that can participate in a duel."""

    user_id: int
    username: str
    full_name: str
