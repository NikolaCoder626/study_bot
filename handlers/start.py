from aiogram import Router
from keyboards.python_keyboard import get_python_lessons_menu_keyboard
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("start"))
async def start_menu(message: Message):
    print("Получен '/start'")
    await message.answer(
        text="Добро пожаловать в StudyBot!\nВыберите урок Python:",
        reply_markup=get_python_lessons_menu_keyboard(),
        )