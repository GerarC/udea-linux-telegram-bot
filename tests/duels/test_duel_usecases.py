from datetime import UTC, datetime, timedelta

import pytest

from duels.domain.error.duel_validation_error import DuelValidationError
from duels.domain.model.duelist import Duelist
from duels.domain.model.parsed_duel import ParsedDuel
from duels.domain.usecase.duel_preparation_usecase import DuelPreparationUsecase
from duels.domain.usecase.duel_registration_usecase import DuelRegistrationUsecase
from duels.domain.usecase.duel_resolution_usecase import DuelResolutionUsecase
from duels.domain.usecase.pending_duels_usecase import PendingDuelsUsecase
from tests.duels.fakes import FakeDuelRepository

JUAN = Duelist(1, "juan", "Juan")
PEDRO = Duelist(2, "pedro", "Pedro")


def _parsed(a="juan", b="pedro", points=5, minutes=10) -> ParsedDuel:
    return ParsedDuel(a, b, points, minutes)


async def _registered(repo: FakeDuelRepository):
    prepared = await DuelPreparationUsecase(repo).prepare_duel(1, _parsed())
    return await DuelRegistrationUsecase(repo).register_duel(1, 99, prepared)


async def test_prepare_resolves_players_and_end_time():
    repo = FakeDuelRepository([JUAN, PEDRO])

    prepared = await DuelPreparationUsecase(repo).prepare_duel(1, _parsed(minutes=30))

    assert (prepared.player_a, prepared.player_b) == (JUAN, PEDRO)
    expected = datetime.now(UTC) + timedelta(minutes=30)
    assert abs((prepared.ends_at - expected).total_seconds()) < 5


async def test_prepare_fails_when_a_player_is_unknown():
    repo = FakeDuelRepository([JUAN])

    with pytest.raises(DuelValidationError):
        await DuelPreparationUsecase(repo).prepare_duel(1, _parsed())


async def test_prepare_fails_when_both_usernames_are_the_same_user():
    repo = FakeDuelRepository([JUAN])
    repo.members["juanito"] = JUAN

    with pytest.raises(DuelValidationError):
        await DuelPreparationUsecase(repo).prepare_duel(1, _parsed(b="juanito"))


async def test_register_returns_none_when_chat_has_active_duel():
    repo = FakeDuelRepository([JUAN, PEDRO])

    assert await _registered(repo) is not None
    assert await _registered(repo) is None


async def test_pending_lists_active_duels():
    repo = FakeDuelRepository([JUAN, PEDRO])
    duel = await _registered(repo)

    assert await PendingDuelsUsecase(repo).get_pending_duels() == [duel]


@pytest.mark.parametrize(
    ("votes_a", "votes_b", "winner"),
    [(3, 1, JUAN), (1, 3, PEDRO), (2, 2, None), (0, 0, None)],
)
async def test_resolve_picks_winner_by_votes(votes_a, votes_b, winner):
    repo = FakeDuelRepository([JUAN, PEDRO])
    duel = await _registered(repo)

    outcome = await DuelResolutionUsecase(repo).resolve_duel(duel.id, votes_a, votes_b)

    assert outcome.winner == winner
    assert outcome.is_cancelled == (votes_a + votes_b == 0)
    assert outcome.is_tie == (winner is None and votes_a + votes_b > 0)


async def test_resolve_twice_returns_none_so_prize_is_not_awarded_twice():
    repo = FakeDuelRepository([JUAN, PEDRO])
    duel = await _registered(repo)
    usecase = DuelResolutionUsecase(repo)

    assert await usecase.resolve_duel(duel.id, 3, 1) is not None
    assert await usecase.resolve_duel(duel.id, 3, 1) is None
