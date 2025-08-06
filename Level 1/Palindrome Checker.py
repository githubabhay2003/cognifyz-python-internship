def is_palindrome(input_string):
    """
    Checks if a string is a palindrome, ignoring case, spaces, and punctuation.

    Args:
        input_string: The string to check.

    Returns:
        True if the string is a palindrome, False otherwise.
    """
    # 1. Clean the string: convert to lowercase and remove non-alphanumeric characters.
    # We can build a new string containing only the characters we want to keep.
    cleaned_string = ""
    for char in input_string:
        if char.isalnum(): # isalnum() checks if a character is a letter or number.
            cleaned_string += char.lower()

    # 2. Compare the cleaned string with its reverse.
    return cleaned_string == cleaned_string[::-1]

# --- Interactive Example ---
# Get input from the user.
user_string = input("Enter a word or phrase to check if it's a palindrome: ")

# Call the function and print the result.
if is_palindrome(user_string):
    print(f"Yes, '{user_string}' is a palindrome!")
else:
    print(f"No, '{user_string}' is not a palindrome.")