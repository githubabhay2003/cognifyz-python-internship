import string

def check_password_strength(password):
    """
    Evaluates the strength of a password based on a set of criteria.

    Args:
        password: The password string to evaluate.

    Returns:
        A string indicating the password's strength and a list of feedback points.
    """
    length_criteria = len(password) >= 8
    uppercase_criteria = any(c.isupper() for c in password)
    lowercase_criteria = any(c.islower() for c in password)
    digit_criteria = any(c.isdigit() for c in password)
    special_char_criteria = any(c in string.punctuation for c in password)

    # Calculate strength score
    criteria_met = [
        length_criteria,
        uppercase_criteria,
        lowercase_criteria,
        digit_criteria,
        special_char_criteria
    ]
    score = sum(criteria_met)

    # Provide feedback based on the score
    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Moderate"
    elif score == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    # Generate detailed feedback for the user
    feedback = []
    if not length_criteria:
        feedback.append("Password should be at least 8 characters long.")
    if not uppercase_criteria:
        feedback.append("Password should contain at least one uppercase letter.")
    if not lowercase_criteria:
        feedback.append("Password should contain at least one lowercase letter.")
    if not digit_criteria:
        feedback.append("Password should contain at least one digit.")
    if not special_char_criteria:
        feedback.append("Password should contain at least one special character (e.g., !@#$%).")

    return strength, feedback

# --- Interactive Example ---
user_password = input("Enter a password to check its strength: ")
strength_level, feedback_list = check_password_strength(user_password)

print(f"\nPassword Strength: {strength_level}")
if feedback_list:
    print("Suggestions for improvement:")
    for item in feedback_list:
        print(f"- {item}")
else:
    print("This is an excellent password!")