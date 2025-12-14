import aiocron
from aiogram import Bot, Dispatcher, executor, types
from config import BOT_TOKEN, CHANNELS
from parser import fetch_jobs

# создаём бота и диспетчер
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# сюда подставь свой Telegram user_id (чтобы бот знал, кому слать авторассылку)
MY_USER_ID = 123456789

# команда /today
@dp.message_handler(commands=["today"])
async def today(message: types.Message):
    await send_jobs(message.chat.id)

# функция рассылки вакансий
async def send_jobs(chat_id):
    all_jobs = []
    for ch in CHANNELS:
        jobs = await fetch_jobs(ch, limit=10)
        all_jobs.extend(jobs)

    if all_jobs:
        for job in all_jobs[:20]:
            text = f"📢 Канал: {job['channel']}\n\n{job['text']}"
            await bot.send_message(chat_id, text[:4000])
    else:
        await bot.send_message(chat_id, "Сегодня вакансий нет 🚫")

# cron-задача: каждый день в 09:00
@aiocron.crontab("0 9 * * *")
async def scheduled_jobs():
    await send_jobs(MY_USER_ID)

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
