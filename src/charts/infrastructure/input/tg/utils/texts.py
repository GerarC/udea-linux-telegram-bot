from charts.domain.utils.constants import HEATMAP_WINDOW_DAYS

USAGE_TEXT = (
    "Uso:\n"
    f"/grafica actividad — mapa de calor de los últimos {HEATMAP_WINDOW_DAYS} días\n"
    "/grafica top [mes|total] — top 10 de mensajes (sin argumento muestra ambos)"
)

NO_RECENT_ACTIVITY = f"Todavía no hay actividad en los últimos {HEATMAP_WINDOW_DAYS} días."
NO_ACTIVITY = "Todavía no hay actividad registrada en este grupo."
NO_MESSAGES = "Todavía no hay mensajes registrados en este grupo."
