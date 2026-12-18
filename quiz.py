def get_questions():
    return [
        ("What is 3 + 2? ", "5"),
        ("What is 6 + 2? ", "8" ),
        ("What is 12 + 2? ", "14" )
    ]

def check_answer(answer, correct_answer):
    return answer == correct_answer

def get_feedback (is_correct):
    if is_correct:
        return "Great Job, You Are Right!"
    return "Please Try Again"

def calculate_score(results):
    return sum(results)