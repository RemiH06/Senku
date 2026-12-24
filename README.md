![Made with Python](https://raw.githubusercontent.com/RemiH06/ReadMyWidgets/main/badges/made-with-python.svg)

```ascii
███████╗███████╗███╗   ██╗██╗  ██╗██╗   ██╗
██╔════╝██╔════╝████╗  ██║██║ ██╔╝██║   ██║
███████╗█████╗  ██╔██╗ ██║█████╔╝ ██║   ██║
╚════██║██╔══╝  ██║╚██╗██║██╔═██╗ ██║   ██║
███████║███████╗██║ ╚████║██║  ██╗╚██████╔╝
╚══════╝╚══════╝╚═╝  ╚═══╝╚═╝  ╚═╝ ╚═════╝ 
       by RemLam (@RemiH06)          version 2.0
```

### General Description
A Discord bot that answers any question with local models, through [Wicker](https://github.com/RemiH06/Wicker) (an OpenAI-compatible API in front of the models running at home). No third-party AI service sees the messages. It also has a handful of instant commands (dice, coin, 8-ball, hugs...) that don't touch the model at all.

## Installation

1. Install requirements with the following command :

   `pip install -r requirements.txt`

2. Make sure you have this in a file named ".secrets"

    `DISCORD_TOKEN=XXXXXXXXXXXXXXXXXXXXXXXXXX`
    `WICKER_URL=https://<wicker host>/v1`
    `WICKER_KEY=XXXXXXXXXXXXXXXXXXXXXXXX`

   `SENKU_MODELO` picks the model (default `principal`). Any OpenAI-compatible API works.

   `SENKU_POLYMATH_USUARIOS` (optional): comma-separated Discord user IDs allowed to use `polymath`, the unfiltered model. Those users get it with `!senku` too. `*` opens it to everyone.

3. Run it with `python bot.py`, or with Docker next to Wicker: `docker compose up -d --build` (secrets in `~/.config/senku.env`).

## Commands

- `!senku <question>`: ask the model
- `!polymath <question>`: ask the unfiltered model (authorized users only)
- `!comandos` (`!help`): list everything
- `!hola`, `!info`, `!ping`
- `!dado [sides]`, `!moneda`, `!bola <question>`, `!elige a | b | c`
- `!abrazo @someone`, `!choca @someone`, `!f`, `!aplausos`, `!ciencia`

## Future Features

- Conversation memory per channel
