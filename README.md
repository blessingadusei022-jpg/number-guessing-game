# Number Guessing Game

A beginner-friendly Python command-line game where the player tries to guess a randomly generated number. The game includes three difficulty levels and saves completed game results in a JSON file.

## Features

- Three difficulty levels:
  - **Easy:** Guess a number from 1 to 10 with unlimited valid attempts.
  - **Medium:** Guess a number from 1 to 20 with 5 attempts.
  - **Hard:** Guess a number from 1 to 30 with 3 attempts.
- Helpful feedback when a guess is too high or too low.
- Input validation for invalid and out-of-range guesses.
- Score calculation based on the number of attempts.
- Saves game results in `scores.json`.
- Option to play multiple rounds.

## Technologies

- Python 3
- Built-in modules: `random`, `json`, and `os`

No external packages are required.

## How to Run

1. Install Python 3.
2. Clone this repository:

   ```bash
   git clone https://github.com/blessingadusei022-jpg/number-guessing-game.git
   ```

3. Open the project folder:

   ```bash
   cd number-guessing-game
   ```

4. Run the game:

   ```bash
   python GuessingGame.py
   ```

## How to Play

1. Choose a difficulty by entering **A**, **B**, or **C**.
2. Enter a whole-number guess when prompted.
3. Follow the hints to find the secret number.
4. Your result is saved after the round ends.
5. Choose whether to play another round.

## Data Storage

The game creates a `scores.json` file in the working directory to store each round's difficulty, score, and number of attempts.

## Concepts Practised

- Variables, loops, and conditional statements
- Functions and function arguments
- Input validation and exception handling
- Random number generation
- Reading and writing JSON files

## Future Improvements

- Add a leaderboard showing the highest scores.
- Add dates and times to saved results.
- Write automated tests for the game logic.

---

This is a learning project built to practise Python fundamentals.
