import os
import json
import random

SCORES_FILE = "scores.json"


def load_scores():
    if not os.path.exists(SCORES_FILE):
        return []

    try:
        with open(SCORES_FILE, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_score(mode, score, attempts):
    data = load_scores()
    data.append({
        "mode": mode,
        "score": score,
        "attempts": attempts
    })

    with open(SCORES_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Result saved to {SCORES_FILE}!")


def play_game(mode, highest_number, attempt_limit=None):
    secret_number = random.randint(1, highest_number)
    attempts = 0

    print(f"Guess a number between 1 and {highest_number}.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if guess < 1 or guess > highest_number:
            print(f"Please choose a number from 1 to {highest_number}.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Your answer is too low.")
        elif guess > secret_number:
            print("Your answer is too high.")
        else:
            score = max(0, highest_number - attempts)
            print(f"Correct! You guessed it in {attempts} attempts.")
            print(f"Your score is {score}.")
            save_score(mode, score, attempts)
            return

        if attempt_limit is not None and attempts >= attempt_limit:
            print(f"Game over. The correct answer was {secret_number}.")
            save_score(mode, 0, attempts)
            return


def easy_game():
    play_game("easy", 10)


def medium_game():
    play_game("medium", 20, 5)


def hard_game():
    play_game("hard", 30, 3)


def main():
    while True:
        print("\nChoose a difficulty:")
        print("A. Easy (1-10)")
        print("B. Medium (1-20, 5 attempts)")
        print("C. Hard (1-30, 3 attempts)")

        user_decision = input("Enter A, B, or C: ").strip().lower()

        if user_decision == "a":
            easy_game()
        elif user_decision == "b":
            medium_game()
        elif user_decision == "c":
            hard_game()
        else:
            print("Invalid choice. Please enter A, B, or C.")
            continue

        again = input("Would you like to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()
