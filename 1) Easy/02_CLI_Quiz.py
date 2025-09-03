

# Step 1: Storing questions, options, and answers in lists
questions = [
    "1. Which team won 2003 ICC ODI World Cup?",
    "2. Which language is known as the language of the web?",
    "3. What is the allias name of Mohan Lal in TMKOC?",
    "4. Who developed Python programming language?",
    "5. Jethalal ki sabse jada halat kharab kon karta h?"
]

options = [
    ["a) India", "b) South Africa", "c) Australia", "d) West Indies"],
    ["a) C++", "b) Python", "c) JavaScript", "d) Java"],
    ["a) Matka King", "b) Majedar Insan", "c) Mahendra Bahubali", "d) Mango Vala"],
    ["a) Dennis Ritchie", "b) Guido van Rossum", "c) James Gosling", "d) Bjarne Stroustrup"],
    ["a) Iyer", "b) Champak lal", "c) Daya tapu ke papa gada", "d) Gulab Kumar"]
]

answers = ["c", "c", "a", "b", "d"]

score = 0

print("==== Welcome to CLI Quiz App ====\n")

# Step 2: Printing questions along with options
for i in range(len(questions)):
    print(questions[i])
    for opt in options[i]:
        print(opt)

# Step 3: Taking user answer
    user_ans = input("Enter your answer (a/b/c/d): ").lower()

# Step 4: Checking answer
    if user_ans == answers[i]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer is {answers[i]}.\n")

# Step 5: Displaying overall score
print("\n")
print("==== Quiz Over! ====")
print(f"Your Final Score: {score} / {len(questions)}")
