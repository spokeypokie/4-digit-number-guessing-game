import random

correct_number = random.randint(1000, 9999)
guessed_number = 0
guesses = 0

while guessed_number != correct_number:
    guessed_number = int(input("Guess a random 4 digit number: "))
    if guessed_number != correct_number:
        print("Incorrect guess")
        guesses += 1
    else:
        print("Correct!")
        print(f"It took you {guesses} guesses to get the right answer.")
