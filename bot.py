import os
from telegram import Update
from telegram.ext import (
Application,
CommandHandler,
ContextTypes
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"⭐ Добро пожаловать в wchwstars!\n\n"
"Магазин Stars и Premium готовится к запуску."
)

async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
f"Ваш Telegram ID: {update.effective_user.id}"
)

async def testnotify(update: Update, context: ContextTypes.DEFAULT_TYPE):
if update.effective_user.id != ADMIN_ID:8662835888
return

await update.message.reply_text(
    "✅ Уведомления администратора работают!"
)
def main():
if not BOT_TOKEN or not ADMIN_ID:
raise ValueError("Не заданы BOT_TOKEN или ADMIN_ID")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("myid", myid))
app.add_handler(CommandHandler("testnotify", testnotify))

print("wchwstars запущен!")
app.run_polling()
if name == "main":
main()
