import random
import re
from collections import Counter


def guessing_game():
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number (1-100): "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Choose a number from 1 to 100.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            score = max(0, 100 - (attempts - 1) * 10)
            print("Correct! Attempts:", attempts)
            print("Score:", score)
            break


def word_counter():
    try:
        with open("words.txt", "r", encoding="utf-8") as file:
            words = re.findall(r"\b\w+\b", file.read().lower())
    except FileNotFoundError:
        print("Create words.txt in the same folder first.")
        return

    print("Total words:", len(words))
    print("Word frequencies:")
    for word, count in Counter(words).most_common():
        print(word, ":", count)


while True:
    print("\n1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        break
    else:
        print("Invalid choice. Try again.")