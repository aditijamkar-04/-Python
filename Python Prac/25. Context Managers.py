"""
Context Managers:
EX:
- File open and close.
- Database connections manage.
- Locks manage.
- Resources automatically release.

1. What is a Context Manager?
A context manager is an object that manages resources by automatically handling setup and cleanup operations.

EX: without context manager
f = open("demo.txt", "w")
f.write("Hello Python")
f.close()
# with
with open("demo.txt", "w") as f:
    f.write("Hello Python")

Questions:
Q1.
Open a file using with open() and write "Hello Python" into it.
Q2.
Read the contents of a file using a context manager.
Q3.
Create a context manager class using __enter__() and __exit__().
Q4.
Create a context manager that prints "File Opened" when entering and "File Closed" when exiting.
Q5.
Create a context manager that returns "Python Learning" using __enter__().
Q6.
Create a context manager that handles an exception and prints "Exception occurred" without propagating it.
Q7.
Create a context manager that prints "Resource Released" even if an exception occurs.
Q8.
Create a context manager using the contextlib module and @contextmanager decorator.
Q9.
Create a context manager that accepts a filename and writes data into that file.
Q10.
Create a context manager that measures execution time.
Q11.
Create a context manager that prints "Transaction Started" before execution and "Transaction Completed" after execution.
Q12.
Create a context manager that suppresses only ZeroDivisionError.
Q13.
Create a context manager using contextlib that accepts a message and prints it before and after execution.
Q14.
Create a context manager that opens a file, writes data, and automatically closes the file even if an exception occurs.
Q15.
Create a context manager using contextlib that measures execution time and handles exceptions safely.

""""

#1
with open("demo.txt", "w") as f:
    f.write("Hello Python")
print("File written successfully")

#2
with open("demo.txt", "r") as f:
    data = f.read()
print(data)

#3
class py:
    def __enter__(self):
        print("Entering")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting")
with py():
    print("Inside")
  
#4
class py:
    def __enter__(self):
        print("File Opened")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("File Closed")
with py():
    print("Working with file")
  
#5
class py:
    def __enter__(self):
        return "Python Learning"
    def __exit__(self, exc_type, exc_value, traceback):
        pass
with py() as a:
    print(a)
  
#6
class py:
    def __enter__(self):
        print("Start")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            print("Exception occurred")
            return True
with py():
    print(10 / 0)
print("Program Completed")

#7
class py:
    def __enter__(self):
        print("Resource Acquired")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource Released")
        return False
with py():
    print("Performing operation")
    raise ValueError("Invalid value")
  
#8
from contextlib import contextmanager
@contextmanager
def py():
    print("Start")
    yield
    print("End")
with py():
    print("Inside context")
  
#9
class py:
    def __init__(self, filename):
        self.filename = filename
    def __enter__(self):
        self.f = open(self.filename, "w")
        return self.f
    def __exit__(self, exc_type, exc_value, traceback):
        self.f.close()
with py("demo.txt") as f:
    f.write("Learning Context Managers")
print("File saved")

#10
import time
class py:
    def __enter__(self):
        self.start = time.time()
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        end = time.time()
        print("Execution Time:", end - self.start)
with py():
    time.sleep(2)
    print("Task Completed")
  
#11
class py:
    def __enter__(self):
        print("Transaction Started")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            print("Transaction Completed")
        else:
            print("Transaction Failed")
with py():
    print("Updating database")
  
#12
class py:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type == ZeroDivisionError:
            print("Division by zero handled")
            return True
        return False
with py():
    print(10 / 0)
print("Program Completed")

#13
from contextlib import contextmanager
@contextmanager
def py(message):
    print("Start:", message)
    yield
    print("End:", message)
with py("Python Learning"):
    print("Learning Context Managers")
  
#14
class py:
    def __init__(self, filename):
        self.filename = filename
    def __enter__(self):
        self.f = open(self.filename, "w")
        return self.f
    def __exit__(self, exc_type, exc_value, traceback):
        self.f.close()
        print("File Closed")
        return False
with py("demo.txt") as f:
    f.write("Hello Python")
    raise ValueError("Something went wrong")
  
#15
import time
from contextlib import contextmanager
@contextmanager
def py():
    start = time.time()
    try:
        yield
    finally:
        end = time.time()
        print("Execution Time:", end - start)
with py():
    time.sleep(1)
    print("Task Completed")
