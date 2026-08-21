from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters.callback_data import CallbackData
import json

class PythonLessonCallback(CallbackData, prefix="py"):
    lesson_id: int

def get_python_lessons_menu_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    with open("data/python.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        for lesson in data["lessons"]:
            builder.button(
                text=lesson["button_title"],
                callback_data=PythonLessonCallback(lesson_id=lesson["id"]).pack()
            )
    builder.adjust(1)
    return builder.as_markup()