import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", ""))8662835888


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⭐ Добро пожаловать в wchwstars!\n"
        "Магазин Stars и Premium готовится к запуску."
    )


async def testnotify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    await update.message.reply_text(
        "✅ Бот работает! Уведомления администратора готовы."
    )


def main():
    if not BOT_TOKEN:
        raise ValueError("Не задан BOT_TOKEN в Render")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("testnotify", testnotify))

    print("wchwstars запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
