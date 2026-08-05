from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)
waiting_users = []
active_chats = {}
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
async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id in active_chats:
        partner = active_chats[user_id]

        del active_chats[user_id]
        if partner in active_chats:
            del active_chats[partner]

        await context.bot.send_message(
            partner,
            "❌ Stranger disconnected."
        )

    if user_id in waiting_users:
        waiting_users.remove(user_id)

    await update.message.reply_text("✅ Chat stopped.")
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("stop", stop))
    print("Bot Started...")

    app.run_polling()

if __name__ == "__main__":
    main()