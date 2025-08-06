def generate_fibonacci():
    """
    Generates and displays the Fibonacci sequence up to a number of terms
    specified by the user.
    """
    try:
        num_terms = int(input("Enter the number of Fibonacci terms to generate: "))

        if num_terms <= 0:
            print("Please enter a positive number.")
            return

        # Initialize the first two numbers of the sequence.
        n1, n2 = 0, 1
        count = 0
        sequence = []

        # Generate the sequence.
        while count < num_terms:
            sequence.append(n1)
            # This is the core logic: the next number is the sum of the previous two.
            nth = n1 + n2
            # Update the values for the next iteration.
            n1 = n2
            n2 = nth
            count += 1

        print(f"\nThe Fibonacci sequence with {num_terms} terms is:")
        # The * allows us to print the list elements separated by spaces.
        print(*sequence)

    except ValueError:
        print("Invalid input. Please enter a whole number.")

# --- Run the function ---
generate_fibonacci()