import html

from activity.domain.model.group_stats import GroupStats
from activity.domain.model.monthly_ranking_entry import MonthlyRankingEntry
from activity.domain.model.user_activity import UserActivity
from activity.domain.utils.constants import WEEKDAY_LABELS
from activity.infrastructure.input.tg.utils.texts import NO_ALL_TIME_RANKING, NO_MONTHLY_RANKING
from common.domain.model.group_stat_line import GroupStatLine
from common.infrastructure.input.tg.display_name import display_name_from_record


def movement_badge(entry: MonthlyRankingEntry) -> str:
    if entry.previous_position is None:
        return "🆕"
    if entry.previous_position > entry.position:
        return "🔼"
    if entry.previous_position < entry.position:
        return "🔽"
    return "➖"


def format_monthly(entries: list[MonthlyRankingEntry]) -> str:
    if not entries:
        return NO_MONTHLY_RANKING

    lines = ["🗓️ <b>Top desocupados del mes</b>", ""]
    for entry in entries:
        name = display_name_from_record(entry.activity.user_id, entry.activity.username, entry.activity.full_name)
        lines.append(f"{entry.position}. {name} — {entry.activity.message_count} mensajes {movement_badge(entry)}")
    return "\n".join(lines)


def format_all_time(entries: list[UserActivity]) -> str:
    if not entries:
        return NO_ALL_TIME_RANKING

    lines = ["🏆 <b>Top desocupados de todo el tiempo</b>", ""]
    for position, entry in enumerate(entries, start=1):
        name = display_name_from_record(entry.user_id, entry.username, entry.full_name)
        lines.append(f"{position}. {name} — {entry.message_count} mensajes")
    return "\n".join(lines)


def _stat_line(label: str, value: str) -> str:
    return f"<b>{label}:</b> {value}"


def _format_extra_line(line: GroupStatLine) -> str:
    value = html.escape(line.value)
    if line.mention is not None:
        value = (
            f"{display_name_from_record(line.mention.user_id, line.mention.username, line.mention.full_name)} {value}"
        )
    return _stat_line(html.escape(line.label), value)


def format_group_stats(stats: GroupStats) -> str:
    lines = [
        "📊 <b>Estadísticas del grupo</b>",
        "",
        _stat_line("Mensajes este mes", f"{stats.messages_this_month:,}"),
        _stat_line("Mensajes en total", f"{stats.messages_all_time:,}"),
        _stat_line("Participantes activos este mes", str(stats.active_participants_this_month)),
    ]

    if stats.top_user_this_month is not None:
        top = stats.top_user_this_month
        name = display_name_from_record(top.user_id, top.username, top.full_name)
        lines.append(_stat_line("Más activo del mes", f"{name} ({top.message_count} mensajes)"))

    if stats.peak_hour is not None:
        lines.append(_stat_line("Hora pico", f"{stats.peak_hour:02d}:00 – {(stats.peak_hour + 1) % 24:02d}:00"))

    if stats.peak_weekday is not None:
        lines.append(_stat_line("Día más activo", WEEKDAY_LABELS[stats.peak_weekday]))

    if stats.extra_lines:
        lines.append("")
        lines.append("<b>Otros datos</b>")
        lines.extend(f"• {_format_extra_line(extra_line)}" for extra_line in stats.extra_lines)

    return "\n".join(lines)
