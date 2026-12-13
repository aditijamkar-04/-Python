
# 8. Largest of Three Numbers

# Accept three numbers and find the greatest among them.
# Comparison operators: >=
# Logical operator: and

a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))

print("1st Number =", a, ", 2nd Number =", b, ", 3rd Number =", c)

if a >= b and a >= c:
    print("The 1st Number is the greatest among three")
elif b >= a and b >= c:
    print("The 2nd Number is the greatest among three")
else:
    print("The 3rd Number is the greatest among three")


# 9. Coordinate Quadrant Identification

# Identify the quadrant in which the coordinate point (x, y) lies.
#
# First quadrant  : x > 0, y > 0
# Second quadrant : x < 0, y > 0
# Third quadrant  : x < 0, y < 0
# Fourth quadrant : x > 0, y < 0

x = int(input("x: "))
y = int(input("y: "))

if x > 0 and y > 0:
    print("The coordinate point", (x, y), "lies in the First quadrant.")
elif x < 0 and y > 0:
    print("The coordinate point", (x, y), "lies in the 2nd quadrant.")
elif x < 0 and y < 0:
    print("The coordinate point", (x, y), "lies in the 3rd quadrant.")
elif x > 0 and y < 0:
    print("The coordinate point", (x, y), "lies in the 4th quadrant.")
else:
    print("The point lies on an axis or at the origin.")


# 10. Admission Eligibility Check

# Eligibility Criteria:
# Maths >= 65
# Physics >= 55
# Chemistry >= 50
# Total marks >= 190
# OR
# Maths + Physics >= 140

phy = int(input("Enter marks obtained in Physics: "))
chem = int(input("Enter marks obtained in Chemistry: "))
maths = int(input("Enter marks obtained in Mathematics: "))

total = phy + chem + maths
total_mp = maths + phy

print("Total marks of Maths, Physics and Chemistry:", total)
print("Total marks of Maths and Physics:", total_mp)

if (maths >= 65 and phy >= 55 and chem >= 50 and total >= 190) or (total_mp >= 140):
    print("The candidate is eligible for admission.")
else:
    print("The candidate is not eligible for admission.")
