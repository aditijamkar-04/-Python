"""
Iterators and Generators:

A. Iterable
An iterable is an object through which we can access elements one by one using a loop.
Examples: list, tuple, string, set, dictionary.
n = [10, 20, 30, 40]
for i in n:
    print(i)

B. Iterator
An iterator returns one element at a time.
EX:
n = [10, 20, 30]
a = iter(n)
print(next(a))
print(next(a))
print(next(a))

C. Generator
A generator is a special type of iterator that produces values one at a time using the yield keyword.
EX:
def py():
    yield 10
    yield 20
    yield 30
a = py()
print(next(a))
print(next(a))
print(next(a))

Questions:
Q1.
Create a list containing 10, 20, 30, 40. Convert it into an iterator and print all four elements using next().
Q2.
Create a tuple containing "Python", "Java", "SQL". Convert it into an iterator and print the first two elements.
Q3.
Create an iterator from the list [5, 10, 15, 20] and print all elements using a for loop.
Q4.
Create an iterator from [100, 200]. Print all elements using next(). Handle the StopIteration exception when the elements are exhausted.
Level 2 – Intermediate (5 Questions)
Q5.
Create a generator function that yields numbers from 1 to 5.
Q6.
Create a generator function that yields all even numbers from 1 to N.
Q7.
Create a generator function that yields the squares of numbers from 1 to 5.
Q8.
Create one normal function using return and one generator function using yield. Demonstrate the difference between their outputs.
Q9.
Create a generator that yields "Apple", "Banana", "Mango". Access each element using next().
Level 3 – Advanced (6 Questions)
Q10.
Create a Fibonacci generator that yields the first N Fibonacci numbers.
Q11.
Create a countdown generator that yields numbers from N to 1.
Q12.
Create a generator expression that generates squares of numbers from 1 to 10. Print all generated values using a loop.
Q13.
Create a generator function that takes a list of words and yields only words having more than 4 characters.
Q14.
Create a custom iterator class using __iter__() and __next__() that returns numbers from 1 to 5. Raise StopIteration after the last number.
Q15.
Create a generator function that yields all prime numbers from 1 to N.

"""

#1
def py():
    n = [10, 20, 30, 40]
    a = iter(n)
    print(next(a))
    print(next(a))
    print(next(a))
    print(next(a))
py()

#2
def py():
    n = ("Python", "Java", "SQL")
    a = iter(n)
    print(next(a))
    print(next(a))
py()

#3
def py():
    n = [5, 10, 15, 20]
    a = iter(n)
    for i in a:
        print(i)
py()

#4
def py():
    n = [100, 200]
    a = iter(n)
    try:
        print(next(a))
        print(next(a))
        print(next(a))
    except StopIteration:
        print("No more elements")
py()

#5
def py():
    for i in range(1, 6):
        yield i
a = py()
for i in a:
    print(i)
  
#6
def py(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            yield i
a = py(10)
for i in a:
    print(i)
  
#7
def py():
    for i in range(1, 6):
        yield i ** 2
a = py()
for i in a:
    print(i)
  
#8
def normal():
    return 10
def generator():
    yield 10
    yield 20
    yield 30
print(normal())
a = generator()
for i in a:
    print(i)
  
#9
def py():
    yield "Apple"
    yield "Banana"
    yield "Mango"
a = py()
print(next(a))
print(next(a))
print(next(a))

#10
def py(n):
    a = 0
    b = 1
    for i in range(n):
        yield a
        a, b = b, a + b
for i in py(7):
    print(i)
  
#11
def py(n):
    while n >= 1:
        yield n
        n -= 1
for i in py(5):
    print(i)
  
#12
a = (i ** 2 for i in range(1, 11))
for i in a:
    print(i)
  
#13
def py(n):
    for i in n:
        if len(i) > 4:
            yield i
n = ["Apple", "Cat", "Banana", "Dog", "Mango"]
for i in py(n):
    print(i)
  
#14
class py:
    def __init__(self):
        self.n = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.n <= 5:
            a = self.n
            self.n += 1
            return a
        else:
            raise StopIteration
a = py()
for i in a:
    print(i)
  
#15
def py(n):
    for i in range(2, n + 1):
        prime = True
        for j in range(2, i):
            if i % j == 0:
                prime = False
                break
        if prime:
            yield i
for i in py(20):
    print(i)
