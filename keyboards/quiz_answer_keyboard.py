from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters.callback_data import CallbackData

class QuizAnswerCallback(CallbackData, prefix="quiz_answer"):
    selected_answer_id: int

def quiz_answer_keyboard(current_question) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for number, option in enumerate(current_question["options"], start=1):
        builder.button(text=str(number), callback_data=QuizAnswerCallback(selected_answer_id=number).pack())
    builder.adjust(2)
    return builder.as_markup()