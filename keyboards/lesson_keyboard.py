from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters.callback_data import CallbackData

class QuizCallback(CallbackData, prefix="quiz"):
    quiz_lesson_id: int

def lesson_keyboard(current_lesson_id : int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Тесты", callback_data=QuizCallback(quiz_lesson_id=current_lesson_id).pack())
    builder.adjust(1)
    return builder.as_markup()