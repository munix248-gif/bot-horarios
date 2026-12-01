"""Bot de Telegram para consultar horarios y salones del ITESI."""
import logging
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes

from . import horarios

logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s", level=logging.INFO)

AYUDA = (
    "Hola 👋 Puedo decirte qué clase y en qué salón te toca.\n\n"
    "/horario ISC 7A – clases de hoy de tu grupo\n"
    "/salon B12 – qué clase hay ahora en un salón\n"
    "/ayuda – muestra este mensaje"
)


async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(AYUDA)


async def horario(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Escribe tu grupo, por ejemplo: /horario ISC 7A")
        return
    grupo = " ".join(context.args)
    context.user_data["grupo"] = grupo
    dia = horarios.DIAS[update.message.date.astimezone().weekday()]
    texto = horarios.formatear_horario(grupo, horarios.clases_del_dia(grupo, dia), dia)
    botones = InlineKeyboardMarkup([[InlineKeyboardButton(d.capitalize(), callback_data=d) for d in horarios.DIAS[:5]]])
    await update.message.reply_text(texto, reply_markup=botones)


async def cambiar_dia(update: Update, context: ContextTypes.DEFAULT_TYPE):
    consulta = update.callback_query
    await consulta.answer()
    grupo = context.user_data.get("grupo")
    if not grupo:
        await consulta.edit_message_text("Primero usa /horario con tu grupo.")
        return
    dia = consulta.data
    texto = horarios.formatear_horario(grupo, horarios.clases_del_dia(grupo, dia), dia)
    await consulta.edit_message_text(texto, reply_markup=consulta.message.reply_markup)


async def salon(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Escribe el salón, por ejemplo: /salon B12")
        return
    nombre = context.args[0]
    actual = horarios.ocupacion_salon(nombre)
    if actual:
        texto = f"📍 {nombre.upper()}\nAhora: {actual['materia']} ({actual['grupo']})\nLibre a partir de las {actual['hora_fin']}"
    else:
        texto = f"📍 {nombre.upper()} está libre en este momento."
    await update.message.reply_text(texto)


def main():
    token = os.environ["TELEGRAM_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler(["start", "ayuda"], inicio))
    app.add_handler(CommandHandler("horario", horario))
    app.add_handler(CommandHandler("salon", salon))
    app.add_handler(CallbackQueryHandler(cambiar_dia))
    app.run_polling()


if __name__ == "__main__":
    main()
