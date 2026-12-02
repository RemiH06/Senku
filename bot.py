import os

import discord
from dotenv import load_dotenv
from openai import APIStatusError, AsyncOpenAI

from commands import ejecutar_comando

# Shhhh. En el contenedor las variables ya vienen del entorno y ganan sobre el archivo.
load_dotenv(".secrets")
discord_token = os.environ["DISCORD_TOKEN"]
modelo = os.getenv("SENKU_MODELO", "principal")
# polymath es el modelo sin rechazos: solo para quien esté en la lista (IDs de Discord separados por comas,
# o * para todos). Esos usuarios lo usan también con !senku.
POLYMATH = "polymath"
usuarios_polymath = {u.strip() for u in os.getenv("SENKU_POLYMATH_USUARIOS", "").split(",") if u.strip()}

# Wicker corta en 1024 fichas a los clientes bajos: pedir respuestas cortas evita que lleguen mochas.
SISTEMA = ("Eres Senku, un bot de Discord curioso y entusiasta de la ciencia. Contesta en el idioma del usuario, "
           "directo y breve: menos de 250 palabras salvo que pidan más. Usa formato de Discord (markdown).")

# Wicker: API compatible con OpenAI delante de los modelos locales. Asíncrono para no congelar a
# Discord mientras la petición espera turno. Sin reintentos: los 429 y 503 traen su Retry-After.
modelos = AsyncOpenAI(
    base_url=os.environ["WICKER_URL"],
    api_key=os.environ["WICKER_KEY"],
    max_retries=0,
    timeout=240,
)

# Cliente de Discord
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# Discord admite 2000 caracteres por mensaje.
LIMITE = 2000


def cuando(error):
    segundos = error.response.headers.get("retry-after", "")
    return f"en {segundos} segundos" if segundos.isdigit() else "en un rato"


def puede_polymath(autor):
    return "*" in usuarios_polymath or str(autor.id) in usuarios_polymath


async def preguntar(prompt, modelo_pedido):
    try:
        respuesta = await modelos.chat.completions.create(
            model=modelo_pedido,
            messages=[{"role": "system", "content": SISTEMA}, {"role": "user", "content": prompt}],
        )
        return respuesta.choices[0].message.content or "No se me ocurrió nada :thinking:"
    except APIStatusError as e:
        if e.status_code == 429:
            return f":hourglass: Ya me hicieron muchas preguntas. Intenta {cuando(e)}."
        if e.status_code == 503:
            # En nivel bajo Wicker no saca un modelo cargado: si otro está en la GPU, también es 503.
            return f":sleeping: El horno está ocupado o apagado. Intenta {cuando(e)}."
        print(f"Wicker respondió {e.status_code}")
        return ":x: Algo falló de mi lado."
    except Exception as e:
        # Solo el tipo: el mensaje de algunas excepciones trae el cuerpo de la petición.
        print(f"Error al hablar con Wicker: {type(e).__name__}")
        return ":x: No pude hablar con el modelo."


@client.event
async def on_ready():
    await client.change_presence(activity=discord.Game("!comandos · modelos locales"))
    print(f"Bot conectado como {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    contenido = message.content.strip()
    if not contenido.startswith("!") or len(contenido) < 2:
        return

    comando, *resto = contenido[1:].split(maxsplit=1)
    comando, args = comando.lower(), resto[0] if resto else ""

    if comando in ("senku", POLYMATH):
        if not args:
            await message.channel.send(f"Pregúntame algo: `!{comando} ¿por qué el cielo es azul?`")
            return
        if comando == POLYMATH and not puede_polymath(message.author):
            await message.channel.send(":lock: `!polymath` es solo para usuarios autorizados.")
            return
        elegido = POLYMATH if comando == POLYMATH or puede_polymath(message.author) else modelo
        async with message.channel.typing():
            reply = await preguntar(args, elegido)
        for i in range(0, len(reply), LIMITE):
            await message.channel.send(reply[i:i + LIMITE])
        return

    respuesta = ejecutar_comando(comando, args, message)
    if isinstance(respuesta, tuple):
        for emoji in respuesta[1]:
            await message.add_reaction(emoji)
    elif respuesta:
        await message.channel.send(respuesta)
    else:
        await message.channel.send("No te entendí we. Prueba `!comandos`.")


# Cmon botsito
client.run(discord_token)
