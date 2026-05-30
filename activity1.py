#creat a quiz checking system using algorithms
def quiz_checking_system(answers, correct_answers):
    score = 0
    for answer, correct_answer in zip(answers, correct_answers):
        if answer == correct_answer:
            score += 1
    return score
# Example usage
user_answers = ['A', 'B', 'C', 'D']
correct_answers = ['A', 'B', 'C', 'D']
score = quiz_checking_system(user_answers, correct_answers)
print(f'Your score is: {score}/{len(correct_answers)}')
