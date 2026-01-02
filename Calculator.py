import time

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Error: Division by zero is not allowed.")
        return None
    return a / b

def main():

    while True:

        print("""=========================
    Simple Calculator
=========================
    \nSelect operation:
            """)
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("\nEnter choice: ")

        if choice == '5':
            print("\nExiting the calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("\nEnter first number: "))
                num2 = float(input("\nEnter second number: "))
            except ValueError:
                print("Error: Please enter valid numbers.")
                continue

            if choice == '1':
                print(f"\n{num1} + {num2} = {add(num1, num2)}")
                time.sleep(2)
            elif choice == '2':
                print(f"\n{num1} - {num2} = {subtract(num1, num2)}")
                time.sleep(2)

            elif choice == '3':
                print(f"\n{num1} * {num2} = {multiply(num1, num2)}")
                time.sleep(2)

            elif choice == '4':
                result = divide(num1, num2)
                if result is not None:
                    print(f"\n{num1} / {num2} = {result}")
                    time.sleep(2)

        else:
            print("\nInvalid input")

if __name__ == "__main__":
    main()