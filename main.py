import asyncio
import json
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.filters import Command
import os
from dotenv import load_dotenv
load_dotenv()

API_TOKEN = os.getenv("TOKEN")
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

USERS_FILE = "users.json"

def save_user(user_id: int):
	users = []
	if os.path.exists(USERS_FILE):
		with open(USERS_FILE, "r", encoding="utf-8") as f:
			try:
				users = json.load(f)
			except Exception:
				users = []
	if user_id not in users:
		users.append(user_id)
		with open(USERS_FILE, "w", encoding="utf-8") as f:
			json.dump(users, f)

@dp.message(Command("start"))
async def start_cmd(message: Message):
	await message.answer("Привет друк")
	save_user(message.from_user.id)
	await asyncio.sleep(3)
	await message.answer(f"Давно тебя не было в уличных гонках, вот твой тг айди, чемпион: {message.from_user.id}")


@dp.message(Command("america_sosat"))
async def america_sosat_cmd(message: Message):
	if not os.path.exists(USERS_FILE):
		await message.answer("Нет пользователей для рассылки.")
		return
	with open(USERS_FILE, "r", encoding="utf-8") as f:
		try:
			users = json.load(f)
		except Exception:
			users = []
	count = 0
	for user_id in users:
		try:
			await bot.send_message(user_id, "Счастливых голодных игр!")
			count += 1
		except Exception:
			pass
	await message.answer(f"Сообщение отправлено {count} пользователям.")


if __name__ == "__main__":
	import asyncio
	asyncio.run(dp.start_polling(bot))
