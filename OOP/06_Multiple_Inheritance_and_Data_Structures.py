
# Multiple Inheritance
# 16th September 2026


# 1. Basic Multiple Inheritance

class Base_Class1:
    def display1(self):
        print("base class1 method")


class Base_Class2:
    def display2(self):
        print("base class2 method")


class Derived_Class(Base_Class1, Base_Class2):
    def display3(self):
        print("derived class method")


obj = Derived_Class()

obj.display3()
obj.display2()
obj.display1()


# 2. Multiple Inheritance with Constructors

class Sample1:
    def __init__(self, name):
        self.name = name

    def display1(self):
        print(self.name)


class Sample2:
    def __init__(self, age):
        self.age = age

    def display2(self):
        print(self.age)


class New_Sample(Sample1, Sample2):
    def __init__(self, name, age, city):
        Sample1.__init__(self, name)
        Sample2.__init__(self, age)

        self.city = city

    def display(self):
        self.display1()
        self.display2()
        print(self.city)


obj1 = New_Sample("abc", 26, "hyd")

obj1.display()


# 3. Student Academic and Extracurricular Details

class Academics:
    def __init__(self, grades, subjects):
        self.grades = grades
        self.subjects = subjects

    def display1(self):
        print(self.grades)
        print(self.subjects)


class Extracurricular:
    def __init__(self, activities, awards):
        self.activities = activities
        self.awards = awards

    def display2(self):
        print(self.activities)
        print(self.awards)


class Student(Academics, Extracurricular):
    def __init__(self, rollno, name, grades, subjects, activities, awards):
        self.rollno = rollno
        self.name = name

        Academics.__init__(self, grades, subjects)
        Extracurricular.__init__(self, activities, awards)

    def display(self):
        print(self.rollno)
        print(self.name)

        self.display1()
        self.display2()


obj1 = Student(101, "abc", "A", "math", "general", "silver")

obj1.display()


# 4. Inheritance in Data Structures

class DataStructures:
    def __init__(self):
        self.data = []


class Stack(DataStructures):
    def push(self, element):
        self.data.append(element)
        return self.data

    def pop(self):
        if len(self.data) == 0:
            return "Stack is empty"

        self.data.pop(-1)
        return self.data


class Queue(DataStructures):
    def enqueue(self, element):
        self.data.append(element)
        return self.data

    def dequeue(self):
        if len(self.data) == 0:
            return "Queue is empty"

        self.data.pop(0)
        return self.data


# Stack Object

s = Stack()

print(s.push(10))
print(s.push(20))
print(s.pop())


# Queue Object

q = Queue()

print(q.enqueue(100))
print(q.enqueue(200))
print(q.dequeue())
