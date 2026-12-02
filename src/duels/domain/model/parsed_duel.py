from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedDuel:
    """Raw /duelo arguments after parsing, before resolving the players against the group."""

    player_a_username: str
    player_b_username: str
    points: int
    minutes: int
