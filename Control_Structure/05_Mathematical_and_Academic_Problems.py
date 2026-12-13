
# 11. Quadratic Equation Roots

# A quadratic equation has the form:
# ax² + bx + c = 0
#
# Discriminant (D) = b² - 4ac
#
# D > 0 : Two distinct real roots
# D = 0 : One repeated real root
# D < 0 : Imaginary roots

a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

d = (b ** 2) - (4 * a * c)

if d > 0:
    print("Two distinct real roots")
elif d == 0:
    print("One repeated real root")
else:
    print("Roots are imaginary; No solution.")


# 12. Student Marks and Division Calculation

# Calculate total marks, percentage and division
# using marks of three subjects.

rollno = int(input("Input the roll no of the student: "))
name = input("Input the name of the student: ")

phy = int(input("Physics Marks: "))
chem = int(input("Chemistry Marks: "))
comp = int(input("Computer Marks: "))

print("Roll No:", rollno)
print("Name of Student:", name)
print("Marks in Physics:", phy)
print("Marks in Chemistry:", chem)
print("Marks in Computer Application:", comp)

total = phy + chem + comp
print("Total Marks:", total)

percentage = total / 3
print("Percentage:", percentage)

if percentage >= 75:
    division = "First"
elif percentage >= 50:
    division = "Second"
else:
    division = "Third"

print("Division:", division)


# 13. Temperature-Based Weather Message

# Display a suitable message according to temperature.
#
# Below 0      : Freezing weather
# 0 to below 10: Very Cold weather
# 10 to below 20: Cold weather
# 20 to below 30: Normal in Temp
# 30 to below 40: It's Hot
# 40 and above : It's Very Hot

temp = float(input("Enter the temperature in centigrade: "))

if temp < 0:
    print("Freezing weather")
elif temp < 10:
    print("Very Cold weather")
elif temp < 20:
    print("Cold weather")
elif temp < 30:
    print("Normal in Temp")
elif temp < 40:
    print("It's Hot")
else:
    print("It's Very Hot")


# 14. Triangle Type Determination

# Classify a triangle based on its three angles
# as Equilateral, Isosceles or Scalene.

a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))

if a == b == c:
    print("This is an Equilateral triangle.")
elif a == b or b == c or a == c:
    print("This is an Isosceles triangle.")
else:
    print("This is a Scalene triangle.")


# 15. Triangle Validity by Angles

# A triangle is valid if:
# 1. Sum of all three angles is 180 degrees.
# 2. Every angle is greater than 0.

a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))

if a + b + c == 180 and a > 0 and b > 0 and c > 0:
    print("The triangle is valid.")
else:
    print("The triangle is not valid.")
