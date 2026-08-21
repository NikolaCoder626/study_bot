from aiogram import Router
from aiogram.types import CallbackQuery
from keyboards.python_keyboard import PythonLessonCallback
from keyboards.lesson_keyboard import lesson_keyboard
from services.lesson_builder import builder_lesson_message
import json

router = Router()

@router.callback_query(PythonLessonCallback.filter())
async def python_lesson_menu(
        callback: CallbackQuery,
        callback_data: PythonLessonCallback
    ):
    lesson_id = callback_data.lesson_id
    with open("data/python.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    lesson_data = None
    for lesson in data["lessons"]:
        if lesson["id"] == lesson_id:
            lesson_data = lesson
            break
    if lesson_data is not None:
        await callback.message.edit_text(
            builder_lesson_message(lesson_data),
            reply_markup=lesson_keyboard(current_lesson_id=lesson_id)
        )
        await callback.answer()
    else:
        await callback.answer("Урок не найден")
