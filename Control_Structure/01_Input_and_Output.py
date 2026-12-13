
# Input and Output

# Definition:
# Input is used to accept data from the user.
# Output is used to display information to the user.

# input()  - Accepts user input.
# print()  - Displays output.
# int()    - Converts input into an integer.
# float()  - Converts input into a floating-point number.


# 1. Addition of Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)


# 2. Multiplication of Two Numbers

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Multiplication:", a * b)


# 3. Displaying Variables and Strings

# Invalid operation
print(p)
# Error: NameError - name 'p' is not defined

p = 5
print(p)

# Displays the character p instead of the variable's value.
print("p")


# 4. Area of a Triangle Using Heron's Formula

# Formula:
# s = (a + b + c) / 2
# Area = sqrt(s * (s-a) * (s-b) * (s-c))

a = int(input("Enter first side of a triangle: "))
b = int(input("Enter second side of a triangle: "))
c = int(input("Enter third side of a triangle: "))

s = (a + b + c) / 2
area = (s * (s-a) * (s-b) * (s-c)) ** 0.5

print("Area of triangle:", area)


# 5. Area of an Equilateral Triangle

# Formula:
# Area = (sqrt(3) / 4) * side^2

side = int(input("Enter the side of an equilateral triangle: "))

area = ((3 ** 0.5) / 4) * (side ** 2)

print("Area of equilateral triangle:", area)


# 6. Circumference of a Circle Using Integer Input

# Formula:
# Circumference = 2 * pi * radius

radius = int(input("Enter the radius of the circle: "))

perimeter = 2 * 3.14 * radius

print("Circumference of circle:", perimeter)


# 7. Circumference of a Circle Using Float Input

radius = float(input("Enter the radius of the circle: "))

perimeter = 2 * 3.14 * radius

print("Circumference of circle:", perimeter)


# 8. Simple Interest

# Formula:
# SI = (Principal * Time * Rate) / 100

p = int(input("Enter the principal amount: "))
t = int(input("Enter the time: "))
r = int(input("Enter the rate of interest: "))

SI = (p * t * r) / 100

print("Simple Interest:", SI)


# 9. Distance Between Two Points

# Formula:
# Distance = sqrt((x2-x1)^2 + (y2-y1)^2)

x1 = int(input("Enter the x-coordinate of first point: "))
x2 = int(input("Enter the x-coordinate of second point: "))

y1 = int(input("Enter the y-coordinate of first point: "))
y2 = int(input("Enter the y-coordinate of second point: "))

distance = (((y2-y1) ** 2) + ((x2-x1) ** 2)) ** 0.5

print("Distance between two points:", distance)


# 10. Distance of a Point from the Origin

# Formula:
# Distance = sqrt(x^2 + y^2)

x = int(input("Enter the x-coordinate of point: "))
y = int(input("Enter the y-coordinate of point: "))

distance = ((x ** 2) + (y ** 2)) ** 0.5

print("Distance from origin:", distance)


# 11. Perimeter of a Rectangle

# Formula:
# Perimeter = 2 * (length + breadth)

length = int(input("Enter the length of rectangle: "))
breadth = int(input("Enter the breadth of rectangle: "))

perimeter = 2 * (length + breadth)

print("Perimeter of rectangle:", perimeter)


# 12. Right Shift Operation

# Demonstrates right shifting a number by one bit.
# For positive integers, this is similar to floor division by 2.

number = int(input("Enter the number either 1 or 2: "))

print("After right shift:", number >> 1)


# 13. Left Shift Operation

# Demonstrates left shifting a number by one bit.
# For integers, this is equivalent to multiplying by 2.

number = int(input("Enter the number either 1 or 2: "))

print("After left shift:", number << 1)


# 14. Swapping Two Numbers Using XOR

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Before swapping: a = {a}, b = {b}")

a = a ^ b
b = a ^ b
a = a ^ b

print(f"After swapping: a = {a}, b = {b}")
