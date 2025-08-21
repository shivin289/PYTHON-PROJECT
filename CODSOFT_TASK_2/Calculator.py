print("Simple Calculator")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Choose operation: +, -, *, /, %, ratio")
operation = input("Enter operation: ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
elif operation == "%":
    if num2 != 0:
        result = (num1 / num2) * 100
    else:
        result = "Error! Division by zero."
elif operation == "ratio":
    if num2 != 0:
        result = f"{num1}:{num2}"
    else:
        result = "Error! Ratio with zero is not valid."
else:
    result = "Invalid operation."

print("Result:", result)
