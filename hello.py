from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "6704024403:AAGefrCehqEK4EgeYGttheEDVacUn565KWU"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
🤫 NON MTG LIVE SIGNAL !

✅ JOIN NOW

STARTING IN 5 MINUTES 👇
"""

    keyboard = [
        [InlineKeyboardButton("JOIN CHANNEL", url="https://t.me/stbpublic")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_photo(
        photo="https://i.postimg.cc/d1PWNnHm/IMG-20240726-142353-316.jpg",
        caption=text,
        reply_markup=reply_markup
    )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot Running...")

app.run_polling()