"""
Number Guessing Game
The program picks a random number from 1 to 100; you guess until you get it right.
"""

import random


def play_round():
    """Play one round of the guessing game. Returns number of guesses used."""
    secret = random.randint(1, 100)
    guesses = 0

    print("\nI'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        guesses += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You got it in {guesses} guess{'es' if guesses != 1 else ''}.")
            return guesses


def main():
    print("Welcome to the Number Guessing Game!")

    while True:
        play_round()

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y" and again != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
