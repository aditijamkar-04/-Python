
# Generator
# 21st September 2026

import sys


# 1. Normal Function Using a List

def fun():
    result = []

    i = 1

    while i <= 500:
        result.append(i)
        i += 1

    print(result)
    print(sys.getsizeof(result))


fun()


# 2. Memory Size of a List

result = list(range(1, 501))

print(sys.getsizeof(result))


# 3. Generator Function Using yield

def generator():
    i = 1

    while i <= 500:
        yield i
        i += 1


call = generator()

# next() returns one value at a time.
print(next(call))
print(next(call))
print(next(call))
