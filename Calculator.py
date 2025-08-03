def main():
    # Get user inputs
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /): ").strip()

    # Perform calculation based on operation
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    else:
        print("Error: Invalid operation. Please use +, -, *, or /.")
        return

    # Display formatted result
    print(f"{num1} {operation} {num2} = {result}")

if __name__ == "__main__":
    main()