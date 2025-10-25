
import random

print("=== Rock Paper Scissors Game ===")
print("Choices: rock, paper, scissors")

while True:
    user_choice = input("\nEnter your choice: ").lower()
    options = ['rock', 'paper', 'scissors']

    if user_choice not in options:
        print("⚠️ Invalid choice! Please choose rock, paper, or scissors.")
        continue

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    # Determine winner
    if user_choice == computer_choice:
        print("It's a tie! 🤝")
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        print("🎉 You win!")
    else:
        print("💻 Computer wins!")

    # Ask to play again
    play_again = input("Play again? (y/n): ").lower()
    if play_again != 'y':
        print("Thanks for playing! 👋")
        break
