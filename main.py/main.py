import random

quotes = [
    "Never give up.",
    "Stay focused.",
    "Consistency beats motivation.",
    "Small progress is still progress.",
    "Discipline creates success.",
    "Dream big.",
    "Keep learning.",
    "Failure is part of success.",
    "Stay patient and trust the process.",
    "Your future self will thank you."
]

print("=== Random Quote Generator ===")

name = input("Enter your name: ")

print("\nHello,", name + "!")

while True:
    random_quote = random.choice(quotes)

    print("\nToday's Quote:")
    print(random_quote)

    again = input("\nDo you want another quote? (yes/no): ")

    if again.lower() != "yes":
        print("\nThank you for using the Quote Generator!")
        break