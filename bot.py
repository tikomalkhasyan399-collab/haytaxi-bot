
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard_text = (
        "🚕 Բարի գալուստ ՀայՏաքսի։\n\n"
        "Ուղևորների և վարորդների միասնական համակարգ։\n\n"
        "Ընտրիր՝\n"
        "/passenger — Ես ուղևոր եմ\n"
        "/driver — Ես վարորդ եմ"
    )
    await update.message.reply_text(keyboard_text)


async def passenger(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚕 Բարի գալուստ։ Շուտով կկարողանաս պատվիրել ուղևորություն։"
    )


async def driver(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚖 Վարորդի գրանցում։ Շուտով կավելացնենք գրանցման համակարգը։"
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN-ը սահմանված չէ։")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("passenger", passenger))
    app.add_handler(CommandHandler("driver", driver))

    app.run_polling()


if __name__ == "__main__":
    main()
