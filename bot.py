import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🎬 Película", "📺 Serie"],
        ["🎲 Sorprendeme"],
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "🎬 Hola.\nElegí sin pensar demasiado:",
        reply_markup=reply_markup
    )


async def pelicula(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 Película recomendada:\n\n"
        "Before Sunset (2004)\n"
        "Corta, inteligente, sin ruido."
    )


async def serie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📺 Serie recomendada:\n\n"
        "The Bear\n"
        "Capítulos cortos.\n"
        "Intensa pero honesta."
    )


async def sorprendeme(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎲 Hoy no decidís vos:\n\n"
        "Arrival (2016)\n"
        "Sci-fi que respeta tu cerebro."
    )


async def botones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text

    if texto == "🎬 Película":
        await pelicula(update, context)
    elif texto == "📺 Serie":
        await serie(update, context)
    elif texto == "🎲 Sorprendeme":
        await sorprendeme(update, context)


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("pelicula", pelicula))
    app.add_handler(CommandHandler("serie", serie))
    app.add_handler(CommandHandler("sorprendeme", sorprendeme))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, botones))

    print("🤖 Bot corriendo...")
    app.run_polling()


if __name__ == "__main__":
    main()
