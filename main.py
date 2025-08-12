import random
print('''
 ''')

RANDOM_NUMBER = random.randint(1,100)

def check_answer(user_guess, random_number):
    if user_guess > random_number:
        return "Too High!"
    elif user_guess < random_number:
        return "Too Low!"
    else:
        return f"You Got It! The Answer Was {random_number}!"

def easy_or_hard():
    mode = input("Choose a Difficulty. Would you like 'Easy' or 'Hard'?: ").lower()
    if mode == "easy":
        return 10
    elif mode == "hard":
        return 5
    else:
        return "That Is Not a Valid Number!"

def play_game():
    global RANDOM_NUMBER

    print("Welcome to The Number Guessing Game!")
    lives = easy_or_hard()
    print("I am Thingking of a Number Between 1 and 100...")
    print("\n")

    while lives != 0:
        print(f"You Have {lives} Guesses Left!")
        guess = int(input("What is Your Guess?: "))
        print(" ")

        guess_check = check_answer(guess, RANDOM_NUMBER)
        print(guess_check)

        if guess_check == "Too High!":
            lives -= 1
            continue
        elif guess_check == "Too Low!":
            lives -= 1
            continue
        else:
            break

    if lives == 0:
        print(f"You Lose! The Number Was {RANDOM_NUMBER}!")

play_game()