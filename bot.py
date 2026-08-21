import asyncio
from handlers import start, lesson, quiz, quiz_answer
from aiogram import Bot, Dispatcher
from config import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(start.router)
dp.include_router(lesson.router)
dp.include_router(quiz.router)
dp.include_router(quiz_answer.router)

async def main():
    print("Бот запущен")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())

