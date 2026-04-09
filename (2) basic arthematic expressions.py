a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(f"Addition = {a + b}")
print(f"Subtraction = {a - b}")
print(f"Multiplication = {a * b}")

if b != 0:
    print(f"Division = {a / b:.2f}")
else:
    print("Division not possible (cannot divide by zero)")
