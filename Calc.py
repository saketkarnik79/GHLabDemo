# Function for addition
def add(a, b):
    return a + b


# Function for subtraction
def subtract(a, b):
    return a - b


# Function for multiplication
def multiply(a, b):
    return a * b


# Function for division
def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


# Function for modulus
def modulus(a, b):
    if b == 0:
        return "Error: Modulus by zero is not allowed."
    return a % b


# Function to display menu
def display_menu():
    print("\n===== CALCULATOR MENU =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exit")


# Main function
def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ")

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid choice. Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                result = add(num1, num2)

            elif choice == "2":
                result = subtract(num1, num2)

            elif choice == "3":
                result = multiply(num1, num2)

            elif choice == "4":
                result = divide(num1, num2)

            elif choice == "5":
                result = modulus(num1, num2)

            print("Result:", result)

        except ValueError:
            print("Error: Please enter valid numbers.")


# Entry point of the program
if __name__ == "__main__":
    main()
