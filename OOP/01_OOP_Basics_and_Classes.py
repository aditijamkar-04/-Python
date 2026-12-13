
# Object-Oriented Programming (OOP)



# 1. Check Data Type

a = 5
print(type(a))

a = 5.3
print(type(a))


# 2. Explore Methods of float

print(dir(float))


# 3. Explore Methods of list

lst = [3, 4, 5, 6, 7]

# INVALID: Lists do not have an upper() method.
# lst.upper()

print(dir(list))


# 4. len() is a Built-in Function, Not a List Method

print(len(lst))


# 5. Creating a Class and Object

class Sample:
    def __init__(self):
        print("hello")


obj = Sample()


# 6. Class-Level Statement

class Sample1:
    print("hi")


# 7. Student Details Using Class

class Student:
    def __init__(self, rollno, name):
        self.rollno = rollno
        self.name = name

    def display(self):
        print(self.rollno)
        print(self.name)


obj = Student(101, "mayur")
obj.display()


# 8. List append() Example

lst = [2, 3, 4, 5, 6]

lst.append(10)

print(lst)


# 9. Employee Details Using Class

class Employee:
    def __init__(self, eid, ename, salary):
        self.eid = eid
        self.ename = ename
        self.salary = salary

    def display(self):
        print(self.eid)
        print(self.ename)
        print(self.salary)


obj = Employee(112, "mahi", 2000000)

obj.display()


# 10. Area of Rectangle Using Class

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def display(self):
        print(self.length * self.breadth)


obj = Rectangle(2, 4)

obj.display()


# 11. Constructor Example

class Sample2:
    def __init__(self):
        print("constructor called")


obj1 = Sample2()
obj2 = Sample2()


# 12. Constructor with Parameters

class Sample3:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def display(self):
        print(self.a)
        print(self.b)


obj4 = Sample3(2, 3)

obj4.display()


# 13. Calling Constructor Again Manually

obj4.__init__(5, 6)

obj4.display()


# 14. Multiple Objects of a Class

class Sample4:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def display(self):
        print(self.a)
        print(self.b)


obj1 = Sample4(6, 7)
obj2 = Sample4(9, 10)
obj3 = Sample4(15, 16)


# 15. Check Object IDs

print(id(obj1))
print(id(obj2))
print(id(obj3))


# 16. Access Instance Variables

print(obj1.a)
print(obj2.b)


# 17. Understanding self

class Test:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def display(self):
        print(self.a)
        print(self.b)

        # Accessing the object through obj1
        print(obj1.a)
        print(obj1.b)

        print(id(obj1))
        print(id(self))


obj1 = Test(100, 200)

obj1.display()


# INVALID: self is available only inside instance methods.
# print(self.a)


# 18. Calling One Method from Another Method

class Test1:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def display(self):
        print(self.a)
        print(self.b)

        self.display1()

    def display1(self):
        print("hoga kya?")


obj1 = Test1(45, 50)

obj1.display()


# 19. Using a Different Name Instead of self

# self is a convention; another parameter name also works.

class Test2:
    def __init__(tp, a, b):
        tp.a = a
        tp.b = b

    def display(tp):
        print(tp.a)
        print(tp.b)

        tp.display1()

    def display1(tp):
        print("hoga kya?")


obj1 = Test2(45, 50)

obj1.display()


# 20. Another Object of the Same Class

obj2 = Test2(45, 50)

obj2.display()
