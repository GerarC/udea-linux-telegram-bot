from typing import Protocol


class PointsAwardService(Protocol):
    """Inbound port for awarding points from a trusted internal flow (e.g. a duel prize).

    Unlike PointsService.grant_points, this is not tied to an admin command: the
    caller is responsible for deciding that the award is legitimate.
    """

    async def award_points(self, chat_id: int, user_id: int, username: str, full_name: str, amount: int) -> int:
        """Adds amount to the user's total and returns the new total."""
        ...
