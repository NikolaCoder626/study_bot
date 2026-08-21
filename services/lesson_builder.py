def builder_lesson_message(lesson_data):
    lesson_message = (f"{lesson_data["title"]}\n"
                      f"Цель: {lesson_data["goal"]}\n\n")
    lesson_message += "Теория:\n"
    for lesson_theory in lesson_data["theory"]:
        lesson_message += f"{lesson_theory}\n"
    lesson_message += "\nПримеры:\n"
    for code_example in lesson_data["code_examples"]:
        lesson_message += f"{code_example['title']}\n"
        for code_line in code_example["code"]:
            lesson_message += f"{code_line}\n"
    return lesson_message