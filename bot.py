import asyncio
import re
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8952373280:AAFDi-oXJnV5niofLQ2q1qQCffLuovPa9Io"
ADMIN_ID = 8304715563

bot = Bot(token=TOKEN)
dp = Dispatcher()
user_last_msg = {}

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("Бот работает. Пиши.")

@dp.message()
async def forward_to_admin(message: types.Message):
    user_id = message.from_user.id
    now = datetime.now()

    if user_id in user_last_msg and (now - user_last_msg[user_id]) < timedelta(seconds=5):
        await message.reply("⏳ 5 секунд.")
        return

    user_last_msg[user_id] = now
    username = message.from_user.username or "без юзернейма"
    await bot.send_message(
        ADMIN_ID,
        f"📩 От {message.from_user.full_name} (@{username}) [ID: {user_id}]:\n{message.text}"
    )
    await message.reply("✅")

@dp.message(lambda msg: msg.from_user.id == ADMIN_ID)
async def reply_to_user(message: types.Message):
    if not message.reply_to_message:
        await message.reply("❌ Ответь на сообщение пользователя.")
        return

    text = message.reply_to_message.text or ""
    ids = re.findall(r'\d+', text)
    if not ids:
        await message.reply("❌ Не найден ID пользователя.")
        return

    user_id = int(ids[0])
    await bot.send_message(user_id, f"📨 {message.text}")
    await message.reply("✅ Отправлено.")

async def main():
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())
