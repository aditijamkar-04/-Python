
# Single Inheritance


# 1. Base Class and Derived Class

class Base_Class:
    def __init__(self):
        print("Parent class constructor")

    def display1(self):
        print("thank you!!")


class Derived_Class(Base_Class):
    def display2(self):
        print("hello")


obj1 = Derived_Class()

obj1.display1()
obj1.display2()


# 2. Stack Inheritance

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, element):
        self.stack.append(element)
        return self.stack

    def isempty(self):
        return len(self.stack) == 0

    def pop(self):
        if self.isempty():
            return "Stack is empty"

        else:
            self.stack.pop(-1)
            return self.stack


class Stack2(Stack):
    def peep(self):
        if self.isempty():
            return "Stack is empty"

        return self.stack[-1], self.stack


s = Stack2()

print(s.push(10))
print(s.push(200))
print(s.pop())
print(s.peep())


# 3. Inheritance Using super()

class Person:
    def __init__(self, rollno, name):
        self.rollno = rollno
        self.name = name

    def display1(self):
        print(self.rollno)
        print(self.name)


class Student(Person):
    def __init__(self, rollno, name, subject, marks):
        super().__init__(rollno, name)

        self.subject = subject
        self.marks = marks

    def display2(self):
        self.display1()
        print(self.subject)
        print(self.marks)


ss = Student(101, "mayur", "maths", 70)

ss.display2()


# 4. Multilevel Inheritance

class Person1:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display1(self):
        print(self.name)
        print(self.age)


class Student1(Person1):
    def __init__(self, name, age, rollno, grades):
        super().__init__(name, age)

        self.rollno = rollno
        self.grades = grades

    def display2(self):
        self.display1()
        print(self.rollno)
        print(self.grades)


class Graduate_Student(Student1):
    def __init__(self, name, age, rollno, grades, degree):
        super().__init__(name, age, rollno, grades)

        self.degree = degree

    def display(self):
        self.display2()
        print(self.degree)


obj = Graduate_Student("abc", 45, 101, "A", "Btech")

obj.display()
