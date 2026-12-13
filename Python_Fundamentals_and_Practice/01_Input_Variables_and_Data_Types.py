
# Python Fundamentals
# Input, Variables and Data Types


# 1. Taking String Input

name = input("Enter your name: ")

print("Hello,", name)
print(type(name))


# 2. Taking Input - Default String Type

num = input("Enter a number: ")

print(num)
print(type(num))

# String + Integer causes TypeError.
# num = num + 2


# 3. Taking Integer Input

num = int(input("Enter a number: "))

print(num)
print(type(num))

num = num + 2

print(num)


# 4. Taking Float Input

num = float(input("Enter a number: "))

print(num)
print(type(num))

num = num + 2

print(num)


# 5. Taking Boolean Input

num = bool(input("Enter a value: "))

print(num)
print(type(num))

# Any non-empty string becomes True.
# Even input such as "False" becomes True.


# 6. Variables

var1 = 5

print(var1)

_var1 = 5

print(_var1)

# Invalid variable name: cannot start with a digit.
# 1var1 = 5

# Invalid: Python keywords cannot be variable names.
# def = 5

# "deff" is a valid variable name.
deff = 5

print(deff)


# 7. print() Function

print("My favorite colors are", "blue", "green", "red")

print("Hello", "world!")

print("Hello, world!")


# 8. Basic Data Types

# 1. Integer
age = 32

# 2. Float
weight = 72.50

# 3. String
name = "varun"

# 4. Boolean
is_boy = True

# 5. List
list1 = [100, 200, 300]

# 6. Dictionary
dict1 = {"name": "varun", "age": 32}

print(type(is_boy))
print(list1)


# 9. More Data Types

# 7. Tuple
tup = (10, 20, 28)

# 8. Set
set1 = {1, 2, 3, 4, 5}

# 9. None
house_no = None

# 10. Complex
com = 1 + 2j

# 11. Range
num = range(1, 5)

# 12. Bytes
byte = bytes([65, 66, 97])

print(type(num))
print(num)

print(type(tup))
print(type(set1))
print(type(house_no))
print(type(com))
print(type(byte))


# 10. Bytearray

byte = bytearray([65, 66, 97])

print(byte)
print(type(byte))


# 11. Checking Types Using type()

my_integer_var = 10
print(type(my_integer_var))

my_float_var = 4.50
print(type(my_float_var))

my_string_var = "hello"
print(type(my_string_var))

my_boolean_var = True
print(type(my_boolean_var))

my_set_var = {7, "hello", 8.5}
print(type(my_set_var))

my_dictionary_var = {"name": "Alice", "age": 25}
print(type(my_dictionary_var))

my_tuple_var = (7, "hello", 8.5)
print(type(my_tuple_var))

my_range_var = range(5)
print(type(my_range_var))

my_list = [22, "Hello world", 3.14, True]
print(type(my_list))

my_none_var = None
print(type(my_none_var))


# 12. TypeError Example

account_balance = "12"

# A string cannot be divided directly by an integer.
# print(account_balance / 2)


# 13. isinstance() Function

account_balance = "12"

print(isinstance(account_balance, int))  # False
print(isinstance(account_balance, str))  # True
