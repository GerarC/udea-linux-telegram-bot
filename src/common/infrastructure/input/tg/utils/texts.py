HELP_TEXT = """\
🤖 <b>¿Qué puede hacer este bot?</b>

📰 <b>Noticias de tecnología</b> — <i>cualquiera</i>
Menciona en el chat algo como "noticias de tech", "inteligencia artificial", \
"devops", "kubernetes", "linux", etc. y el bot responde con una noticia. \
Tiene un cooldown por chat entre respuestas.

🧠 <b>/autispuntos +N</b> (o -N) — <i>solo admins del grupo</i>
Responde (reply) al mensaje de la persona a quien le quieres dar o quitar \
Autispuntos. Ej: responder con <code>/autispuntos +3</code>.

🏆 <b>/autisranking</b> — <i>cualquiera</i>
Muestra el ranking de Autispuntos del grupo.

🔍 <b>/ver_autispuntos</b> — <i>cualquiera</i>
Muestra cuántos Autispuntos tienes. Si respondes (reply) al mensaje de otra \
persona, muestra los de ella en vez de los tuyos.

⚔️ <b>/duelo @a @b [puntos] [minutos]</b> — <i>cualquiera</i>
Abre una encuesta 1v1 para decidir quién es más autista. El que tenga más votos \
al cerrar se lleva los Autispuntos indicados (1-20). Dura 10 minutos por defecto, \
máximo 60. Ambos jugadores deben tener @usuario y haber escrito antes en el grupo.

😈 <b>/insultar @usuario</b> — <i>cualquiera</i>
Le manda un insulto random (con cariño) a quien menciones, o responde (reply) \
al mensaje de la persona (el reply tiene prioridad si haces ambas cosas).

🥰 <b>/halagar @usuario</b> — <i>cualquiera</i>
Le manda un halago random a quien menciones, o responde (reply) al mensaje \
de la persona (el reply tiene prioridad si haces ambas cosas).

➕ <b>/agregar_insulto frase</b> / <b>/agregar_halago frase</b> — <i>solo admins del grupo</i>
Agrega un insulto o halago nuevo al banco de frases de este chat, para que \
/insultar y /halagar puedan usarlo.

📢 <b>/mas_desocupados [mes|total]</b> — <i>cualquiera</i>
Top 5 de quienes más mensajes envían. Sin argumento muestra el mes actual (con quién \
subió/bajó frente al mes pasado) y el histórico. <code>mes</code> o <code>total</code> \
muestran solo esa sección.

🐛 <b>/gdb @usuario</b> — <i>cualquiera</i>
Debuguea la existencia de alguien: muestra su información acumulada en el bot \
(Autispuntos, actividad, etc.). Funciona respondiendo (reply) su mensaje o \
mencionándolo (<code>/gdb @usuario</code>) — el reply tiene prioridad si haces \
ambas cosas. El tag por <code>@usuario</code> solo funciona si esa persona ya \
escribió algo en el grupo antes. Sin nada, muestra la tuya.

📊 <b>/stats_grupo</b> — <i>cualquiera</i>
Estadísticas del grupo: mensajes de este mes y de siempre, participantes activos, \
quién más escribió este mes, hora pico y día más activo.

📈 <b>/grafica actividad</b> — <i>cualquiera</i>
Mapa de calor de los últimos 90 días: en qué días y horas se mueve el grupo.

🏆 <b>/grafica top [mes|total]</b> — <i>cualquiera</i>
Top 10 de quienes más mensajes envían este mes, de todo el tiempo, o ambos \
(sin argumento muestra ambos).

📈 <b>/actividad_grupo</b> — <i>cualquiera</i>
Gráfica de mensajes del grupo mes a mes, de los últimos 6 meses.

🗳️ <b>/encuesta pregunta | opción1 | opción2</b> — <i>cualquiera</i>
Crea una encuesta nativa de Telegram (2 a 10 opciones, separadas por <code>|</code>) \
con resultados en vivo. No es anónima: se ve quién votó cada opción.

🔮 <b>/horoscopo signo</b> — <i>cualquiera</i>
Muestra el horóscopo del día (mood, color, número y hora de la suerte, \
compatibilidad) para el signo que indiques. No es aleatorio: es el mismo \
para todos durante el día, y cambia al día siguiente.

📦 <b>/paquete nombre</b> — <i>cualquiera</i>
Busca el paquete en los repositorios de Arch Linux y muestra su descripción, \
versión y repo.

⏰ <b>/recordar mensaje en N min|horas|días</b> — <i>cualquiera</i>
Te manda ese mensaje de vuelta cuando se cumpla el tiempo. Ej: <code>/recordar \
sacar la basura en 30 min</code>, <code>/recordar reunión en 2 horas</code>. \
Sobrevive un reinicio del bot.

🕯️ <b>/confesar texto</b> — <i>cualquiera</i>
Publica una confesión anónima en el grupo (entre 15 y 500 caracteres).

📜 <b>/confesiones</b> — <i>cualquiera</i>
Muestra las últimas confesiones publicadas en el grupo.

🗑️ <b>/borrar_confesion id</b> — <i>solo admins del grupo</i>
Borra la confesión con ese id (el número que aparece junto a "Confesión #id").

❓ <b>/help</b> — <i>cualquiera</i>
Muestra este mensaje.\
"""
