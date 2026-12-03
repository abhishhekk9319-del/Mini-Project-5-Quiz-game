# this is quiz  game code in python

def run_quiz():
    questions = [
    {
     "question": "what is the capital of France?",
    "options" : ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
    "answer" : "C. Paris"},
    {"question": "What is the largest planet in our solar system?",
    "options" : ["A. Earth", "B. Jupiter", "C. Saturn", "D. Mars"],
    "answer" : "B. Jupiter"},
    {"question": "What is the chemical symbol for water?",
    "options" : ["A. H2O", "B. CO2", "C. NaCl", "D. O2"],
    "answer" : "A. H2O"}
]
    


    score = 0
    for index, q in enumerate(questions):
        print(f"q{index +1}: {q["question"]}")
        for option in q["options"]:
            print(option)


        user_answer = input("enter your answer (A,B,C,D): ")
        if user_answer.strip().upper() == q["answer"][0]:
            print("correct!/n")
            
            score += 1
        else:
            print("wrong!/n")

    print(f"your final score is: {score}/{len(questions)}")


run_quiz()

# def run_quiz():
#     questions = [
#         {
#             "question": "What is the capital of France?",
#             "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
#             "answer": "C"
#         },
#         {
#             "question": "What is the largest planet in our solar system?",
#             "options": ["A. Earth", "B. Jupiter", "C. Saturn", "D. Mars"],
#             "answer": "B"
#         },
#         {
#             "question": "What is the chemical symbol for water?",
#             "options": ["A. H2O", "B. CO2", "C. NaCl", "D. O2"],
#             "answer": "A"
#         }
#     ]

#     score = 0

#     for index, q in enumerate(questions):
#         print(f"\nQ{index + 1}: {q['question']}")

#         for option in q["options"]:
#             print(option)

#         user_answer = input("Enter your answer (A, B, C, D): ").strip().upper()

#         if user_answer == q["answer"]:
#             print("Correct!\n")
#             score += 1
#         else:
#             print("Wrong!\n")

#     print(f"Your final score is: {score}/{len(questions)}")


# run_quiz()




