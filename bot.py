import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import CommandStart

# --- НАСТРОЙКИ ---
# Вставь сюда токен, который дал BotFather (в кавычках)
TOKEN = "9134878044:AAFXY9dvv39qcg1Yaca1Qtj4xAls25czjl8"

# Вставь сюда ссылку, которую тебе выдал Render (в кавычках)
WEBAPP_URL = "https://trading-journal-li0p.onrender.com"

# --- КОД БОТА ---
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    # Создаем кнопку, которая открывает Mini App
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📈 Открыть торговый журнал", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    
    await message.answer(
        "Привет! Добро пожаловать в твой личный торговый журнал.\n\n"
        "Нажми на кнопку ниже, чтобы открыть приложение 👇",
        reply_markup=keyboard
    )

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
