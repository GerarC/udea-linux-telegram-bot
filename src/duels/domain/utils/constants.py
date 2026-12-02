import re

DEFAULT_DUEL_MINUTES = 10
MIN_DUEL_MINUTES = 1
MAX_DUEL_MINUTES = 60

MIN_DUEL_POINTS = 1
MAX_DUEL_POINTS = 20

# NOTE: intentionally permissive - the real validation is resolving the username
# against group_members. Telegram usernames are ASCII letters, digits and "_".
USERNAME_PATTERN = re.compile(r"^@([A-Za-z0-9_]{1,32})$")

USAGE_TEXT = (
    "Uso: /duelo @jugador1 @jugador2 puntos [minutos]. "
    "Ej: /duelo @juan @pedro 10 30. Puntos entre 1 y 20; minutos entre 1 y 60 "
    "(10 por defecto)."
)

PLAYERS_REQUIRED = "Necesitas mencionar a los dos jugadores con @usuario."
INVALID_POINTS = f"Los puntos deben ser un número entero entre {MIN_DUEL_POINTS} y {MAX_DUEL_POINTS}."
INVALID_MINUTES = f"Los minutos deben ser un número entero entre {MIN_DUEL_MINUTES} y {MAX_DUEL_MINUTES}."
SAME_PLAYER = "No puedes enfrentar a la misma persona consigo misma."
PLAYER_NOT_FOUND = "No encontré a @{username} en el grupo. Debe haber escrito algo antes para poder duelar."
