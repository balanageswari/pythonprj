# Beginner Quiz Application

score = 0

def ask_question(question, option1, option2, option3, option4, answer):
    global score

    print("\n" + question)
    print("A.", option1)
    print("B.", option2)
    print("C.", option3)
    print("D.", option4)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == answer:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")
        print("Correct answer is:", answer)


print("===================================")
print("      WELCOME TO QUIZ GAME")
print("===================================")
print("Answer the following questions")
print("Each correct answer gives 1 mark")
print("===================================")


ask_question(
    "1. What is the capital of India?",
    "Mumbai",
    "Delhi",
    "Chennai",
    "Kolkata",
    "B"
)

ask_question(
    "2. Which language is used for Python programming?",
    "HTML",
    "Python",
    "Java",
    "C",
    "B"
)

ask_question(
    "3. How many continents are there?",
    "5",
    "6",
    "7",
    "8",
    "C"
)

ask_question(
    "4. Who invented the computer?",
    "Newton",
    "Charles Babbage",
    "Einstein",
    "Edison",
    "B"
)

ask_question(
    "5. Which planet is called the Red Planet?",
    "Mars",
    "Venus",
    "Earth",
    "Jupiter",
    "A"
)

ask_question(
    "6. Which data structure follows FIFO?",
    "Stack",
    "Queue",
    "Tree",
    "Graph",
    "B"
)

ask_question(
    "7. What does CPU stand for?",
    "Central Processing Unit",
    "Computer Processing Unit",
    "Central Program Unit",
    "Control Processing Unit",
    "A"
)

ask_question(
    "8. Which keyword is used to create a function in Python?",
    "fun",
    "define",
    "def",
    "function",
    "C"
)

ask_question(
    "9. Which symbol is used for comments in Python?",
    "//",
    "#",
    "/*",
    "$",
    "B"
)

ask_question(
    "10. What is the output of 2 + 3?",
    "6",
    "4",
    "5",
    "7",
    "C"
)

print("\n===================================")
print("           QUIZ RESULT")
print("===================================")

print("Your Score:", score, "/10")

percentage = (score / 10) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent!")
elif percentage >= 60:
    print("Good Job!")
elif percentage >= 40:
    print("Average Performance")
else:
    print("Need More Practice")

print("Thank you for playing")
print("===================================")
