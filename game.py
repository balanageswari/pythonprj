import random

print("🎮 Welcome to Number Guessing Game")

while True:
    # Difficulty selection
    print("\nSelect Difficulty:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        max_num = 50
        attempts = 10
    elif choice == "2":
        max_num = 100
        attempts = 7
    elif choice == "3":
        max_num = 200
        attempts = 5
    else:
        print("Invalid choice!")
        continue

    secret_number = random.randint(1, max_num)

    print(f"\nGuess the number between 1 and {max_num}")
    print(f"You have {attempts} attempts")

    score = 100

    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))

            if guess < secret_number:
                print("⬆ Too low!")
            elif guess > secret_number:
                print("⬇ Too high!")
            else:
                print("\n🎉 Congratulations! You guessed correctly!")
                print("🏆 Score:", score)
                break

            attempts -= 1
            score -= 10
            print("Attempts left:", attempts)

        except ValueError:
            print("Please enter numbers only!")

    if attempts == 0:
        print("\n❌ Game Over!")
        print("Correct number was:", secret_number)

    play_again = input("\nPlay again? (yes/no): ").lower()
    if play_again != "yes":
        print("👋 Thanks for playing!")
        break
