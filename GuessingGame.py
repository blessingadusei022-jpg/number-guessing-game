import os
import random
import json
SCORES_FILES = "scores.json"
def save_to_json(mode, score, attempts):
    if os.path.exists(SCORES_FILES):
        with open(SCORES_FILES, "r") as f:
            data = json.load(f)
    else:
        data =[]

    data.append({"mode": mode,
                 "score": score,
                 "attempts": attempts
    })
    with open(SCORES_FILES, "w") as f:
        json.dump(data, f,indent=4)
    print(f"Result saved to {SCORES_FILES}!")

def easy_game():
        attempts = 0
        easy_task = random.randint(1, 10)
        while True:
            try:
                request = int(input("Enter a number between 1 and 10: "))
                if request < 1 or request > 10:
                    print("Out of range")
                elif request < easy_task:
                    print("Your answer is too low")
                elif request > easy_task:
                    print("Your answer is too high")
                elif request == easy_task:
                    attempts += 1
                    score_easy = max(0,10 - attempts)
                    print("Your answer is correct!")
                    print(f"Your score is {score_easy}")
                    save_to_json("easy",score_easy,attempts)
                    break

            except ValueError:
                print("Please enter a valid number")
                continue


def medium_game():
        attempts = 0
        medium_task = random.randint(1, 20)
        while True:
            try:
                request = int(input("Enter a number between 1 and 20: "))
                if request < 1 or request > 20:
                    print("Out of range")
                elif request < medium_task:
                    print("Your answer is too low")
                elif request > medium_task:
                    print("Your answer is too high")
                elif request == medium_task:
                    attempts += 1
                    score_medium = 20 - attempts
                    print(f"Y"
                          f"our answer is correct you tried it in {attempts} attempts")
                    print(f"Your score is {score_medium}")
                    save_to_json("medium", score_medium, attempts)
                    break

            except ValueError:
                print("Please enter a valid number")
                continue
            attempts += 1
            if attempts == 5:
                print(f"Game over the answer was {medium_task}")
                save_to_json("medium", 0, attempts)
                break

def hard_game():
        attempts = 0
        hard_task = random.randint(1, 30)
        while True:
            try:
                request = int(input("Enter a number between 1 and 30: "))
                if request < 1 or request > 30:
                    print("Out of range")
                elif request > hard_task:
                    print("Your answer is too high")
                elif request < hard_task:
                    print("Your answer is too low")
                elif request == hard_task:
                    attempts += 1
                    score_hard = 30 - attempts
                    print("Your answer is correct!")
                    print(f"Your score is {score_hard}")
                    print(f"You tried it in {attempts} attempts")
                    save_to_json("hard", score_hard, attempts)
                    break


            except ValueError:
                print("Enter a valid number")
                continue
            attempts += 1
            if attempts == 3:
                print(f"Game over the answer was {hard_task}")
                save_to_json("hard", 0, attempts)
                break

while True:
    user_decision = input("""Choose a letter that assign to the difficulty of the game you want to play 
    ((A)Easy,(B)medium/(C)hard): """)
    if user_decision.lower() == "a":
        easy_game()
    elif user_decision.lower() == "b":
        medium_game()
    elif user_decision.lower() == "c":
        hard_game()
    else:
        print("Invalid input")
        continue
    if user_decision.lower() != "a" and user_decision.lower() != "b" and user_decision.lower() != "c":
        print("Please enter a valid respond")



    again = input("Would you like to play again? (y/n)")
    if again.lower() == "y":
        continue
    elif again.lower() == "n":
        print("Thank you for playing")
        break




