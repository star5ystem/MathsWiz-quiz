from quiz import (
    get_questions, # Return Quiz Questions
    check_answer, # Checks Answer Correctness 
    get_feedback, # Generates Feedback
    calculate_score # Calculates The Final Score 
)


def main():
    results = []

    for question, correct_answer in get_questions():
        answer = input(question)
        is_correct = check_answer(answer, correct_answer)
        results.append(is_correct)
        print(get_feedback(is_correct))

    print(f"Your score is {calculate_score(results)}/3.")


if __name__ == "__main__": # Runs main() only when executed directly 
    main()