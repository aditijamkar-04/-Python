
# Control Structure

# Definition:
# Control structures control the flow of execution in a program.
# They help execute statements based on conditions.

# Types covered:
# if       - Executes a block when the condition is True.
# else     - Executes a block when the if condition is False.
# elif     - Checks another condition when previous conditions are False.


# 1. Simple if Statement

a = int(input("Enter any number: "))

if a > 5:
    print("hello")
    print("bye")


# 2. Checking Even or Odd Using Bitwise AND

# If the last bit is 0, the number is even.
# If the last bit is 1, the number is odd.

a = int(input("Enter a number: "))

if a & 1 == 0:
    print("Even")

if a & 1 != 0:
    print("Odd")


# 3. if-else Statement

a = int(input("Enter a number: "))

if a & 1 == 0:
    print("Even")
else:
    print("Odd")


# 4. Checking Pythagorean Triplet

# A Pythagorean triplet satisfies:
# a^2 + b^2 = c^2

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if ((a ** 2) == (b ** 2) + (c ** 2)) or \
   ((b ** 2) == (a ** 2) + (c ** 2)) or \
   ((c ** 2) == (a ** 2) + (b ** 2)):
    print("The numbers are a Pythagorean triplet.")
else:
    print("The numbers are not a Pythagorean triplet.")


# 5. Checking Whether a Point Is Inside, Outside or On a Circle

# Circle is centred at the origin (0, 0).
# Distance = sqrt(x^2 + y^2)

radius = float(input("Enter the radius of the circle: "))

x_cor = int(input("Enter the x-coordinate: "))
y_cor = int(input("Enter the y-coordinate: "))

distance = ((x_cor ** 2) + (y_cor ** 2)) ** 0.5

if distance < radius:
    print("Point is inside the circle.")

if distance > radius:
    print("Point is outside the circle.")

if distance == radius:
    print("Point is on the circle.")


# 6. Finding the Quadrant of a Point

x = int(input("Enter the x-coordinate: "))
y = int(input("Enter the y-coordinate: "))

if x > 0 and y > 0:
    print("First Quadrant")

elif x < 0 and y > 0:
    print("Second Quadrant")

elif x < 0 and y < 0:
    print("Third Quadrant")

elif x > 0 and y < 0:
    print("Fourth Quadrant")

elif x == 0 and y == 0:
    print("Origin")

elif x == 0:
    print("Y-axis")

elif y == 0:
    print("X-axis")


# 7. Checking the Kth Bit from the Right Side

# Bit positions start from 0 on the right side.
# Formula: (number >> k) & 1

number = int(input("Enter a number: "))
k = int(input("Enter k value (starting from 0 on the right): "))

if (number >> k) & 1 == 1:
    print("True - Kth bit is set.")
else:
    print("False - Kth bit is not set.")


# 8. Checking the Kth Bit from the Left Side

# Bit positions start from 1 on the left side.
# bit_length() returns the number of bits required
# to represent a positive integer in binary.

number = int(input("Enter a positive number: "))
k = int(input("Enter k value (from left side, starting at 1): "))

total_bits = number.bit_length()

if 1 <= k <= total_bits:
    if (number >> (total_bits - k)) & 1 == 1:
        print("True - Kth bit from the left is set.")
    else:
        print("False - Kth bit from the left is not set.")
else:
    print("Invalid k value.")
