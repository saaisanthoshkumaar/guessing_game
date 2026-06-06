import random


def get_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")

    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == "1":
            return 50, 10
        if choice == "2":
            return 100, 7
        if choice == "3":
            return 200, 5
        print("Invalid choice! Try again.")


def play_game():
    max_number, attempts = get_difficulty()
    secret_number = random.randint(1, max_number)
    score = 0

    print(f"\nI have selected a number between 1 and {max_number}")
    print(f"You have {attempts} attempts. Good luck!")

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"\nAttempt {attempt}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess == secret_number:
            score = (attempts - attempt + 1) * 10
            print(f"Correct! You guessed the number in {attempt} attempts.")
            print(f"Your score: {score}")
            return score

        if guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        if attempt == attempts // 2:
            if secret_number % 2 == 0:
                print("Hint: The number is EVEN")
            else:
                print("Hint: The number is ODD")

    print(f"\nGame Over! The number was {secret_number}")
    print(f"Your score: {score}")
    return score


def main():
    total_score = 0

    print("Welcome to the Number Guessing Game!")

    while True:
        score = play_game()
        total_score += score

        print(f"\nTotal Score: {total_score}")

        again = input("\nDo you want to play again? (y/n): ").lower()
        if again != "y":
            print("\nThanks for playing!")
            break


if __name__ == "__main__":
    main()
