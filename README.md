# Bot de horarios ITESI

Bot de Telegram que responde en segundos qué clase toca y en qué salón. Proyecto personal (2025) que hoy usan alrededor de 60 compañeros del ITESI.

![Conversación con el bot](docs/captura.webp)

## Comandos

| Comando | Qué hace |
|---|---|
| `/horario ISC 7A` | Clases de hoy del grupo, con botones para ver otros días |
| `/salon B12` | Qué clase hay ahora en el salón y a qué hora queda libre |
| `/ayuda` | Muestra la ayuda |

## Tecnologías

Python 3.11 · python-telegram-bot 21 · SQLite · pytest

## Instalación

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
sqlite3 data/horarios.db < data/esquema.sql
set TELEGRAM_TOKEN=el_token_de_BotFather
python -m bot.main
```

Pruebas:

```bash
pytest
```

## Estructura

```
bot/
├── main.py       # Comandos y botones de Telegram
└── horarios.py   # Consultas a SQLite y formato de mensajes
data/esquema.sql  # Tabla de clases con índices por grupo y salón
tests/            # Pruebas de las consultas
```

## Autor

Carlos Muñiz · [Portafolio](https://munix248-gif.github.io/portafolio/)
