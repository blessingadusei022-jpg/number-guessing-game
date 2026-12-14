# Import os so the program can check whether the score file exists.
import os
# Import json so game results can be saved and read in JSON format.
import json
# Import random so the computer can choose a secret number.
import random

# Store the name of the file where game scores will be saved.
SCORES_FILE = "scores.json"


def load_scores():
    """Load previously saved scores and return them as a list."""
    # Check whether the scores file exists before trying to open it.
    if not os.path.exists(SCORES_FILE):
        # Return an empty list when the player has no saved scores yet.
        return []

    try:
        # Open the scores file in read mode ("r") so we can get its contents.
        with open(SCORES_FILE, "r") as file:
            # Convert the JSON text in the file into a Python object.
            data = json.load(file)
            # Return the data only if it is a list; otherwise return an empty list.
            return data if isinstance(data, list) else []
    # Handle a damaged/empty JSON file or a file access problem without crashing.
    except (json.JSONDecodeError, OSError):
        # Use an empty list when the saved data cannot be read.
        return []


def save_score(mode, score, attempts):
    """Add the latest game result to the scores file."""
    # Load the scores that have already been saved.
    data = load_scores()
    # Add the current game's details as a new dictionary in the list.
    data.append({
        "mode": mode,          # Save the difficulty selected by the player.
        "score": score,        # Save the points earned in this round.
        "attempts": attempts   # Save how many valid guesses the player made.
    })

    # Open the file in write mode ("w") to save the updated list.
    with open(SCORES_FILE, "w") as file:
        # Convert the Python list into JSON and indent it to make it readable.
        json.dump(data, file, indent=4)

    # Tell the player that the result has been saved.
    print(f"Result saved to {SCORES_FILE}!")


def play_game(mode, highest_number, attempt_limit=None):
    """Run one round of the game using the selected difficulty settings."""
    # Choose a random secret number between 1 and the difficulty's maximum.
    secret_number = random.randint(1, highest_number)
    # Start the attempt counter at zero before the player makes a guess.
    attempts = 0

    # Tell the player the range in which the secret number can be found.
    print(f"Guess a number between 1 and {highest_number}.")

    # Keep asking for guesses until the player wins or runs out of attempts.
    while True:
        try:
            # Ask for input and convert the text entered into a whole number.
            guess = int(input("Enter your guess: "))
        except ValueError:
            # This runs if the player enters text that cannot be converted to an integer.
            print("Please enter a valid whole number.")
            # Go back to the start of the loop without counting an invalid entry.
            continue

        # Check that the guess is inside the allowed number range.
        if guess < 1 or guess > highest_number:
            # Explain the correct range when the player enters an out-of-range number.
            print(f"Please choose a number from 1 to {highest_number}.")
            # Ask for another guess without increasing the attempt counter.
            continue

        # Count the guess because it is a valid number within the allowed range.
        attempts += 1

        # Check whether the player's guess is smaller than the secret number.
        if guess < secret_number:
            # Give the player a hint to choose a higher number.
            print("Your answer is too low.")
        # Check whether the player's guess is greater than the secret number.
        elif guess > secret_number:
            # Give the player a hint to choose a lower number.
            print("Your answer is too high.")
        else:
            # Calculate the score; max() prevents the score from going below zero.
            score = max(0, highest_number - attempts)
            # Congratulate the player and show the number of attempts used.
            print(f"Correct! You guessed it in {attempts} attempts.")
            # Display the score earned in this round.
            print(f"Your score is {score}.")
            # Save the successful game result, including difficulty and attempts.
            save_score(mode, score, attempts)
            # End this round and return to the menu.
            return

        # Check the attempt limit only when the selected difficulty has one.
        if attempt_limit is not None and attempts >= attempt_limit:
            # Tell the player the game has ended and reveal the secret number.
            print(f"Game over. The correct answer was {secret_number}.")
            # Save a score of zero because the player did not guess correctly.
            save_score(mode, 0, attempts)
            # End this round and return to the menu.
            return


def easy_game():
    """Start easy mode with numbers from 1 to 10 and unlimited attempts."""
    # Call the shared game function with easy mode settings.
    play_game("easy", 10)


def medium_game():
    """Start medium mode with numbers from 1 to 20 and five attempts."""
    # Call the shared game function with medium mode settings.
    play_game("medium", 20, 5)


def hard_game():
    """Start hard mode with numbers from 1 to 30 and three attempts."""
    # Call the shared game function with hard mode settings.
    play_game("hard", 30, 3)


def main():
    """Display the main menu and control the game's replay process."""
    # Keep showing the menu until the player chooses not to play again.
    while True:
        # Display the available difficulty choices.
        print("\nChoose a difficulty:")
        print("A. Easy (1-10)")
        print("B. Medium (1-20, 5 attempts)")
        print("C. Hard (1-30, 3 attempts)")

        # Read the player's choice, remove surrounding spaces, and make it lowercase.
        user_decision = input("Enter A, B, or C: ").strip().lower()

        # Start easy mode when the player enters "a".
        if user_decision == "a":
            easy_game()
        # Start medium mode when the player enters "b".
        elif user_decision == "b":
            medium_game()
        # Start hard mode when the player enters "c".
        elif user_decision == "c":
            hard_game()
        else:
            # Display an error when the menu choice is not A, B, or C.
            print("Invalid choice. Please enter A, B, or C.")
            # Return to the menu and ask for a valid choice.
            continue

        # Ask whether the player wants to start another round.
        again = input("Would you like to play again? (y/n): ").strip().lower()
        # End the menu loop unless the player enters "y".
        if again != "y":
            # Display a closing message before leaving the program.
            print("Thank you for playing!")
            # Stop the while loop and finish the program.
            break


# This condition is True only when this file is run directly, not imported.
if __name__ == "__main__":
    # Start the game by calling the main menu function.
    main()
