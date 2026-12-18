from os import getenv
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart  # Добавили фильтр для команды /start
from dotenv import load_dotenv
from handlers.routs import router, notifier


load_dotenv()
token = getenv("bot_token")
print(f"Мой токен: {token}")
dp = Dispatcher()

dp.include_router(router)

# 1. Обработка команды /start



async def main():
    bot = Bot(token=token)
    asyncio.create_task(notifier(bot))
    print("start") # Это сообщение появится у вас в терминале VS Code
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())