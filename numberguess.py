
import random

print("=== Welcome to the Number Guessing Game ===")

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again 👇")
        elif guess > secret_number:
            print("Too high! Try again ☝️")
        else:
            print(f"🎉 Correct! The number was {secret_number}.")
            print(f"You guessed it in {attempts} attempts!")
            break
    except ValueError:
        print("⚠️ Please enter a valid number!")
print("Thank you for playing the Number Guessing Game! Goodbye! 👋")