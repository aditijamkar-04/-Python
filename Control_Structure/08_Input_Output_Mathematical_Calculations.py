

#  Addition of Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)


#  Multiplication of Two Numbers

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Multiplication:", a * b)


# 1. Area of a Triangle Using Heron's Formula

a = float(input("Enter first side of triangle: "))
b = float(input("Enter second side of triangle: "))
c = float(input("Enter third side of triangle: "))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    s = (a + b + c) / 2
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    print("Area of Triangle:", area)
else:
    print("Invalid Triangle")


# 2. Area of an Equilateral Triangle

side = float(input("Enter side of equilateral triangle: "))

area = ((3 ** 0.5) / 4) * (side ** 2)

print("Area of Equilateral Triangle:", area)


# 3. Circumference of a Circle

radius = float(input("Enter radius of circle: "))

circumference = 2 * 3.14 * radius

print("Circumference of Circle:", circumference)


# 4. Simple Interest

p = float(input("Enter principal amount: "))
t = float(input("Enter time: "))
r = float(input("Enter rate of interest: "))

SI = (p * t * r) / 100

print("Simple Interest:", SI)


# 5. Distance Between Two Points

x1 = int(input("Enter x-coordinate of first point: "))
y1 = int(input("Enter y-coordinate of first point: "))

x2 = int(input("Enter x-coordinate of second point: "))
y2 = int(input("Enter y-coordinate of second point: "))

distance = (((x2 - x1) ** 2) + ((y2 - y1) ** 2)) ** 0.5

print("Distance Between Two Points:", distance)


# 6. Distance of a Point from Origin

x = int(input("Enter x-coordinate: "))
y = int(input("Enter y-coordinate: "))

distance = ((x ** 2) + (y ** 2)) ** 0.5

print("Distance from Origin:", distance)


# 7. Perimeter of a Rectangle

length = float(input("Enter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))

perimeter = 2 * (length + breadth)

print("Perimeter of Rectangle:", perimeter)


# 8. Check Whether Two Vectors are Collinear

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))

x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

if x1 * y2 - x2 * y1 == 0:
    print("Vectors are Collinear")
else:
    print("Vectors are Not Collinear")
