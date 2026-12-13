
# While Loop Basics

# Definition:
# A while loop repeatedly executes a block of code as long as
# the given condition is True.

# Basic Structure:
# initialization
# while condition:
#     statements
#     updation


# 1. Print Numbers from 1 to 10

i = 1  # Initialization

while i <= 10:  # Condition
    print(i)
    i += 1  # Updation


# 2. Print Numbers from 10 to 1

i = 10

while i >= 1:
    print(i)
    i -= 1


# 3. Print Odd Numbers Using Arithmetic Operators

i = 1

while i <= 10:
    print(i * 2 + 1)
    i += 1


# 4. Print Numbers Using Left Shift Operator

i = 1

while i <= 10:
    print(i * 2 << 1)
    i += 1

# Left shift by 1 is equivalent to multiplying by 2.
# Therefore, i * 2 << 1 produces i * 4.


# 5. Print Squares Using Left Shift for Updation

i = 1

while i <= 10:
    print(i ** 2)
    i <<= 1

# i <<= 1 is equivalent to i = i << 1.
# The values of i become 1, 2, 4, 8, 16.
# The loop stops when i becomes 16.


# 6. Print Values Using Left Shift and Multiplication

i = 1

while i <= 10:
    print(i << 1 * 2)
    i *= 2

# Multiplication has higher precedence than left shift.
# Therefore, i << 1 * 2 is evaluated as i << (1 * 2).


# 7. Conditional Statements Inside a While Loop

i = 1

while i <= 20:
    if i % 2 == 0:
        print(i ** 2)
    else:
        print(i + 2)

    i += 2

# Note:
# Since i starts at 1 and increases by 2,
# it always remains odd.
# Therefore, the else block executes in every iteration.
