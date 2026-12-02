from dataclasses import dataclass


@dataclass(frozen=True)
class UserInfoTarget:
    """The user /gdb should inspect, after resolving reply/@username/self."""

    display_name: str
    user_id: int
    username: str
    full_name: str
