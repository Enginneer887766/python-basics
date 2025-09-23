# Simple Calculator
# Performs basic arithmetic operations based on user input

def add(a, b):
    # Return sum of a and b
    return a + b

def subtract(a, b):
    # Return difference of a and b
    return a - b

def multiply(a, b):
    # Return product of a and b
    return a * b

def divide(a, b):
    # Return quotient of a and b
    # Handle division by zero
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def main():
    print("Simple Calculator")
    print("Operations: +, -, *, /")

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator: ")
        num2 = float(input("Enter second number: "))

        if operator == '+':
            result = add(num1, num2)
        elif operator == '-':
            result = subtract(num1, num2)
        elif operator == '*':
            result = multiply(num1, num2)
        elif operator == '/':
            result = divide(num1, num2)
        else:
            result = "Invalid operator!"

        print("Result:", result)

    except ValueError:
        print("Invalid number entered.")

if __name__ == "__main__":
    main()
