from points.domain.api.points_award_service import PointsAwardService
from points.domain.spi.points_repository_port import PointsRepositoryPort


class PointsAwardUsecase(PointsAwardService):
    def __init__(self, repository_port: PointsRepositoryPort) -> None:
        self._repository_port = repository_port

    async def award_points(self, chat_id: int, user_id: int, username: str, full_name: str, amount: int) -> int:
        updated = await self._repository_port.add_points(chat_id, user_id, username, full_name, amount)
        return updated.points
