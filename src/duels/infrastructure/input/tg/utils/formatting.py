from common.infrastructure.input.tg.display_name import display_name_from_record
from duels.domain.model.duel import Duel
from duels.domain.model.duel_outcome import DuelOutcome
from duels.domain.model.duelist import Duelist
from duels.domain.model.prepared_duel import PreparedDuel


def format_duel_question(prepared: PreparedDuel) -> str:
    return f"¿Quién es más autista? El ganador se lleva +{prepared.points} Autispuntos."


def format_duel_started(duel: Duel, minutes: int) -> str:
    return (
        f"⚔️ Duelo iniciado: {_name(duel.player_a)} vs {_name(duel.player_b)}.\n"
        f"Cierra en {minutes} minutos. El ganador se lleva +{duel.points} Autispuntos."
    )


def format_duel_result(outcome: DuelOutcome, winner_total: int | None = None) -> str:
    player_a = _name(outcome.duel.player_a)
    player_b = _name(outcome.duel.player_b)

    if outcome.is_cancelled:
        return f"⚔️ Duelo cancelado: nadie votó entre {player_a} y {player_b}. No se repartieron Autispuntos."

    if outcome.is_tie:
        return (
            f"⚔️ Empate entre {player_a} y {player_b} "
            f"({outcome.votes_a}-{outcome.votes_b}). Nadie se lleva los +{outcome.duel.points} Autispuntos."
        )

    if outcome.winner is outcome.duel.player_a:
        winner_name, loser_name = player_a, player_b
        winner_votes, loser_votes = outcome.votes_a, outcome.votes_b
    else:
        winner_name, loser_name = player_b, player_a
        winner_votes, loser_votes = outcome.votes_b, outcome.votes_a

    total_text = f" y ahora tiene {winner_total}" if winner_total is not None else ""
    return (
        "⚔️ <b>Duelo resuelto</b>\n\n"
        f"El grupo decidió que {winner_name} es más autista que {loser_name} "
        f"({winner_votes} a {loser_votes}).\n"
        f"{winner_name} se lleva +{outcome.duel.points} Autispuntos{total_text}.\n"
        "No hay trofeo, solo diagnóstico."
    )


def _name(duelist: Duelist) -> str:
    return display_name_from_record(duelist.user_id, duelist.username, duelist.full_name)
