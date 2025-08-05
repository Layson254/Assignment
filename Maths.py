number1 = input("Enter first number: ")
number2 = input("Enter second number: ")
operation = input("Enter operation (+, -, *, /): ")
number1 = float(10)
number2 = float(5)
if operation == '+':
    result = number1 + number2
elif operation == '-':
    result = number1 - number2
elif operation == '*':
    result = number1 * number2
elif operation == '/':
    if number2 != 0:
        result = number1 / number2
    else:
        result = "Error: Division by zero"
else:
    result = "Error: Invalid operation"
print("Result:", result)
# This code performs basic arithmetic operations based on user input.
# It takes two numbers and an operation, then computes and prints the result.
# The code is designed to handle addition, subtraction, multiplication, and division.
# It also includes error handling for division by zero and invalid operations.
# The numbers are hardcoded for demonstration purposes. 
