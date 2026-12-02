from charts.infrastructure.input.tg.dtos.subcommand import SubcommandHandler
from charts.infrastructure.input.tg.services.grafica_actividad import grafica_actividad
from charts.infrastructure.input.tg.services.grafica_top import grafica_top

# NOTE: one function strategy per subcommand - adding a new chart is one function
# plus one entry here, not another branch inside grafica_command.
SUBCOMMANDS: dict[str, SubcommandHandler] = {
    "actividad": grafica_actividad,
    "top": grafica_top,
}
