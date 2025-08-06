def is_valid_email(email):
    """
    Validates an email address based on basic format rules.

    Args:
        email: The string to be validated.

    Returns:
        True if the email is valid, False otherwise.
    """
    # Rule 1: Must contain exactly one "@" symbol.
    if email.count('@') != 1:
        return False

    # Split the email into local part and domain part.
    local_part, domain_part = email.split('@')

    # Rule 3 & 4: Local and domain parts cannot be empty.
    if not local_part or not domain_part:
        return False
        
    # Rule 5: Check for invalid starting/ending characters.
    if email.startswith('.') or email.endswith('.') or email.startswith('@') or email.endswith('@'):
        return False

    # Rule 2: Domain must contain at least one "." and it can't be the first or last character of the domain.
    if '.' not in domain_part or domain_part.startswith('.') or domain_part.endswith('.'):
        return False

    # If all checks pass, the email is considered valid.
    return True

# --- Interactive Example ---
# Prompt the user to enter an email address.
email_to_check = input("Enter an email address to validate: ")

# Call the function and display the result.
if is_valid_email(email_to_check):
    print(f"'{email_to_check}' is a valid email address.")
else:
    print(f"'{email_to_check}' is not a valid email address.")