# ============================================
# CodSoft Python Internship
# Task 2 - Simple Calculator
# Developed by: Deepanshu Sharma
# ============================================

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


def calculator():
    print("=" * 40)
    print("      SIMPLE CALCULATOR")
    print("=" * 40)

    while True:
        try:
            num1 = float(input("\nEnter First Number: "))
            num2 = float(input("Enter Second Number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        print("\nChoose an Operation")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == '1':
            print(f"\nResult = {add(num1, num2)}")

        elif choice == '2':
            print(f"\nResult = {subtract(num1, num2)}")

        elif choice == '3':
            print(f"\nResult = {multiply(num1, num2)}")

        elif choice == '4':
            print(f"\nResult = {divide(num1, num2)}")

        elif choice == '5':
            print("\nThank you for using the Calculator!")
            break

        else:
            print("\nInvalid Choice!")

        again = input("\nDo you want another calculation? (y/n): ").lower()

        if again != 'y':
            print("\nThank you for using the Calculator!")
            break


calculator()