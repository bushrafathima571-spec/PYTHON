
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area_rectangle = length * breadth
print(f"Area of Rectangle = {area_rectangle:.2f}")

radius = float(input("Enter radius: "))

area_circle = 3.14 * radius * radius
print(f"Area of Circle = {area_circle:.2f}")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(f"Addition = {a + b}")
print(f"Subtraction = {a - b}")
print(f"Multiplication = {a * b}")

if b != 0:
    print(f"Division = {a / b:.2f}")
else:
    print("Division not possible (cannot divide by zero)")
