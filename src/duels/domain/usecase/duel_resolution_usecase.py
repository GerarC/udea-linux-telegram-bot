from duels.domain.api.duel_resolution_service import DuelResolutionService
from duels.domain.model.duel_outcome import DuelOutcome
from duels.domain.spi.duel_repository_port import DuelRepositoryPort


class DuelResolutionUsecase(DuelResolutionService):
    def __init__(self, repository_port: DuelRepositoryPort) -> None:
        self._repository_port = repository_port

    async def resolve_duel(self, duel_id: int, votes_a: int, votes_b: int) -> DuelOutcome | None:
        winner_side = _winner_side(votes_a, votes_b)
        duel = await self._repository_port.finish_duel(duel_id, votes_a, votes_b, winner_side)
        if duel is None:
            return None

        winner = None
        if winner_side == "a":
            winner = duel.player_a
        elif winner_side == "b":
            winner = duel.player_b

        return DuelOutcome(duel=duel, winner=winner, votes_a=votes_a, votes_b=votes_b)


def _winner_side(votes_a: int, votes_b: int) -> str | None:
    if votes_a > votes_b:
        return "a"
    if votes_b > votes_a:
        return "b"
    return None
