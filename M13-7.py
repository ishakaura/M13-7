
# Winning Chances Program

import random

print("WHAT ARE YOUR WINNING CHANCES?")

winning_number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == winning_number:
    print("Congratulations! You WIN!")
else:
    print("Sorry! You LOST.")
    
print("Winning Number:", winning_number)

# Calculate winning probability
total_numbers = 10
winning_numbers = 1

probability = winning_numbers / total_numbers

print("Your Winning Probability:", probability)
print("Winning Chance:", probability * 100, "%")

