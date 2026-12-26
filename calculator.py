def get_number():
    while True:
        try:
            return float(input("Enter a number: "))
        except ValueError:
            print("Invalid input! Enter a valid number.")


def calculator():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        return

    a = get_number()
    b = get_number()

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b == 0:
            print("Cannot divide by zero!")
        else:
            print("Result:", a / b)


def unit_converter():
    print("1. Kilometres to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Enter your choice: ")

    if choice == "1":
        km = get_number()
        print("Miles:", round(km * 0.621371, 2))
    elif choice == "2":
        c = get_number()
        print("Fahrenheit:", round((c * 9 / 5) + 32, 2))
    else:
        print("Invalid choice!")


def currency_converter():
    usd = get_number()
    rate = 85
    print("INR:", round(usd * rate, 2))


while True:
    print("\n===== SMART CALCULATOR =====")
    print("1. Arithmetic Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter (USD to INR)")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()
    elif choice == "2":
        unit_converter()
    elif choice == "3":
        currency_converter()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Try again.")