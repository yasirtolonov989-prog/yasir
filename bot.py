import logging
import asyncio
import requests
from datetime import datetime
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "7952686674:AAHf5N5jY5yF1ohTZ-Gi3EQoQVq61pmsF0U"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("🕌 Намаз убактысы!\n\nШаарыңызды жазыңыз")

@dp.message()
async def prayer_times(message: Message):
    city = message.text

    url = f"http://api.aladhan.com/v1/timingsByCity?city={city}&country=Kyrgyzstan&method=2"
    response = requests.get(url)

    if response.status_code != 200:
        await message.answer("❌ Маалымат табылган жок.")
        return

    data = response.json()

    if data["code"] != 200:
        await message.answer("❌ Шаар табылган жок.")
        return

    timings = data["data"]["timings"]

    text = (
        f"🕌 <b>{city.title()} үчүн намаз убакыттары</b>\n\n"
        f"🌅 Фажр: {timings['Fajr']}\n"
        f"☀️ Зухр: {timings['Dhuhr']}\n"
        f"🌇 Аср: {timings['Asr']}\n"
        f"🌆 Магриб: {timings['Maghrib']}\n"
        f"🌙 Иша: {timings['Isha']}"
    )

    await message.answer(text, parse_mode="HTML")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())



    #update