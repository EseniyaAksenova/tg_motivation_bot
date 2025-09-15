import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from apscheduler.schedulers.background import BackgroundScheduler
import asyncio

# Вставь сюда токен своего бота
TOKEN = "7990377518:AAEP5WGd-THrFLjZlqSbMmTZ7e9n6e25J0o"
# Вставь сюда свой chat_id (узнать через @userinfobot)
CHAT_ID = 404421702

# Логирование
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Функция получения случайной цитаты
def get_quote():
    url = "https://zenquotes.io/api/random"
    try:
        response = requests.get(url)
        data = response.json()
        return f"💡 {data[0]['q']} \n— {data[0]['a']}"
    except Exception as e:
        return f"Не удалось получить цитату: {e}"

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот, который будет присылать тебе мотивирующие цитаты каждый день. 🚀"
    )

# Команда /quote
async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = get_quote()
    await update.message.reply_text(text)

# Функция для ежедневной отправки
async def send_daily_quote(app):
    text = get_quote()
    await app.bot.send_message(chat_id=CHAT_ID, text=text)

# Основная функция
def main():
    app = Application.builder().token(TOKEN).build()

    # Команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quote", quote))

    # Планировщик
    scheduler = BackgroundScheduler()
    scheduler.add_job(lambda: asyncio.run(send_daily_quote(app)), "cron", hour=9, minute=0)  # каждый день в 9:00
    scheduler.start()

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
