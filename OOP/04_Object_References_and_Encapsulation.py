
# Data Encapsulation and Data Hiding



# 1. Class and Object

class Sample:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def display(self):
        print(self.a)
        print(self.b)


obj1 = Sample(5, 6)


# 2. Multiple References to the Same Object

obj2 = obj1

obj2.display()

print(id(obj1))
print(id(obj2))

# Both variables refer to the same object.


# 3. Delete One Reference

del obj1

# obj2 still refers to the object.
obj2.display()


# 4. Access and Modify Public Attributes

class Employee:
    def __init__(self, eid, esalary):
        self.eid = eid
        self.esalary = esalary

    def display(self):
        print(self.eid)
        print(self.esalary)


obj = Employee(101, 5000)

print(obj.esalary)

obj.esalary = "zero"

print(obj.esalary)


# 5. Data Hiding Using Double Underscore

class Employee1:
    def __init__(self, eid, esalary):
        self.eid = eid
        self.__esalary = esalary

    def display(self):
        print(self.eid)
        print(self.__esalary)


obj1 = Employee1(101, 10000)

obj1.display()

# INVALID: __esalary is name-mangled.
# print(obj1.esalary)
# print(obj1.__esalary)

# Name-mangled attribute access:
print(obj1._Employee1__esalary)

# Name-mangled attribute modification:
obj1._Employee1__esalary = "hehehe"

print(obj1._Employee1__esalary)
