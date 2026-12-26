# Magic 8 ball

import random

answers = [
    "Yes, definitely!",
    "Ask again later.",
    "No chance!",
]

print("Welcome to the Magic 8-Ball!")

while True:
    question = input("\nAsk a question (or type 'quit'): ")

    if question.lower() == "quit":
        print("Goodbye!")
        break

    answer = random.choice(answers)

    print("Magic 8-Ball says:", answer)
