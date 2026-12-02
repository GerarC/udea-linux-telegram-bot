import html

from common.infrastructure.input.tg.display_name import display_name_from_record
from points.domain.model.grant_result import GrantResult
from points.domain.model.ranking_entry import RankingEntry

RANK_EMOJI_LEVELS = ("🧠🧠🧠", "🧠🧠", "🧠")


def format_ranking(ranking: list[RankingEntry]) -> str:
    lines = ["🏆 <b>Ranking de Autismo del grupo</b>", ""]
    for position, entry in enumerate(ranking, start=1):
        badge = RANK_EMOJI_LEVELS[position - 1] if position <= len(RANK_EMOJI_LEVELS) else ""
        user_points = entry.user_points
        name = display_name_from_record(user_points.user_id, user_points.username, user_points.full_name)
        level = html.escape(entry.level_label)
        line = f"{position}. {name} — {user_points.points} Autispuntos ({level})"
        lines.append(f"{line} {badge}".rstrip())
    return "\n".join(lines)


def format_grant_result(granter_name: str, target_name: str, amount: int, result: GrantResult) -> str:
    verb = "le ha otorgado" if amount >= 0 else "le ha quitado"
    amount_text = f"+{amount}" if amount >= 0 else str(abs(amount))
    return (
        f"🧠 {granter_name} {verb} {amount_text} Autispuntos a {target_name}.\n\n"
        f"{target_name} ahora tiene {result.target.points} Autispuntos.\n"
        f"Nivel de autismo: {html.escape(result.level_label)}.\n\n"
        f"{format_ranking(result.ranking)}"
    )


def format_user_points(name: str, entry: RankingEntry) -> str:
    level = html.escape(entry.level_label)
    return f"{name} tiene {entry.user_points.points} Autispuntos.\nNivel de autismo: {level}."
