from duels.domain.api.duel_registration_service import DuelRegistrationService
from duels.domain.model.duel import Duel
from duels.domain.model.prepared_duel import PreparedDuel
from duels.domain.spi.duel_repository_port import DuelRepositoryPort


class DuelRegistrationUsecase(DuelRegistrationService):
    def __init__(self, repository_port: DuelRepositoryPort) -> None:
        self._repository_port = repository_port

    async def register_duel(self, chat_id: int, message_id: int, prepared: PreparedDuel) -> Duel | None:
        return await self._repository_port.create_duel(
            chat_id=chat_id,
            message_id=message_id,
            player_a=prepared.player_a,
            player_b=prepared.player_b,
            points=prepared.points,
            ends_at=prepared.ends_at,
        )
