cbt_test = [
    {"Number": 1, "Question": "Who is our instructor?", "Option": ["A. Mr. Okoro", "B. Mr. Festus", "C. Mr. Aliyu"], "Answer": "C"},
    {"Number": 2, "Question": "Who's is the class rep of our class?", "Option": ["A. Miss Fatima", "B. Mr. Oba", "C. Miss Temiloluwa"], "Answer": "C"},
    {"Number": 3, "Question": "Who's is the Director of SQI?", "Option": ["A. Mrs Grace Aderinto", "B. Mr. Oluwaseyifunmi Odekomaya", "C. Dr. Adeyemi C. Aderinto"], "Answer": "C"},
    {"Number": 4, "Question": "Who is the rector of SQI?", "Option": ["A. Dr. Adegbenro Sunday", "B. Dr. Adeyemi C. Aderinto", "C. Mr. Oluwatimileyin Alamu"], "Answer": "A"},
    {"Number": 5, "Question": "How is list represented?", "Option": ["A. ()", "B. {}", "C. []"], "Answer": "C"},
    {"Number": 6, "Question": "How is tuple represented?", "Option": ["A. ()", "B. {}", "C. []"], "Answer": "A"},
    {"Number": 7, "Question": "How is dict represented?", "Option": ["A. ()", "B. {}", "C. []"], "Answer": "B"},
    {"Number": 8, "Question": "what tuple11=(()) is?", "Option": ["A. list", "B. tuple", "C. dict"], "Answer": "B"},
    {"Number": 9, "Question": "what tuple11=([]) is?", "Option": ["A. list", "B. tuple", "C. dict"], "Answer": "A"},
    {"Number": 10, "Question": "what my_dict3 = dict([]) is?", "Option": ["A. list", "B. tuple", "C. dict"], "Answer": "C"},
    
]

score = 0

for i, quest in enumerate(cbt_test, start=1):
    print(f"{i}. {quest['Question']}")

    for opt in quest["Option"]:
        print(opt)

    user_input = input("Select your Option>> ").strip().upper()

    if user_input == quest["Answer"]:
        print("Correct\n")
        score += 5
    else:
        print(f"Incorrect. Correct answer: {quest['Answer']}\n")

print(f"Total score: {score}")


# cbt_test = [
#     {"Number": 1, "Question": "Who is our instructor?", "Option": ["A. Mr. Okoro", "B. Mr. Festus", "C. Mr. Aliyu"], "Answer": "C"},
#     {"Number": 2, "Question": "Who's is the class rep of our class?", "Option": ["A. Miss Fatima", "B. Mr. Oba", "C. Miss Temiloluwa"], "Answer": "C"},
#     {"Number": 3, "Question": "Who's is the Director of SQI?", "Option": ["A. Mrs Grace Aderinto", "B. Mr. Oluwaseyifunmi Odekomaya", "C. Dr. Adeyemi C. Aderinto"], "Answer": "C"},
#     {"Number": 4, "Question": "Who is the rector of SQI?", "Option": ["A. Dr. Adegbenro Sunday", "B. Dr. Adeyemi C. Aderinto", "C. Mr. Oluwatimileyin Alamu"], "Answer": "A"},
#     {"Number": 5, "Question": "How is list represented?", "Option": ["A. ()", "B. {}", "C. []"], "Answer": "C"},
#     {"Number": 6, "Question": "How is tuple represented?", "Option": ["A. ()", "B. {}", "C. []"], "Answer": "A"},
#     {"Number": 7, "Question": "How is dict represented?", "Option": ["A. ()", "B. {}", "C. []"], "Answer": "B"},
#     {"Number": 8, "Question": "what tuple11=(()) is?", "Option": ["A. list", "B. tuple", "C. dict"], "Answer": "B"},
#     {"Number": 9, "Question": "what tuple11=([]) is?", "Option": ["A. list", "B. tuple", "C. dict"], "Answer": "A"},
#     {"Number": 10, "Question": "what my_dict3 = dict([]) is?", "Option": ["A. list", "B. tuple", "C. dict"], "Answer": "C"},
# ]

# score = 0
# total_questions = len(cbt_test)
# points_per_question = 5
# missed_questions = []  # will store dicts with question, user's answer, correct answer

# for i, quest in enumerate(cbt_test, start=1):
#     print(f"{i}. {quest['Question']}")

#     for opt in quest["Option"]:
#         print(opt)

#     user_input = input("Select your Option>> ").strip().upper()

#     if user_input == quest["Answer"]:
#         print("Correct\n")
#         score += points_per_question
#     else:
#         print(f"Incorrect. Correct answer: {quest['Answer']}\n")
#         missed_questions.append({
#             "Number": quest["Number"],
#             "Question": quest["Question"],
#             "Options": quest["Option"],
#             "Your Answer": user_input if user_input else "No answer",
#             "Correct Answer": quest["Answer"]
#         })

# # ----- Grading summary -----
# total_possible = total_questions * points_per_question
# percentage = (score / total_possible) * 100

# if percentage >= 80:
#     grade = "A"
# elif percentage >= 70:
#     grade = "B"
# elif percentage >= 60:
#     grade = "C"
# elif percentage >= 50:
#     grade = "D"
# else:
#     grade = "F"

# print("=" * 40)
# print(f"Total score: {score}/{total_possible}")
# print(f"Percentage: {percentage:.2f}%")
# print(f"Grade: {grade}")
# print("=" * 40)

# # ----- Review of missed questions -----
# if missed_questions:
#     print("\nReview of Questions You Missed:\n")
#     for mq in missed_questions:
#         print(f"{mq['Number']}. {mq['Question']}")
#         for opt in mq["Options"]:
#             print(opt)
#         print(f"Your Answer: {mq['Your Answer']}")
#         print(f"Correct Answer: {mq['Correct Answer']}\n")
# else:
    # print("\nGreat job! You got everything correct.")