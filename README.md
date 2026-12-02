![Made with Python](https://forthebadge.com/images/badges/made-with-python.svg)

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
A Discord bot that answers any question with local models, through [Wicker](https://github.com/RemiH06/Wicker) (an OpenAI-compatible API in front of the models running at home).

## Installation

1. Install requirements with the following command :

   `pip install -r requirements.txt`

2. Make sure you have this in a file named ".secrets"

    `DISCORD_TOKEN=XXXXXXXXXXXXXXXXXXXXXXXXXX`
    `WICKER_URL=https://<wicker host>/v1`
    `WICKER_KEY=XXXXXXXXXXXXXXXXXXXXXXXX`

   `SENKU_MODELO` picks the model (default `principal`). Any OpenAI-compatible API works.

3. Run it with `python bot.py`, or with Docker next to Wicker: `docker compose up -d --build` (secrets in `~/.config/senku.env`).

## Launch arguments

- !senku [question]
- !hi to say hi
- !info to check info
- !help to ask for help
- !commands to see available commands
- duhhhh

## Future Features

- Conversation memory per channel
