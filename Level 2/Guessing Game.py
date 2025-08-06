import random

def guessing_game():
    """
    A number guessing game where the user tries to guess a number between 1 and 100.
    """
    # Generate a random number between 1 and 100.
    secret_number = random.randint(1, 100)
    attempts = 0
    guess = 0

    print("Welcome to the Guessing Game!")
    print("I'm thinking of a number between 1 and 100. Can you guess it?")

    # Loop until the user guesses the correct number.
    while guess != secret_number:
        try:
            # Get the user's guess.
            guess = int(input("Enter your guess: "))
            attempts += 1

            # Provide hints.
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                # The guess is correct.
                print(f"Congratulations! You guessed the number {secret_number} correctly!")
                print(f"It took you {attempts} attempts.")
        
        except ValueError:
            # Handle cases where the input is not a number.
            print("Invalid input. Please enter a whole number.")

# --- Start the game ---
guessing_game()