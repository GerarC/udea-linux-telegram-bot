from dataclasses import dataclass


@dataclass(frozen=True)
class ResolvedTarget:
    """A banter target after resolving reply/@username/typed text."""

    display_name: str
    user_id: int | None
    username: str
    full_name: str
