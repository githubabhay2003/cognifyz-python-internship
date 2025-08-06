def reverse_string(input_string):
    """
    Reverses a given string.

    Args:
        input_string: The string to be reversed.

    Returns:
        The reversed string.
    """
    return input_string[::-1]

# --- Interactive Example ---
# Prompt the user to enter a string.
user_input = input("Please enter a string you want to reverse: ")

# Call the function with the user's input.
reversed_output = reverse_string(user_input)

# Display the result.
print(f"The original string was: '{user_input}'")
print(f"The reversed string is: '{reversed_output}'")