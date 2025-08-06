def temperature_converter():
    """
    Converts a temperature between Celsius and Fahrenheit based on user input.
    """
    # Use a try-except block to handle non-numeric input gracefully.
    try:
        # 1. Get the temperature value from the user.
        temp_value = float(input("Enter the temperature value: "))

        # 2. Get the unit from the user.
        unit = input("Enter the unit of measurement (C for Celsius, F for Fahrenheit): ").upper()

        # 3. Perform the conversion based on the unit.
        if unit == 'C':
            # Convert Celsius to Fahrenheit
            converted_temp = (temp_value * 9/5) + 32
            print(f"{temp_value}°C is equal to {converted_temp:.2f}°F")
        elif unit == 'F':
            # Convert Fahrenheit to Celsius
            converted_temp = (temp_value - 32) * 5/9
            print(f"{temp_value}°F is equal to {converted_temp:.2f}°C")
        else:
            # Handle invalid unit input.
            print("Invalid unit of measurement. Please enter 'C' or 'F'.")

    except ValueError:
        # This message is shown if the user enters a non-numeric temperature.
        print("Invalid input. Please enter a numerical value for the temperature.")

# --- Run the converter ---
temperature_converter()