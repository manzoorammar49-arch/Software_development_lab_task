#Purpose: The five Week 5 practice tasks in one file.
#Spec: Variables, an age checker, a number guessing game, times tables and a menu, each separated by a blank line.
#Logic: Each practice runs one after the other. While loops with try and except stop bad input where the user types something.

import random


# Practice 1 - variables
fileCount = 0
fileSize = None
fileCount += 1
fileSize = 1000
print(f"The number of files is {fileCount}, the file size is [{fileSize}].")
print("\n")


# Practice 2 - age checker
while True:
    try:
        age = int(input("Enter your age: "))
        if 0 <= age <= 120:
            break
        print("Please enter an age between 0 and 120.")
    except ValueError:
        print("That's not a number, try again.")

if age < 18:
    print("You are a child.")
elif age < 66:
    print("You are an adult.")
else:
    print("You are a pensioner.")
print("\n")


# Practice 3 - number guessing game
randomNumber = random.randint(1, 100)
guesses = 0

while True:
    try:
        guess = int(input("Guess a number from 1 to 100: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if guess < 1 or guess > 100:
        print("Your guess must be between 1 and 100.")
        continue

    guesses = guesses + 1
    if guess < randomNumber:
        print("Wrong, the number is higher.")
    elif guess > randomNumber:
        print("Wrong, the number is lower.")
    else:
        print(f"Correct! You got it in {guesses} guesses.")
        break
print("\n")


# Practice 4 - times tables
for i in range(1, 13):
    print(f"12 x {i} = {12 * i}")
print()

for table in range(1, 13):
    for i in range(1, 13):
        print(f"{table} x {i} = {table * i}")
    print()
print("\n")


# Practice 5 - menu
print("1: Play game")
print("2: View scores")
print("3: Settings")
print("4: Help")
print("5: Exit")

while True:
    try:
        choice = int(input("Enter your choice (1-5): "))
        if 1 <= choice <= 5:
            break
        print("Choice must be between 1 and 5.")
    except ValueError:
        print("That's not a number, try again.")

if choice == 1:
    print("Starting the game...")
elif choice == 2:
    print("Showing scores...")
elif choice == 3:
    print("Opening settings...")
elif choice == 4:
    print("Showing help...")
else:
    print("Goodbye!")