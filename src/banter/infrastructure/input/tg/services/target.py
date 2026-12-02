import html
import logging

from telegram import Message

from banter.domain.api.target_resolver_service import TargetResolverService
from banter.infrastructure.input.tg.dtos.resolved_target import ResolvedTarget
from common.infrastructure.input.tg.display_name import display_name as format_display_name
from common.infrastructure.input.tg.display_name import mention_html
from common.infrastructure.input.tg.mentioned_user import mentioned_user

logger = logging.getLogger(__name__)


async def resolve_target(
    message: Message,
    args: list[str],
    target_resolver_service: TargetResolverService,
) -> ResolvedTarget | None:
    # NOTE: reply-to-message takes priority over a typed @username, since it
    # unambiguously identifies a real Telegram user instead of a lookup that can miss.
    reply_user = message.reply_to_message.from_user if message.reply_to_message else None
    if reply_user is None:
        reply_user = mentioned_user(message)
    if reply_user is not None:
        return ResolvedTarget(
            display_name=format_display_name(reply_user),
            user_id=reply_user.id,
            username=reply_user.username or "",
            full_name=reply_user.full_name,
        )

    if not args:
        return None

    typed_username = " ".join(args).lstrip("@")
    target_id = await target_resolver_service.resolve(message.chat_id, typed_username)
    if target_id is None:
        # NOTE: a lookup miss doesn't fail the command - the insult/halago still goes
        # out using the typed text, it just can't be counted in banter_stats. Without a
        # resolved user_id there's no one to tag, so this falls back to escaped plain text.
        logger.warning(
            "Banter target not found in group_members",
            extra={"event": "banter_target_not_found", "chat_id": message.chat_id, "typed_username": typed_username},
        )
        display_name = html.escape(f"@{typed_username}")
    else:
        display_name = mention_html(target_id, f"@{typed_username}")

    return ResolvedTarget(
        display_name=display_name,
        user_id=target_id,
        username=typed_username,
        full_name="",
    )
