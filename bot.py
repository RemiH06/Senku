import os

import discord
from dotenv import load_dotenv
from openai import APIStatusError, AsyncOpenAI

from commands import ejecutar_comando, get_comandos

# Shhhh. En el contenedor las variables ya vienen del entorno y ganan sobre el archivo.
load_dotenv(".secrets")
discord_token = os.environ["DISCORD_TOKEN"]
modelo = os.getenv("SENKU_MODELO", "principal")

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


async def preguntar(prompt):
    try:
        respuesta = await modelos.chat.completions.create(
            model=modelo, messages=[{"role": "user", "content": prompt}]
        )
        return respuesta.choices[0].message.content or "No se me ocurrió nada :thinking:"
    except APIStatusError as e:
        if e.status_code == 429:
            return f":hourglass: Ya me hicieron muchas preguntas. Intenta {cuando(e)}."
        if e.status_code == 503:
            return f":sleeping: El horno no está disponible. Intenta {cuando(e)}."
        print(f"Wicker respondió {e.status_code}")
        return ":x: Algo falló de mi lado."
    except Exception as e:
        # Solo el tipo: el mensaje de algunas excepciones trae el cuerpo de la petición.
        print(f"Error al hablar con Wicker: {type(e).__name__}")
        return ":x: No pude hablar con el modelo."


@client.event
async def on_ready():
    print(f"Bot conectado como {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    contenido = message.content.strip()

    if contenido.startswith("!senku "):
        prompt = contenido[len("!senku "):]
        async with message.channel.typing():
            reply = await preguntar(prompt)
        for i in range(0, len(reply), LIMITE):
            await message.channel.send(reply[i:i + LIMITE])
        return

    # Otros comandos
    if contenido.startswith("!"):
        comando = contenido[1:].strip().lower()

        if comando == "comandos":
            await message.channel.send(f"📋 **Lista de comandos:**\n{get_comandos()}")
        else:
            respuesta = ejecutar_comando(comando)
            if respuesta:
                await message.channel.send(respuesta)
            else:
                await message.channel.send("No te entendí we")


# Cmon botsito
client.run(discord_token)
