Basic Calculator Program - README
Overview
This Python program implements a simple command-line calculator that performs basic arithmetic operations (addition, subtraction, multiplication, division) on two user-provided numbers. The program features intuitive input prompts, error handling, and formatted output display.

Features
Supports four fundamental operations: + (addition), - (subtraction), * (multiplication), / (division)

Handles decimal numbers

Prevents division by zero errors

Validates mathematical operator input

Displays calculations in a clear, user-friendly format

Graceful error handling for invalid inputs

Requirements
Python 3.x installed on your system

How to Run
Save the program as calculator.py

Open a terminal/command prompt

Navigate to the directory containing the file

Run the program using:

bash
python calculator.py
Program Code
python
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
Usage Examples
Addition
text
Enter first number: 15
Enter second number: 7
Enter operation (+, -, *, /): +
15.0 + 7.0 = 22.0
Subtraction
text
Enter first number: 20.5
Enter second number: 3.2
Enter operation (+, -, *, /): -
20.5 - 3.2 = 17.3
Multiplication
text
Enter first number: 12
Enter second number: 5
Enter operation (+, -, *, /): *
12.0 * 5.0 = 60.0
Division
text
Enter first number: 100
Enter second number: 4
Enter operation (+, -, *, /): /
100.0 / 4.0 = 25.0
Error Handling - Division by Zero
text
Enter first number: 10
Enter second number: 0
Enter operation (+, -, *, /): /
Error: Division by zero is not allowed.
Error Handling - Invalid Operator
text
Enter first number: 5
Enter second number: 3
Enter operation (+, -, *, /): x
Error: Invalid operation. Please use +, -, *, or /.
How It Works
The program prompts the user to enter two numbers and an operator

Inputs are converted to appropriate data types (floats for numbers)

The program validates the operator and checks for division by zero

Based on the operator, the corresponding arithmetic operation is performed

The result is displayed in a formatted equation

The program exits after showing the result or an error message

Possible Improvements
Add support for more operations (modulus, exponentiation)

Implement continuous calculation mode

Add history of previous calculations

Create a graphical user interface (GUI)

Add unit testing for all operations and edge cases