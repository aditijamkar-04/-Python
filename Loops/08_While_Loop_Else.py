
# 1. While Loop with Else

n = int(input("Enter a number: "))

i = 1

while i <= n:
    print(i)
    i += 1
else:
    print(i + 1)


# 2. While-Else with Done Message

i = 1

while i <= 10:
    print(i)
    i += 1
else:
    print("Done")


# 3. While-Else When Condition is Initially False

i = 11

while i <= 10:
    print(i)
    i += 1
else:
    print("Done")


# 4. Nested While Loop Inside Else

i = 1
j = 1
n = 10

while i <= n:
    print(i)
    i += 1
else:
    while j <= n:
        print(j + 1)
        j += 1


# 5. Nested While Loops Inside Else

i = 1
j = 1
n = 10

while i <= n:
    print(i)
    i += 1
else:
    while j <= n:
        k = 1

        while k <= n:
            print(i + j + k)
            k += 1

        j += 1



# For_Loop_and_Range --->

# 1. For Loop with Range

for i in range(0, 10, 1):
    print(i)


# 2. Reverse Order using For Loop

for i in range(11, 0, -1):
    print(i)


# 3. Reverse Order from 10 to 2

for i in range(10, 1, -1):
    print(i)


# 4. Reverse Order from 10 to 1

for i in range(10, 0, -1):
    print(i)


# 5. Range with User Input

n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print(i)


# 6. Range with a Step Value

for i in range(0, 20, 2):
    print(i)


# 7. Range with Negative Step

for i in range(20, 0, -2):
    print(i)


# 8. Range with a Variable

start = 1
stop = 10
step = 2

for i in range(start, stop, step):
    print(i)
