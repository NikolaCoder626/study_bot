from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from aiogram.fsm.state import StatesGroup, State
from keyboards.lesson_keyboard import QuizCallback
from services.quiz_builder import quiz_builder
from keyboards.quiz_answer_keyboard import quiz_answer_keyboard
import json

router = Router()

class QuizState(StatesGroup):
    solving = State()

@router.callback_query(QuizCallback.filter())
async def quiz(
        callback: CallbackQuery,
        callback_data : QuizCallback,
        state: FSMContext
    ):
    quiz_lesson_id = callback_data.quiz_lesson_id
    await state.set_state(
        QuizState.solving
    )
    await state.update_data(
        lesson_id=quiz_lesson_id,
        question_index=0,
        score=0
    )
    with open("data/python.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    lesson_data = None
    for lesson in data["lessons"]:
        if quiz_lesson_id == lesson["id"]:
            lesson_data = lesson
            break
    if lesson_data is not None:
        questions = lesson_data["check_yourself"]
        data = await state.get_data()
        question_index = data["question_index"]
        current_question = questions[question_index]
        await callback.message.edit_text(
            quiz_builder(current_question),
            reply_markup=quiz_answer_keyboard(current_question)
        )
    else:
        await callback.answer("Урок не найден")