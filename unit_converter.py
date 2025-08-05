# ------------------------------
# Smart Keyword Mapping for AI-style Mode
# ------------------------------
unit_keywords = {
    "temperature": [
        "celsius", "fahrenheit", "kelvin",
        "degree", "temp", "temperature", "centigrade", "deg"
    ],
    "distance": [
        "kilometers", "km", "miles", "mi", "meters", "m", "feet", "ft", "distance", "travel"
    ],
    "weight": [
        "kilograms", "kg", "grams", "g", "pounds", "lbs", "weight", "mass"
    ]
}

# Maps aliases to canonical unit names
unit_alias_map = {
    "kg": "kilograms",
    "g": "grams",
    "lbs": "pounds",
    "km": "kilometers",
    "mi": "miles",
    "m": "meters",
    "ft": "feet",
    "deg": "celsius",
    "degree": "celsius",
    "centigrade": "celsius",
    "temp": "celsius"
}


# unit_converter.py
# A CLI-based multi-unit converter: Temperature, Distance, and Weight
# Created by Kritika 💻


# ------------------------------
# Function: Convert Temperature
# ------------------------------
def convert_temperature():
    print("\n--- Temperature Conversion ---")
    print("Available units: celsius, fahrenheit, kelvin")

    from_unit = input("Convert from: ").lower()
    to_unit = input("Convert to: ").lower()

    try:
        value = float(input("Enter the value: "))
    except ValueError:
        print("Invalid number. Please enter a numeric value.")
        main()
        return

    result = None

    # Conversion logic
    if from_unit == "celsius":
        if to_unit == "fahrenheit":
            result = (value * 9/5) + 32
        elif to_unit == "kelvin":
            result = value + 273.15
        elif to_unit == "celsius":
            result = value
    elif from_unit == "fahrenheit":
        if to_unit == "celsius":
            result = (value - 32) * 5/9
        elif to_unit == "fahrenheit":
            result = value
    elif from_unit == "kelvin":
        if to_unit == "celsius":
            result = value - 273.15
        elif to_unit == "kelvin":
            result = value

    if result is not None:
        print(f"{value} {from_unit} is {result:.2f} {to_unit}")
    else:
        print("Sorry, conversion not supported or invalid input.")

    print("\nReturning to main menu...\n")
    main()


# ------------------------------
# Function: Convert Distance
# ------------------------------
def convert_distance():
    print("\n--- Distance Conversion ---")
    print("Available units: kilometers, miles, meters, feet")

    from_unit = input("Convert from: ").lower()
    to_unit = input("Convert to: ").lower()

    try:
        value = float(input("Enter the value: "))
    except ValueError:
        print("Invalid number. Please enter a numeric value.")
        main()
        return

    # Conversion factors between units
    conversion_factors = {
        "kilometers": {"miles": 0.621371, "meters": 1000, "feet": 3280.84},
        "miles": {"kilometers": 1.60934, "meters": 1609.34, "feet": 5280},
        "meters": {"kilometers": 0.001, "miles": 0.000621371, "feet": 3.28084},
        "feet": {"kilometers": 0.0003048, "miles": 0.000189394, "meters": 0.3048}
    }

    if from_unit in conversion_factors and to_unit in conversion_factors[from_unit]:
        result = value * conversion_factors[from_unit][to_unit]
        print(f"{value} {from_unit} is {result:.4f} {to_unit}")
    else:
        print("Sorry, conversion not supported or invalid units entered.")

    print("\nReturning to main menu...\n")
    main()



# ------------------------------
# Function: Convert Weight
# ------------------------------
def convert_weight():
    print("\n--- Weight Conversion ---")
    print("Available units: kilograms, pounds, grams")

    from_unit = input("Convert from: ").lower()
    to_unit = input("Convert to: ").lower()

    try:
        value = float(input("Enter the value: "))
    except ValueError:
        print("Invalid number. Please enter a numeric value.")
        main()
        return

    conversion_factors = {
        "kilograms": {"pounds": 2.20462, "grams": 1000},
        "pounds": {"kilograms": 0.453592, "grams": 453.592},
        "grams": {"kilograms": 0.001, "pounds": 0.00220462}
    }

    if from_unit in conversion_factors and to_unit in conversion_factors[from_unit]:
        result = value * conversion_factors[from_unit][to_unit]
        print(f"{value} {from_unit} is {result:.4f} {to_unit}")
    else:
        print("Sorry, conversion not supported or invalid units entered.")

    print("\nReturning to main menu...\n")
    main()

# ------------------------------
# Smart AI-style Input Parser
# ------------------------------
def smart_input_parser():
    print("\n🔍 Smart Conversion Mode Activated!")
    user_input = input("Type your conversion request (e.g., 'Convert 100 celsius to fahrenheit'): ").lower()

    selected_category = None
    from_unit = None
    to_unit = None

    for category, keywords in unit_keywords.items():
        for keyword in keywords:
            if keyword in user_input:
                selected_category = category
                break
        if selected_category:
            break

    words = user_input.split()
    all_units = sum(unit_keywords.values(), [])

    for i in range(len(words) - 2):
        raw_from = words[i]
        raw_to = words[i+2]
        if words[i+1] == "to" and raw_from in all_units and raw_to in all_units:
            from_unit = unit_alias_map.get(raw_from, raw_from)
            to_unit = unit_alias_map.get(raw_to, raw_to)
            break

    for category, keywords in unit_keywords.items():
        for keyword in keywords:
            if keyword in user_input:
                selected_category = category
                break

    value = None
    for word in words:
        try:
            value = float(word)
            break
        except:
            continue

    if selected_category and from_unit and to_unit and value is not None:
        print(f"\nDetected Category: {selected_category}")
        print(f"From: {from_unit} → To: {to_unit} | Value: {value}")

        if selected_category == "temperature":
            handle_temp(value, from_unit, to_unit)
        elif selected_category == "distance":
            handle_distance(value, from_unit, to_unit)
        elif selected_category == "weight":
            handle_weight(value, from_unit, to_unit)
    else:
        print("Sorry, I couldn’t fully understand your request.")
        main()
def handle_temp(value, from_unit, to_unit):
    result = None
    if from_unit == "celsius":
        if to_unit == "fahrenheit":
            result = (value * 9/5) + 32
        elif to_unit == "kelvin":
            result = value + 273.15
        elif to_unit == "celsius":
            result = value
    elif from_unit == "fahrenheit":
        if to_unit == "celsius":
            result = (value - 32) * 5/9
        elif to_unit == "fahrenheit":
            result = value
    elif from_unit == "kelvin":
        if to_unit == "celsius":
            result = value - 273.15
        elif to_unit == "kelvin":
            result = value
    if result is not None:
        print(f"\n✅ {value} {from_unit} is {result:.2f} {to_unit}")
    main()

def handle_distance(value, from_unit, to_unit):
    conversion_factors = {
        "kilometers": {"miles": 0.621371, "meters": 1000, "feet": 3280.84},
        "miles": {"kilometers": 1.60934, "meters": 1609.34, "feet": 5280},
        "meters": {"kilometers": 0.001, "miles": 0.000621371, "feet": 3.28084},
        "feet": {"kilometers": 0.0003048, "miles": 0.000189394, "meters": 0.3048}
    }
    try:
        result = value * conversion_factors[from_unit][to_unit]
        print(f"\n✅ {value} {from_unit} is {result:.4f} {to_unit}")
    except:
        print("Conversion not supported.")
    main()

def handle_weight(value, from_unit, to_unit):
    conversion_factors = {
        "kilograms": {"pounds": 2.20462, "grams": 1000},
        "pounds": {"kilograms": 0.453592, "grams": 453.592},
        "grams": {"kilograms": 0.001, "pounds": 0.00220462}
    }
    try:
        result = value * conversion_factors[from_unit][to_unit]
        print(f"\n✅ {value} {from_unit} is {result:.4f} {to_unit}")
    except:
        print("Conversion not supported.")
    main()


# ------------------------------
# Function: Main Menu
# ------------------------------
def main():
    print("\n==============================")
    print("  Welcome to the Multi-Unit Converter!")
    print("==============================")
    print("Choose a conversion category:")
    print("1. Temperature")
    print("2. Distance")
    print("3. Weight")
    print("4. Exit")
    print("5. Smart Input Mode (AI Style 🤖)")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        convert_temperature()
    elif choice == '2':
        convert_distance()
    elif choice == '3':
        convert_weight()
    elif choice == '4':
        print("Thank you for using the converter. Goodbye!")
    elif choice == '5':
        smart_input_parser()
    else:
        print("Invalid choice. Please try again.")
        main()



# ------------------------------
# Entry Point
# ------------------------------
if __name__ == "__main__":
    main()
