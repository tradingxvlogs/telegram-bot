from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = ("8663499538:AAEvQI7N1zk_hApFdz03twLEqDmf7sYxfHo")

VIP_LINK = "https://t.me/+9AqCsYmmjQI3Yjg1"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"👋 Welcome!\n\n"
        f"🔥 Join our VIP Channel:\n{VIP_LINK}"
    )

app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()
