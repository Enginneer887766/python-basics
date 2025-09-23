# Simple Calculator
# Performs basic arithmetic operations based on user input

def add(a, b):
    # TODO: Return sum of a and b
    return(a+b)
    pass

def subtract(a, b):
    # TODO: Return difference of a and b
    return(a-b)
    pass

def multiply(a, b):
    # TODO: Return product of a and b
    return(a*b)
    pass

def divide(a, b):
    # TODO: Return quotient of a and b
    # Handle division by zero
    
    if b==0:
        return "Error"
    return (a/b)
    pass

def main():
    print("Simple Calculator")
    print("Operations: +, -, *, /")

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator: ")
        num2 = float(input("Enter second number: "))
        if operator == "+":
            result = add(num1, num2)
        elif operator == "-":
            result = subtract(num1, num2)
        elif operator == "*":
            result = multiply(num1, num2)
        elif operator == "/":
            result = divide(num1, num2)
        else:
            result = "Invalid operator"
        print("Result",result)
        # Match the operator with the correct function

    except ValueError:
        print("Invalid number entered.")

if __name__ == "__main__":
    main()
