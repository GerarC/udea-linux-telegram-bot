from datetime import UTC, datetime

from dotenv import load_dotenv

load_dotenv()

from telegram import Update

from common.application.bootstrap.container import ApplicationContainer
from common.infrastructure.configuration.logging_config import setup_logging
from common.infrastructure.configuration.settings import load_settings
from common.infrastructure.input.tg.bot import build_application, register_commands
from duels.infrastructure.input.tg.job_handler import resolve_duel_job
from reminders.infrastructure.input.tg.job_handler import fire_reminder_job


def main() -> None:
    settings = load_settings()
    setup_logging(settings.log_level)

    container = ApplicationContainer()
    container.wire(
        modules=[
            "news.infrastructure.input.tg.msg_handler",
            "points.infrastructure.input.tg.msg_handler",
            "banter.infrastructure.input.tg.msg_handler",
            "activity.infrastructure.input.tg.msg_handler",
            "charts.infrastructure.input.tg.msg_handler",
            "duels.infrastructure.input.tg.msg_handler",
            "duels.infrastructure.input.tg.job_handler",
            "user_info.infrastructure.input.tg.msg_handler",
            "polls.infrastructure.input.tg.msg_handler",
            "horoscope.infrastructure.input.tg.msg_handler",
            "package_info.infrastructure.input.tg.msg_handler",
            "reminders.infrastructure.input.tg.msg_handler",
            "reminders.infrastructure.input.tg.job_handler",
            "confessions.infrastructure.input.tg.msg_handler",
        ]
    )

    async def _reschedule_pending_reminders(application) -> None:
        # NOTE: JobQueue is in-memory only, but Fly.io's filesystem is ephemeral -
        # every reminder still pending in Postgres must be re-armed on every restart.
        pending_reminders_usecase = await container.reminders.pending_reminders_usecase()
        pending = await pending_reminders_usecase.get_pending_reminders()
        now = datetime.now(UTC)
        for reminder in pending:
            delay_seconds = max((reminder.remind_at - now).total_seconds(), 0)
            application.job_queue.run_once(
                fire_reminder_job,
                when=delay_seconds,
                data={"reminder_id": reminder.id},
                name=f"reminder:{reminder.id}",
            )

    async def _reschedule_pending_duels(application) -> None:
        # NOTE: same as reminders - JobQueue is in-memory only, so every duel still
        # active in Postgres must be re-armed on every restart (Fly.io filesystem is
        # ephemeral). If the deadline already passed while the bot was down, it
        # resolves immediately.
        pending_duels_usecase = await container.duels.pending_duels_usecase()
        pending = await pending_duels_usecase.get_pending_duels()
        now = datetime.now(UTC)
        for duel in pending:
            delay_seconds = max((duel.ends_at - now).total_seconds(), 0)
            application.job_queue.run_once(
                resolve_duel_job,
                when=delay_seconds,
                data={"duel_id": duel.id, "chat_id": duel.chat_id, "message_id": duel.message_id},
                name=f"duel:{duel.id}",
            )

    async def on_startup(application) -> None:
        # NOTE: dependency-injector's stubs type init_resources()/shutdown_resources()
        # as returning None instead of an awaitable, even though they're async here
        # (the container has async Resource providers) - a stub gap, not a real issue.
        await container.init_resources()  # pyright: ignore[reportGeneralTypeIssues]
        await register_commands(application)
        await _reschedule_pending_reminders(application)
        await _reschedule_pending_duels(application)

    async def on_shutdown(_app) -> None:
        await container.shutdown_resources()  # pyright: ignore[reportGeneralTypeIssues]

    app = build_application(settings.telegram_bot_token, post_init=on_startup, post_shutdown=on_shutdown)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
