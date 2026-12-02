import pytest

from duels.domain.error.duel_validation_error import DuelValidationError
from duels.domain.usecase.duel_parser_usecase import DuelParserUsecase


def test_parses_players_and_points_with_default_minutes():
    parsed = DuelParserUsecase().parse_duel(["@juan", "@pedro", "10"])

    assert (parsed.player_a_username, parsed.player_b_username) == ("juan", "pedro")
    assert parsed.points == 10
    assert parsed.minutes == 10


def test_parses_explicit_minutes():
    assert DuelParserUsecase().parse_duel(["@a", "@b", "5", "30"]).minutes == 30


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["@a", "@b"],
        ["@a", "b", "5"],
        ["@a", "@a", "5"],
        ["@a", "@A", "5"],
        ["@a", "@b", "0"],
        ["@a", "@b", "21"],
        ["@a", "@b", "x"],
        ["@a", "@b", "5", "0"],
        ["@a", "@b", "5", "61"],
        ["@a", "@b", "5", "10", "extra"],
    ],
)
def test_rejects_invalid_args(args):
    with pytest.raises(DuelValidationError):
        DuelParserUsecase().parse_duel(args)
