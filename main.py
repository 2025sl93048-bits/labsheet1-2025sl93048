import calculator

def main():
    print("===============================")
    print("   Calculator Application      ")
    print("===============================\n")

    # Define test numbers
    num1 = 20
    num2 = 5

    print(f"Executing operations with inputs: {num1} and {num2}\n")

    # Call Add
    try:
        sum_result = calculator.add(num1, num2)
        print(f"Addition ({num1} + {num2}) = {sum_result}")
    except AttributeError:
        print("Addition: 'add' function not found in calculator.py")

    # Call Subtract
    try:
        sub_result = calculator.subtract(num1, num2)
        print(f"Subtraction ({num1} - {num2}) = {sub_result}")
    except AttributeError:
        print("Subtraction: 'subtract' function not found in calculator.py")

    # Call Multiply
    try:
        mul_result = calculator.multiply(num1, num2)
        print(f"Multiplication ({num1} * {num2}) = {mul_result}")
    except AttributeError:
        print("Multiplication: 'multiply' function not found in calculator.py")

    # Call Divide
    try:
        div_result = calculator.divide(num1, num2)
        print(f"Division ({num1} / {num2}) = {div_result}")
    except AttributeError:
        print("Division: 'divide' function not found in calculator.py")

if __name__ == "__main__":
    main()
