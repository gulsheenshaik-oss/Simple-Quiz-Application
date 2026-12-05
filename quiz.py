questions = [
    ("What is the capital of India?", "Delhi"),
    ("Which language is used for web development?", "HTML"),
    ("How many days are in a week?", "7"),
    ("What is 5 + 5?", "10"),
    ("Which planet is known as the Red Planet?", "Mars")
]

score = 0

print("===== SIMPLE QUIZ APPLICATION =====")

for q, ans in questions:
    print("\n" + q)
    user_ans = input("Your answer: ")

    if user_ans.lower() == ans.lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong! Answer:", ans)

print("\nYour final score:", score, "/", len(questions))
# Cherry-pick demonstration
# Collaboration demo
