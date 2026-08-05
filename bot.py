from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = “8909025689:AAGbyR1bufalW-gxHPUN8SUHQHTBIPjsDBc”

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome!\n\n"
        "Anonymous Stranger Chat Bot\n\n"
        "Abhi bot setup ho raha hai.\n"
        "Next part me matching system add hoga."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Start Bot\n"
        "/help - Help"
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Bot Started...")

    app.run_polling()

if __name__ == "__main__":
    main()