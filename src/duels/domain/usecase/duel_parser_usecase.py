from duels.domain.api.duel_parser_service import DuelParserService
from duels.domain.error.duel_validation_error import DuelValidationError
from duels.domain.model.parsed_duel import ParsedDuel
from duels.domain.utils.constants import (
    DEFAULT_DUEL_MINUTES,
    INVALID_MINUTES,
    INVALID_POINTS,
    MAX_DUEL_MINUTES,
    MAX_DUEL_POINTS,
    MIN_DUEL_MINUTES,
    MIN_DUEL_POINTS,
    PLAYERS_REQUIRED,
    SAME_PLAYER,
    USAGE_TEXT,
    USERNAME_PATTERN,
)


class DuelParserUsecase(DuelParserService):
    def parse_duel(self, args: list[str]) -> ParsedDuel:
        if len(args) not in (3, 4):
            raise DuelValidationError(f"{PLAYERS_REQUIRED} {USAGE_TEXT}")

        match_a = USERNAME_PATTERN.match(args[0])
        match_b = USERNAME_PATTERN.match(args[1])
        if match_a is None or match_b is None:
            raise DuelValidationError(f"{PLAYERS_REQUIRED} {USAGE_TEXT}")

        player_a_username = match_a.group(1)
        player_b_username = match_b.group(1)
        if player_a_username.lower() == player_b_username.lower():
            raise DuelValidationError(SAME_PLAYER)

        points = _parse_int(args[2], INVALID_POINTS)
        if not (MIN_DUEL_POINTS <= points <= MAX_DUEL_POINTS):
            raise DuelValidationError(INVALID_POINTS)

        minutes = DEFAULT_DUEL_MINUTES
        if len(args) == 4:
            minutes = _parse_int(args[3], INVALID_MINUTES)
            if not (MIN_DUEL_MINUTES <= minutes <= MAX_DUEL_MINUTES):
                raise DuelValidationError(INVALID_MINUTES)

        return ParsedDuel(
            player_a_username=player_a_username,
            player_b_username=player_b_username,
            points=points,
            minutes=minutes,
        )


def _parse_int(raw: str, error_message: str) -> int:
    try:
        return int(raw)
    except ValueError:
        raise DuelValidationError(error_message) from None
