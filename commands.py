import random

# Comandos sin modelo: contestan al instante y no gastan turno en Wicker.
# Cada uno recibe el texto tras el comando y el mensaje de Discord; devuelve el texto a mandar,
# o una tupla ("reaccion", [emojis]) para reaccionar al mensaje en vez de contestar.

BOLA = [
    "Sí, 10 billones por ciento.", "Definitivamente no.", "Los datos dicen que sí.",
    "Falta evidencia, repite el experimento.", "Ni la ciencia lo sabe todavía.", "Probablemente.",
    "Lo dudo mucho.", "Pregúntame después de la cosecha.", "Sin duda.", "Ni lo pienses.",
]

SALUDOS = ["¡Hola! ¿Cómo estás?", "¡Qué onda!", "Buenas, ¿qué vamos a construir hoy?", "¡Hey! Aquí andamos."]


def _nombre(mensaje):
    return mensaje.author.display_name


def _objetivo(mensaje, args):
    """La primera mención, o el texto que pusieron, o quien escribió."""
    if mensaje.mentions:
        return mensaje.mentions[0].display_name
    return args or _nombre(mensaje)


def dado(args, _mensaje):
    lados = int(args) if args.isdigit() and 2 <= int(args) <= 1000 else 6
    return f":game_die: d{lados}: **{random.randint(1, lados)}**"


def elige(args, _mensaje):
    opciones = [o.strip() for o in args.replace(",", "|").split("|") if o.strip()]
    if len(opciones) < 2:
        return "Dame al menos dos opciones: `!elige pizza | tacos | sushi`"
    return f":point_right: {random.choice(opciones)}"


COMANDOS = {
    "hola": ("Saludar", lambda a, m: random.choice(SALUDOS)),
    "info": ("Quién soy", lambda a, m: (
        "Soy Senku, un bot que contesta con modelos locales que corren en casa, a través de Wicker. "
        "Nada pasa por servicios de terceros. Usa `!senku <pregunta>`.")),
    "ping": ("Ver si estoy vivo", lambda a, m: ":ping_pong: ¡Pong!"),
    "dado": ("Tirar un dado: `!dado 20`", dado),
    "moneda": ("Águila o sol", lambda a, m: f":coin: {random.choice(['Águila', 'Sol'])}"),
    "bola": ("Bola 8: `!bola ¿pasaré el examen?`", lambda a, m: f":8ball: {random.choice(BOLA)}"),
    "elige": ("Elegir entre opciones: `!elige a | b | c`", elige),
    "abrazo": ("Abrazar a alguien: `!abrazo @alguien`", lambda a, m: f":people_hugging: {_nombre(m)} abraza a {_objetivo(m, a)}"),
    "choca": ("Chocar los cinco: `!choca @alguien`", lambda a, m: f":raised_hand: {_nombre(m)} choca los cinco con {_objetivo(m, a)}"),
    "f": ("Presentar respetos", lambda a, m: f":regional_indicator_f: {_nombre(m)} presenta sus respetos" + (f" a {a}" if a else "")),
    "aplausos": ("Reaccionar con aplausos", lambda a, m: ("reaccion", ["👏", "🎉", "🔥"])),
    "ciencia": ("Lo de siempre", lambda a, m: "Esto es emocionante como 10 billones por ciento. :test_tube:"),
}

ALIAS = {"hi": "hola", "commands": "comandos", "help": "ayuda", "roll": "dado", "coin": "moneda",
         "8ball": "bola", "choose": "elige", "hug": "abrazo"}


def get_comandos():
    lineas = ["• `!senku <mensaje>` – Preguntarme algo (modelo local)",
              "• `!polymath <mensaje>` – Preguntarle al modelo sin filtros (solo usuarios autorizados)"]
    lineas += [f"• `!{cmd}` – {desc}" for cmd, (desc, _) in COMANDOS.items()]
    return "\n".join(lineas)


def ejecutar_comando(nombre, args, mensaje):
    """Respuesta del comando, o None si no existe."""
    nombre = ALIAS.get(nombre, nombre)
    if nombre in ("comandos", "ayuda"):
        return f"📋 **Comandos:**\n{get_comandos()}"
    if nombre in COMANDOS:
        return COMANDOS[nombre][1](args, mensaje)
    return None
