### IMPORT ###

import time
import random

### VARIABLES ###

DIFFICULTIES = {
    "easy": 100,
    "medium": 1000,
    "hard": 10000,
}

### FUNCTIONS ###

def introduction():
    print("Welcome to Number Guessing Game!")
    time.sleep(2)
    print("You will try to guess the number I have in mind.")
    time.sleep(4)
    print("The catch is I can only hint you if your guess is higher or lower.")
    time.sleep(3)

def select_difficulty():    
    while True:
        difficulty_input = input("Before anything else, kindly select your preferred difficulty (Easy, Medium, Hard): ").casefold()
    
        if difficulty_input not in ["easy","medium","hard"]:
            print("Invalid difficulty! Try again.")
            continue
        
        return DIFFICULTIES[difficulty_input]
         
def play_game(count):
    print("Alright, the number is from 1 to " + str(count))

    # PICKING THE NUMBER
    random_number = random.randint(1, count)
    guess_counter = 0
    
    time.sleep(1)

    while True:
    
        guess = input("What's my number? ")
        
        # NOT AN INTEGER
        try:
            guess_number = int(guess)
        except ValueError:
            print("That's not a number! Try again.")
            time.sleep(1)
            continue

        # NOT WITHIN RANGE
        if 1 > guess_number or guess_number > count:
            print("That's not within the range of 1 - " + str(count) + "! Try again.")
            time.sleep(1)
            continue
        
        # GOOD PLAY
        if guess_number == random_number:
            print("That's correct, nice one!")
            guess_counter += 1
            break
        elif guess_number > random_number:
            print("It's lower!")
            guess_counter += 1
            time.sleep(1)
            continue
        elif guess_number < random_number:
            print("It's higher!")
            guess_counter += 1
            time.sleep(1)
            continue
    time.sleep(2)
    return guess_counter

def ask_replay():
    while True:
        
        next_game = input("Wanna play again? Y/N ").casefold()
        
        if next_game in ["y","yes"]:
            print("Alright, let me think of another one...")
            time.sleep(4)
            print("Got it!")
            time.sleep(1)
            return True
        elif next_game in ["n","no"]:
            print("Thanks for playing!")
            return False
        else:
            print("Invalid answer.")
            continue

### MAIN ###

introduction()

count = select_difficulty()

while True:
    
    guesses = play_game(count)
    
    time.sleep(1)
    
    print(f"It took you a total of {guesses} guesses!")
    
    time.sleep(1)
    
    if not ask_replay():
        break
    continue
