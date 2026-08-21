from aiogram import Router
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from keyboards.quiz_answer_keyboard import QuizAnswerCallback, quiz_answer_keyboard
from keyboards.python_keyboard import get_python_lessons_menu_keyboard
from services.quiz_builder import quiz_builder
import json

router = Router()

@router.callback_query(QuizAnswerCallback.filter())
async def quiz_answer(
        callback: CallbackQuery,
        callback_data: QuizAnswerCallback,
        state: FSMContext,
    ):
    selected_answer_id = callback_data.selected_answer_id
    data = await state.get_data()
    if not data or 'question_index' not in data:
        await callback.answer("Квиз не активен. Начните заново")
        return
    question_index = data['question_index']
    lesson_id = data['lesson_id']
    score = data['score']
    with open("data/python.json", "r", encoding="utf-8") as f:
        data_json = json.load(f)
    for lesson in data_json["lessons"]:
        if lesson["id"] == lesson_id:
            current_quiz = lesson["check_yourself"][question_index]
            if current_quiz["correct_answer"] == selected_answer_id:
                score += 1
                question_index += 1
                await state.update_data(score=score, question_index=question_index)
                await callback.answer(text="Верно!✅")
            else:
                question_index += 1
                await state.update_data(question_index=question_index)
                await callback.answer(text="Неверно!❌")
            if question_index < len(lesson["check_yourself"]):
                next_question = lesson["check_yourself"][question_index]
                await callback.message.edit_text(
                    quiz_builder(next_question),
                    reply_markup=quiz_answer_keyboard(next_question),
                )
            else:
                await state.clear()
                await callback.message.edit_text(
                    f"Вы прошли тест! Ваш результат {score}/{len(lesson['check_yourself'])}",
                    reply_markup=get_python_lessons_menu_keyboard()
                )
            break