from datetime import datetime
from zoneinfo import ZoneInfo

from reminders.domain.utils.constants import TIMEZONE


def format_reminder_confirmation(remind_at: datetime) -> str:
    local_time = remind_at.astimezone(ZoneInfo(TIMEZONE)).strftime("%d/%m %H:%M")
    return f"⏰ Listo, te lo recuerdo el {local_time} (hora Colombia)."
