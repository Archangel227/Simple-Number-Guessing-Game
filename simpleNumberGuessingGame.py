# IMPORT
import time
import random

# VARIABLES
playing = False

difficulty = {
    "easy": 100,
    "medium": 1000,
    "hard": 10000,
}

# INTRODUCTION
print("Welcome to Number Guessing Game!")
time.sleep(2)
print("You will try to guess the number I have in mind.")
time.sleep(4)
print("The catch is I can only hint you if your guess is higher or lower.")
time.sleep(3)

# DIFFICULTY SELECTION

while True:
    
    difficultyInput = input("Before anything else, kindly select your preferred difficulty (Easy, Medium, Hard):").casefold()

    if difficultyInput not in ["easy","medium","hard"]:
        print("Invalid difficulty! Try again.")
        continue
    else:
        count = difficulty[difficultyInput]
        break

playing = True

# MAIN
while playing:

    print("Alright, the number is from 1 to " + str(count))

    # PICKING THE NUMBER
    randomNumber = random.randint(1, count)
    guessCounter = 0
    
    time.sleep(1)

    while True:
    
        guess = input("What's my number? ")
        
        # NOT AN INTEGER
        try:
            guessNumber = int(guess)
        except ValueError:
            print("That's not a number! Try again.")
            guessCounter += 1
            time.sleep(2)
            continue

        # NOT WITHIN RANGE
        if 1 > guessNumber or guessNumber > count:
            print("That's not within the range of 1 - " + str(count) + "! Try again.")
            guessCounter += 1
            time.sleep(2)
            continue
        
        # GOOD PLAY
        if guessNumber == randomNumber:
            print("That's correct, nice one!")
            guessCounter += 1
            time.sleep(2)
            print("It took you a total of " + str(guessCounter) + " guesses!")
            break
        elif guessNumber > randomNumber:
            print("It's lower!")
            guessCounter += 1
            time.sleep(2)
            continue
        elif guessNumber < randomNumber:
            print("It's higher!")
            guessCounter += 1
            time.sleep(2)
            continue
    
    time.sleep(2)
    
    # REPLAY OPTION
    
    while True:
        
        nextGame = input("Wanna play again? Y/N ").casefold()
        
        if nextGame in ["y","yes"]:
            print("Alright, let me think of another one...")
            time.sleep(4)
            print("Got it!")
            time.sleep(1)
            break
        elif nextGame in ["n","no"]:
            print("Thanks for playing!")
            playing = False
            break
        else:
            print("Invalid answer.")
            continue
    
    
    
        
        
    
    
    

    
