expression = input("Expression: ")
x, y, z = expression.split()

x, z = int(x), int(z)

try:
    operators = {
        "+": x + z,
        "-": x - z,
        "*": x * z,
        "/": x / z
    }
    if y in operators:
        result = operators[y]
        print(f"Result: {result:.1f}")
    else:
        print("Invalid Error")

except ZeroDivisionError:
    print("Error: Division by zero not allowed.")

    