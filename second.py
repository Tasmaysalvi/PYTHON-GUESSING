import random

def choose_difficulty():
    print("Select difficulty level:")
    print("1. Easy (1–50)")
    print("2. Medium (1–100)")
    print("3. Hard (1–200)")

    while True:
        choice = input("Enter 1, 2, or 3: ")
        if choice == '1':
            return 1, 50
        elif choice == '2':
            return 1, 100
        elif choice == '3':
            return 1, 200
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def play_game():
    low, high = choose_difficulty()
    number_to_guess = random.randint(low, high)
    attempts = 0

    print(f"\n I'm thinking of a number between {low} and {high}. Can you guess it?")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                score = max(100 - (attempts - 1) * 5, 0)
                print(f"\n Congratulations! You guessed it in {attempts} attempts.")
                print(f" Your score: {score}")
                break
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    play_game()
