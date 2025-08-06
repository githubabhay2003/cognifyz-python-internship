def simple_calculator():
    """
    A simple command-line calculator that performs basic arithmetic operations.
    """
    try:
        # 1. Get the first number.
        num1 = float(input("Enter the first number: "))

        # 2. Get the operator.
        operator = input("Enter an operator (+, -, *, /, %): ")

        # 3. Get the second number.
        num2 = float(input("Enter the second number: "))

        # 4. Perform the operation based on the operator.
        if operator == '+':
            result = num1 + num2
            print(f"The result is: {num1} + {num2} = {result}")
        elif operator == '-':
            result = num1 - num2
            print(f"The result is: {num1} - {num2} = {result}")
        elif operator == '*':
            result = num1 * num2
            print(f"The result is: {num1} * {num2} = {result}")
        elif operator == '/':
            # 5. Handle division by zero.
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"The result is: {num1} / {num2} = {result}")
        elif operator == '%':
            # Handle modulus with zero.
            if num2 == 0:
                print("Error: Modulus by zero is not allowed.")
            else:
                result = num1 % num2
                print(f"The result is: {num1} % {num2} = {result}")
        else:
            # 6. Handle invalid operator.
            print("Invalid operator. Please use one of: +, -, *, /, %")

    except ValueError:
        # Handle cases where input is not a number.
        print("Invalid input. Please enter valid numbers.")

# --- Run the calculator ---
simple_calculator()