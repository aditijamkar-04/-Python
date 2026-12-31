"""
Multithreading and Multiprocessing:

1. What is Multithreading?
Multithreading is a technique that allows multiple threads to execute within a single process.
A thread is a smaller unit of execution inside a process.
Example: A music application can:
- Play music.
- Download songs.
- Update the user interface.
EX:
import threading
import time
def py(name):
    print(name, "Started")
    time.sleep(2)
    print(name, "Completed")
t1 = threading.Thread(target=py, args=("Task 1",))
t2 = threading.Thread(target=py, args=("Task 2",))
t1.start()
t2.start()
t1.join()
t2.join()
print("All tasks completed")

Important methods:
Method	    Purpose
Thread()	  Creates a thread
start()	    Starts thread execution
join()	    Waits for a thread to finish
is_alive()	Checks whether a thread is running

2. What is Multiprocessing?
Multiprocessing is a technique that uses multiple processes to execute tasks independently.
Each process has its own memory space.
Example:
- Process 1: Image processing.
- Process 2: Data analysis.
- Process 3: Machine learning computation.
EX:
import multiprocessing
def py():
    print("Process is running")
if __name__ == "__main__":
    p1 = multiprocessing.Process(target=py)
    p1.start()
    p1.join()
    print("Main program completed")


Questions:
Q1. Create a thread that prints "Hello Python".
Q2. Create two threads that print two different messages.
Q3. Create a thread that prints numbers from 1 to 5.
Q4. Create a thread that prints its name.
Q5. Create two threads that execute two different functions.
Q6. Pass arguments to a thread using args.
Q7. Create a thread that checks whether a number is even or odd.
Q8. Create two threads that calculate the sum of two different lists.
Q9. Check whether a thread is alive using is_alive().
Q10. Create a multiprocessing program that prints numbers from 1 to 5.
Q11. Create two processes that execute two different functions.
Q12. Create a thread that calculates the square of a number.
Q13. Use a Lock to safely update a shared counter.
Q14. Create a multiprocessing program that calculates the square of a number.
Q15. Compare execution time of sequential execution and multithreading.

"""

#1
import threading
def py():
    print("Hello Python")
t1 = threading.Thread(target=py)
t1.start()
t1.join()

#2
import threading
def py1():
    print("Thread 1 Running")
def py2():
    print("Thread 2 Running")
t1 = threading.Thread(target=py1)
t2 = threading.Thread(target=py2)
t1.start()
t2.start()
t1.join()
t2.join()

#3
import threading
def py():
    for i in range(1, 6):
        print(i)
t1 = threading.Thread(target=py)
t1.start()
t1.join()

#4
import threading
def py():
    print(threading.current_thread().name)
t1 = threading.Thread(target=py, name="MyThread")
t1.start()
t1.join()

#5
import threading
import time
def py1():
    time.sleep(1)
    print("Downloading completed")
def py2():
    time.sleep(1)
    print("Processing completed")
t1 = threading.Thread(target=py1)
t2 = threading.Thread(target=py2)
t1.start()
t2.start()
t1.join()
t2.join()
print("All tasks completed")

#6
import threading
def py(name):
    print("Hello", name)
t1 = threading.Thread(target=py, args=("Aditi",))
t1.start()
t1.join()

#7
import threading
def py(n):
    if n % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")
t1 = threading.Thread(target=py, args=(15,))
t1.start()
t1.join()

#8
import threading
def py(n):
    print("Sum:", sum(n))
a = [10, 20, 30]
b = [40, 50, 60]
t1 = threading.Thread(target=py, args=(a,))
t2 = threading.Thread(target=py, args=(b,))
t1.start()
t2.start()
t1.join()
t2.join()

#9
import threading
import time
def py():
    time.sleep(2)
    print("Task completed")
t1 = threading.Thread(target=py)
t1.start()
print(t1.is_alive())
t1.join()
print(t1.is_alive())

#10
import multiprocessing
def py():
    for i in range(1, 6):
        print(i)
if __name__ == "__main__":
    p1 = multiprocessing.Process(target=py)
    p1.start()
    p1.join()
  
#11
import multiprocessing
def py1():
    print("Process 1 Running")
def py2():
    print("Process 2 Running")
if __name__ == "__main__":
    p1 = multiprocessing.Process(target=py1)
    p2 = multiprocessing.Process(target=py2)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("All processes completed")
  
#12
import threading
def py(n):
    print("Square:", n ** 2)
t1 = threading.Thread(target=py, args=(5,))
t1.start()
t1.join()

#13
import threading
count = 0
lock = threading.Lock()
def py():
    global count
    for i in range(1000):
        with lock:
            count += 1
t1 = threading.Thread(target=py)
t2 = threading.Thread(target=py)
t1.start()
t2.start()
t1.join()
t2.join()
print("Final Count:", count)

#14
import multiprocessing
def py(n):
    print("Square:", n ** 2)
if __name__ == "__main__":
    p1 = multiprocessing.Process(target=py, args=(6,))
    p1.start()
    p1.join()
  
#15
import threading
import time
def py():
    time.sleep(2)
# Sequential execution
start = time.time()
py()
py()
end = time.time()
print("Sequential Time:", end - start)
# Multithreading
start = time.time()
t1 = threading.Thread(target=py)
t2 = threading.Thread(target=py)
t1.start()
t2.start()
t1.join()
t2.join()
end = time.time()
print("Multithreading Time:", end - start)

