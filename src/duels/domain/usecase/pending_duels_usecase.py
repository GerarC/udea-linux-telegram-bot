from duels.domain.api.pending_duels_service import PendingDuelsService
from duels.domain.model.duel import Duel
from duels.domain.spi.duel_repository_port import DuelRepositoryPort


class PendingDuelsUsecase(PendingDuelsService):
    def __init__(self, repository_port: DuelRepositoryPort) -> None:
        self._repository_port = repository_port

    async def get_pending_duels(self) -> list[Duel]:
        return await self._repository_port.get_pending()
