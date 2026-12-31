# Menu-Driven Calculator and Unit Converter

def get_number(prompt):
    """Read a valid number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_choice():
    """Read a valid menu choice."""
    while True:
        choice = input("Enter your choice (1-8): ").strip()
        if choice in ("1", "2", "3", "4", "5", "6", "7", "8"):
            return choice
        print("Invalid choice! Please select a number from 1 to 8.")


def arithmetic():
    print("\n--- Arithmetic Operations ---")
    a = get_number("Enter the first number: ")
    b = get_number("Enter the second number: ")

    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        operation = input("Choose operation (1-4): ").strip()
        if operation in ("1", "2", "3", "4"):
            break
        print("Invalid operation! Choose from 1 to 4.")

    if operation == "1":
        print("Result:", a + b)
    elif operation == "2":
        print("Result:", a - b)
    elif operation == "3":
        print("Result:", a * b)
    elif operation == "4":
        if b == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print("Result:", a / b)


def km_to_miles():
    print("\n--- Kilometres to Miles ---")
    km = get_number("Enter distance in kilometres: ")
    miles = km * 0.621371
    print(f"{km} km = {miles:.2f} miles")


def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit ---")
    celsius = get_number("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius} °C = {fahrenheit:.2f} °F")


def main():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Addition, Subtraction, Multiplication, Division")
        print("2. Kilometres to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Exit")
        print("================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            arithmetic()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
