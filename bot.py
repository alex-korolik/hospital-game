import asyncio, os
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message(lambda m: m.text == "/start")
async def start(msg: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="🏥 Открыть больницу", web_app=WebAppInfo(url=WEBAPP_URL))
    ]])
    await msg.answer("Добро пожаловать в управление больницей!", reply_markup=kb)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
