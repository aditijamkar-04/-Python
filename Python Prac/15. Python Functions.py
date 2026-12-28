"""

1. Default Arguments
2. Keyword Arguments
3. *args

EX:
def py(name, age=20):
    return name, age

print(py("Rahul"))
print(py("Amit", 25))

Questions:
Q1. Greeting Function
Create a function that accepts a name and a default greeting "Hello".
Q2. Calculate Bill
Accept price and quantity. Default quantity should be 1.
Q3. Student Details
Accept name, age and city. Default city should be "Pune".
Q4. Calculate Power
Accept a number and default power of 2.
Q5. Student Information
Q6. Calculate Rectangle Area
Q7. Employee Salary
Q8. Calculate Percentage
Q9. Create a Profile

EX:
def py(*args):
    return args

print(py(10, 20, 30))
print(py(10, 20, 30, 40, 50))

Q10. Sum of All Arguments
Q11. Find Largest Number
Q12. Count Even and Odd Numbers
Q13. Multiply All Arguments
Q14. Find Average
Q15. Separate Positive and Negative Numbers

"""

#1
def py(name, greeting="Hello"):
  return greeting + " " + name
print(py("Rahul"))
print(py("Amit", "Welcome"))

#2
def py(price, quantity=1):
  a=price*quantity
  return a
print(py(100))
print(py(100, 5))

#3
def py(name, age, city="Pune"):
  return name,age,city
print(py("Rahul", 22))
print(py("Amit", 24, "Mumbai"))

#4
def py(n, power=2):
  a=n**power
  return a
print(py(5))
print(py(2, 3))

#5
def py(name, age, city):
  return name, age, city
print(py(name="Rahul", age=22, city="Pune"))

#6
def py(length, width):
  Area=length * width
  return Area
print(py(width=5, length=10))

#7
def py(basic, bonus, deduction):
  salary=basic + bonus - deduction
  return salary
print(py(deduction=2000, basic=30000, bonus=5000))

#8
def py(total, obtained):
  percentage= (obtained/total)*100
  return percentage
print(py(obtained=450, total=500))

#9
def py(name, age, course, city):
  profile={
    "name":name,
    "age":age,
    "course":course,
    "city":city
  }
  return profile
print(py(city="Pune", course="AI & DS", name="Amit", age=22))

#10
def py(*args):
  sum=0
  for i in args:
    sum+=i
  return sum
print(py(10, 20, 30))
print(py(5, 10, 15, 20, 25))

#11
def py(*args):
  max=args[0]
  for i in args:
    if i>max:
      max=i
  return max
print(py(10, 50, 30, 90, 20))

#12
def py(*args):
  even=0
  odd=0
  for i in args:
    if i%2==0:
      even+=1
    else:
      odd+=1
  return even,odd
print(py(10, 15, 20, 25, 30, 35))

#13
def py(*args):
  mul=1
  for i in  args:
    mul=mul*i
  return mul
print(py(2, 3, 4))
print(py(5, 10, 2))

#14
def py(*args):
    total = 0
    for i in args:
        total += i
    avg = total / len(args)
    return avg
print(py(10, 20, 30, 40, 50))

#15
def py(*args):
  positive=[]
  negative=[]
  for i in args:
    if i>0:
      positive.append(i)
    elif i<0:
      negative.append(i)
  return positive,neagtive
print(py(10, -5, 20, -15, 0, 30, -2))




