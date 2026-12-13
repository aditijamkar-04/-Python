
# Yield and Nested Functions


# 1. Generator to Read Database Records

def read(database):
    for record in database:
        yield record


database = [
    {"name": "abc", "salary": 45000},
    {"name": "pqr", "salary": 50000}
]

data = read(database)

print(next(data))
print(next(data))

# Display names from database.
for record in database:
    print(record["name"])


# 2. Transform Database Records Using Generator

def transform(data):
    for record in data:
        record["name"] = record["name"].upper()
        yield record


data1 = transform(database)

print(next(data1))
print(next(data1))

# Generator is exhausted after all records are consumed.
# next(data1)  # StopIteration


# 3. Normal Function and Function References

def fun1():
    print("start")


f1 = fun1()
f2 = fun1()

print(id(f1))
print(id(f2))

del f1

print(f2)
print(id(f2))


# 4. Nested Function

def fun1():
    def fun2():
        print("hello")

    print("bye")


fun1()

# fun2() cannot be called outside fun1()
# because it is a local function.


# 5. Calling Nested Function Inside Parent Function

def fun1():
    def fun2():
        print("hello")

    fun2()
    print("bye")


fun1()


# 6. Multiple Nested Functions

def fun1():
    def fun2():
        print("hello")

    def fun3():
        print("bye")

    fun3()
    print("bbye")


fun1()


# 7. Calling Both Nested Functions

def fun1():
    def fun2():
        print("hello")

    def fun3():
        print("bye")

    fun3()
    print("bbye")
    fun2()


fun1()
