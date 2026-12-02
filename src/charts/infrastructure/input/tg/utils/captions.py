from charts.domain.model.activity_heatmap import ActivityHeatmap
from charts.domain.model.ranked_user import RankedUser
from charts.domain.model.top_ranking import TopRanking
from charts.domain.utils.constants import HEATMAP_WINDOW_DAYS, WEEKDAY_LABELS
from common.infrastructure.input.tg.display_name import display_name_from_record


def mention(user: RankedUser) -> str:
    return display_name_from_record(user.user_id, user.username, user.full_name)


def heatmap_caption(heatmap: ActivityHeatmap) -> str:
    peak = heatmap.peak
    if peak is None:
        return f"🗓️ Actividad por hora y día · últimos {HEATMAP_WINDOW_DAYS} días"
    return (
        f"🗓️ <b>Actividad por hora y día</b> · últimos {HEATMAP_WINDOW_DAYS} días\n"
        f"Hora pico: {WEEKDAY_LABELS[peak.weekday].lower()} {peak.hour:02d}:00 · "
        f"{peak.message_count:,} mensajes · {heatmap.active_days} días con actividad"
    )


def top_caption(ranking: TopRanking) -> str:
    parts = []
    if ranking.monthly:
        top = ranking.monthly[0]
        parts.append(f"Este mes: {mention(top)} ({top.message_count:,})")
    if ranking.all_time:
        top = ranking.all_time[0]
        parts.append(f"Todo el tiempo: {mention(top)} ({top.message_count:,})")
    return "🏆 <b>Top desocupados</b>\n" + " · ".join(parts)
