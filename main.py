# Number Guessing Game and Word Counter

import random
import string
from collections import Counter


# Global variable to store the best score
best_score = 0


# PART 1: NUMBER GUESSING GAME

def number_guessing_game():

    global best_score

    print("\n===== NUMBER GUESSING GAME =====")

    while True:

        secret_number = random.randint(1, 100)

        attempts = 0
        max_attempts = 7
        score = 0

        print("\nI have selected a number between 1 and 100.")
        print("You have 7 attempts to guess it!")

        while attempts < max_attempts:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

            except ValueError:
                print("Invalid input! Please enter a whole number.")
                continue

            attempts += 1

            if guess == secret_number:

                print("\nCongratulations! You guessed correctly!")

                score = 100 - (attempts - 1) * 10

                print("Attempts used:", attempts)
                print("Your score:", score)

                if score > best_score:
                    best_score = score
                    print("New best score!")

                break

            elif guess < secret_number:
                print("Too Low! Try a higher number.")

            else:
                print("Too High! Try a lower number.")

            print("Attempts remaining:", max_attempts - attempts)

        else:
            print("\nGame Over!")
            print("The correct number was:", secret_number)
            print("Your score: 0")

        print("Best score:", best_score)

        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if play_again not in ("yes", "y"):
            break


# PART 2: WORD COUNTER

def count_words():

    print("\n===== WORD COUNTER =====")

    file_name = input(
        "Enter text file name (default: sample.txt): "
    ).strip()

    if not file_name:
        file_name = "sample.txt"

    try:

        # Read the text file
        with open(file_name, "r", encoding="utf-8") as file:
            text = file.read().lower()

        # Remove punctuation
        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        # Split text into words
        words = text.split()

        # Count word frequency
        word_counts = Counter(words)

        # Display results
        print("\n===== WORD COUNT RESULTS =====")

        print("Total words:", len(words))
        print("Unique words:", len(word_counts))

        if not words:
            print("The file is empty.")
            return

        print("\nTop 10 Most Frequently Used Words")

        print("--------------------------------")

        print(f"{'Word':<15}{'Frequency':>10}")

        print("--------------------------------")

        for word, count in word_counts.most_common(10):
            print(f"{word:<15}{count:>10}")

    except FileNotFoundError:

        print("Error: File not found!")
        print("Please check the file name and try again.")


# PART 3: MAIN MENU

def main():

    while True:

        print("\n====================================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("====================================")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            number_guessing_game()

        elif choice == "2":

            count_words()

        elif choice == "3":

            print("\nThank you for using the application!")
            print("Goodbye!")

            break

        else:

            print("Invalid choice! Please select 1, 2 or 3.")


# Program execution

if __name__ == "__main__":

    main()