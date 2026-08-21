def quiz_builder(current_question):
    quiz_message = ""
    if "code" in current_question:
        for code_line in current_question["code"]:
            quiz_message += f"{code_line}\n"
    quiz_message += f"{current_question['question']}\n\n"
    for number, option in enumerate(current_question["options"], start=1):
        quiz_message += f"{number}. {option}\n"
    return quiz_message