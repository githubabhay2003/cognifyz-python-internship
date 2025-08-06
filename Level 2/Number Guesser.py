import random

def number_guesser_v2():
    """
    An enhanced number guessing game where the user specifies the range.
    """
    print("Welcome to the Number Guesser V2!")

    # 1. Get and validate the range from the user.
    while True:
        try:
            min_val = int(input("Enter the lower bound of the range: "))
            max_val = int(input("Enter the upper bound of the range: "))
            
            if min_val >= max_val:
                print("Invalid range. The lower bound must be less than the upper bound. Please try again.")
                continue # Ask for the range again.
            
            break # Exit the loop if the range is valid.

        except ValueError:
            print("Invalid input. Please enter whole numbers for the range.")

    # 2. Generate the secret number within the specified range.
    secret_number = random.randint(min_val, max_val)
    attempts = 0
    guess = None

    print(f"\nI've picked a number between {min_val} and {max_val}. Let's see if you can guess it!")

    # 3. The main game loop.
    while guess != secret_number:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"\nWell done! You guessed the number {secret_number} correctly.")
                print(f"It took you {attempts} attempts to find it.")

        except ValueError:
            print("That's not a number! Please enter a valid number.")

# --- Start the game ---
number_guesser_v2()