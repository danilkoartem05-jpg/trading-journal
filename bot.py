import asyncio
import os
from aiohttp import web
from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import CommandStart
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application

# --- НАСТРОЙКИ ---
TOKEN = "9134878044:AAFXY9dvv39qcg1Yaca1Qtj4xAls25czjl8"  # Твой токен от BotFather
WEBAPP_URL = "https://trading-journal-li0p.onrender.com"  # Ссылка на твой сайт журнала
# Render автоматически предоставит URL, но нам нужно знать домен для вебхука
# Мы будем использовать переменную окружения RENDER_EXTERNAL_URL
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = f"{os.environ.get('RENDER_EXTERNAL_URL', 'http://localhost:10000')}{WEBHOOK_PATH}"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📈 Открыть торговый журнал", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    await message.answer(
        "Привет! Нажми на кнопку ниже, чтобы открыть приложение 👇",
        reply_markup=keyboard
    )

async def on_startup(bot: Bot):
    await bot.set_webhook(WEBHOOK_URL)
    print(f"Webhook set to {WEBHOOK_URL}")

def main():
    app = web.Application()
    webhook_requests_handler = SimpleRequestHandler(dispatcher=dp, bot=bot)
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)
    app.on_startup.append(on_startup)
    
    # Render передает порт через переменную окружения PORT
    port = int(os.environ.get("PORT", 10000))
    web.run_app(app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()
