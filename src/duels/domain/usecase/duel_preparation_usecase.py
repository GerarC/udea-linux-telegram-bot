from datetime import UTC, datetime, timedelta

from duels.domain.api.duel_preparation_service import DuelPreparationService
from duels.domain.error.duel_validation_error import DuelValidationError
from duels.domain.model.parsed_duel import ParsedDuel
from duels.domain.model.prepared_duel import PreparedDuel
from duels.domain.spi.duel_repository_port import DuelRepositoryPort
from duels.domain.utils.constants import PLAYER_NOT_FOUND, SAME_PLAYER


class DuelPreparationUsecase(DuelPreparationService):
    def __init__(self, repository_port: DuelRepositoryPort) -> None:
        self._repository_port = repository_port

    async def prepare_duel(self, chat_id: int, parsed: ParsedDuel) -> PreparedDuel:
        player_a = await self._repository_port.find_member(chat_id, parsed.player_a_username)
        if player_a is None:
            raise DuelValidationError(PLAYER_NOT_FOUND.format(username=parsed.player_a_username))

        player_b = await self._repository_port.find_member(chat_id, parsed.player_b_username)
        if player_b is None:
            raise DuelValidationError(PLAYER_NOT_FOUND.format(username=parsed.player_b_username))

        if player_a.user_id == player_b.user_id:
            raise DuelValidationError(SAME_PLAYER)

        return PreparedDuel(
            player_a=player_a,
            player_b=player_b,
            points=parsed.points,
            minutes=parsed.minutes,
            ends_at=datetime.now(UTC) + timedelta(minutes=parsed.minutes),
        )
