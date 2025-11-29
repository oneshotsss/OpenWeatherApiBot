from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import requests
from app.config import api_key, telegram_key

async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = "Kyiv"
    if context.args:
        city = context.args[0]

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        # Перевіряємо, чи місто існує
        if response.status_code != 200:
            await update.message.reply_text(f"City '{city}' has not found!")
            return

        temp_c = round(data["main"]["temp"])
        temp_f = round(temp_c * 9 / 5 + 32)
        status = data["weather"][0]["description"]

        message = f"{city}: {status}, {temp_c}°C / {temp_f}°F"
        await update.message.reply_text(message)

    except Exception as e:
        await update.message.reply_text(f"error: {e}")

# Створюємо бота
app = ApplicationBuilder().token(telegram_key).build()
app.add_handler(CommandHandler("weather", weather))
app.run_polling()
