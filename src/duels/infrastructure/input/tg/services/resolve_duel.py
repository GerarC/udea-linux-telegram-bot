import logging
from typing import Any

from telegram.constants import ParseMode
from telegram.error import TelegramError
from telegram.ext import ContextTypes

from duels.domain.api.duel_resolution_service import DuelResolutionService
from duels.infrastructure.input.tg.utils.formatting import format_duel_result
from points.domain.api.points_award_service import PointsAwardService

logger = logging.getLogger(__name__)


async def resolve_duel(
    context: ContextTypes.DEFAULT_TYPE,
    job_data: dict[Any, Any],
    resolution_service: DuelResolutionService,
    award_service: PointsAwardService,
) -> None:
    duel_id = job_data["duel_id"]
    chat_id = job_data["chat_id"]
    message_id = job_data["message_id"]

    votes_a, votes_b = await _stop_poll(context, chat_id, message_id)
    outcome = await resolution_service.resolve_duel(duel_id, votes_a, votes_b)
    if outcome is None:
        logger.info("Duel already resolved, skipping", extra={"event": "duel_skip", "duel_id": duel_id})
        return

    winner_total = None
    if outcome.winner is not None:
        winner_total = await award_service.award_points(
            chat_id=chat_id,
            user_id=outcome.winner.user_id,
            username=outcome.winner.username,
            full_name=outcome.winner.full_name,
            amount=outcome.duel.points,
        )

    logger.info(
        "Duel resolved",
        extra={
            "event": "duel_resolved",
            "chat_id": chat_id,
            "duel_id": duel_id,
            "votes_a": votes_a,
            "votes_b": votes_b,
            "winner_id": outcome.winner.user_id if outcome.winner is not None else None,
        },
    )

    try:
        await context.bot.send_message(
            chat_id=chat_id,
            text=format_duel_result(outcome, winner_total),
            parse_mode=ParseMode.HTML,
        )
    except TelegramError:
        # NOTE: the prize was already awarded and the duel is finished - a failed
        # announcement must not make the job retry (and risk a duplicate award).
        logger.exception(
            "Could not announce duel result",
            extra={"event": "duel_announcement_failed", "chat_id": chat_id, "duel_id": duel_id},
        )


async def _stop_poll(context: ContextTypes.DEFAULT_TYPE, chat_id: int, message_id: int) -> tuple[int, int]:
    try:
        poll = await context.bot.stop_poll(chat_id=chat_id, message_id=message_id)
    except TelegramError:
        logger.warning(
            "Could not stop duel poll, resolving as cancelled",
            extra={"event": "duel_stop_poll_failed", "chat_id": chat_id, "message_id": message_id},
        )
        return 0, 0

    if len(poll.options) < 2:
        return 0, 0
    return poll.options[0].voter_count, poll.options[1].voter_count
