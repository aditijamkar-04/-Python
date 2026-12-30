"""
OOP - Object-Oriented Programming.
The type of programming which uses Classes and Objects to organize the code 

Class: Class is the blueprint or template of the object
Object: Object means the actual instance of that class
EX: 
class Student:          # Class
    name = "Rahul"      # Attributes
    age = 22            # Attributes
s1 = Student()          # Object
print(s1.name)
print(s1.age)

4 pillars of OOP:
1. Encapsulation: Binding or Grouping data and methods together
2. Abstraction: hiding unnecessary implementation details
3. Inheritance: one class properties reuse in another class
4. Polymorphism: Same interface, different behaviours.

Questions:

Q1. Create a Class and Object
Question: Create a class Student.
- Create an object.
- Display "Welcome to Python" using a method.
Q2. Use Constructor (__init__)
Question: Create a class Student.
- Initialize name and age using constructor.
- Display both values.
Q3. Create Multiple Objects
Question: Create a class Employee.
- Store employee name and salary.
- Create two different objects.
- Display both employees' details.
Q4. Calculate Area Using Class
Question: Create a class Rectangle.
- Initialize length and breadth.
- Create a method to calculate area.
- Return the area.
Q5. Single Inheritance
Question: Create two classes:
- Parent class Animal with method eat().
- Child class Dog with method bark().
- Access both methods using child object.
Q6. Multilevel Inheritance
Question: Create three classes:
- Grandparent → grandparent()
- Parent → parent()
- Child → child()
Q7. Method Overriding
Question: Create a parent class Animal and child class Dog.
- Both classes should have a method named sound().
- Parent returns "Animal Sound".
- Child returns "Bark".
- Call the method using child object.
Q8. Encapsulation
Question: Create a class BankAccount.
- Create a private variable __balance.
- Initialize balance to 10000.
- Create a method to display balance.
Q9. Polymorphism
Question: Create two classes Dog and Cat.
- Both should have a method sound().
- Dog returns "Bark".
- Cat returns "Meow".
- Call both methods using separate objects.
Q10. Multiple Inheritance
Question: Create three classes:
- Father with method father_skill().
- Mother with method mother_skill().
- Child inherits both classes.
- Display both parent methods using Child object.
Q11. Use super()
Question: Create a parent class Person.
- Initialize name using parent constructor.
- Create child class Student.
- Initialize age using child constructor.
- Use super() to call parent constructor.
- Display name and age.
Q12. Class Method
Question: Create a class Student.
- Create a class variable college = "ABC College".
- Create a class method change_college().
- Update college name to "XYZ College".
- Display updated college name.
Q13. Static Method
Question: Create a class Calculator.
- Create a static method add(a, b).
- Return addition of two numbers.
- Call method without creating an object.
Q14. Abstraction
Question: Create an abstract class Shape.
- Create an abstract method area().
- Create child class Circle.
- Implement area method.
- Calculate area using radius 7.
Q15. Real-World OOP Problem – Employee Salary
Question: Create a class Employee.
- Initialize name and basic salary.
- Calculate 10% bonus.
- Calculate total salary.
- Display employee name, bonus and total salary.

"""

#1
class Student:
    def display(self):
        return "Welcome to Python"
s1 = Student()
print(s1.display())

#2
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        return self.name, self.age
s1 = Student("Rahul", 22)
print(s1.display())

#3
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display(self):
        return self.name, self.salary
e1 = Employee("Amit", 30000)
e2 = Employee("Priya", 40000)
print(e1.display())
print(e2.display())

#4
class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
r1 = Rectangle(10, 5)
print(r1.area())

#5
class Animal:
    def eat(self):
        return "Animal is eating"
class Dog(Animal):
    def bark(self):
        return "Dog is barking"
d1 = Dog()
print(d1.eat())
print(d1.bark())

#6
class Grandparent:
    def grandparent(self):
        return "Grandparent"
class Parent(Grandparent):
    def parent(self):
        return "Parent"
class Child(Parent):
    def child(self):
        return "Child"
c1 = Child()
print(c1.grandparent())
print(c1.parent())
print(c1.child())

#7
class Animal:
    def sound(self):
        return "Animal Sound"
class Dog(Animal):
    def sound(self):
        return "Bark"
d1 = Dog()
print(d1.sound())

#8
class BankAccount:
    def __init__(self):
        self.__balance = 10000
    def display(self):
        return self.__balance
b1 = BankAccount()
print(b1.display())

#9
class Dog:
    def sound(self):
        return "Bark"
class Cat:
    def sound(self):
        return "Meow"
d1 = Dog()
c1 = Cat()
print(d1.sound())
print(c1.sound())

#10
class Father:
    def father_skill(self):
        return "Driving"
class Mother:
    def mother_skill(self):
        return "Cooking"
class Child(Father, Mother):
    pass
c1 = Child()
print(c1.father_skill())
print(c1.mother_skill())

#11
class Person:
    def __init__(self, name):
        self.name = name
class Student(Person):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
    def display(self):
        return self.name, self.age
s1 = Student("Rahul", 22)
print(s1.display())

#12
class Student:
    college = "ABC College"
    @classmethod
    def change_college(cls, name):
        cls.college = name
Student.change_college("XYZ College")
print(Student.college)

#13
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b
print(Calculator.add(10, 20))

#14
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius ** 2
c1 = Circle(7)
print(c1.area())

#15
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def calculate_bonus(self):
        return self.salary * 0.10
    def total_salary(self):
        return self.salary + self.calculate_bonus()
    def display(self):
        return (
            self.name,
            self.calculate_bonus(),
            self.total_salary()
        )
e1 = Employee("Rahul", 30000)
print(e1.display())
