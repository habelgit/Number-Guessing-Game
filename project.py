import random

print("Welcome to the number guessing game!")

realnumber = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Guess a number (1-10): "))
    attempts += 1

    if guess > 10 or guess < 1:
        print("Please enter a number between 1 and 10.")
    elif guess > realnumber:
        print("Too high!")
    elif guess < realnumber:
        print("Too low!")
    else:
        print("Correct! You guessed it in", attempts, "attempts.")
        break