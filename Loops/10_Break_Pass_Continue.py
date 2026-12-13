
# 1. Pass Statement in If Condition

n = 10

if n > 5:
    pass

print("Program executed")


# 2. Pass Statement in For Loop

for i in range(1, 6):
    pass

print("For loop completed")



# 3. Break Statement: Stop at First Odd Number

for i in range(10):
    if i % 2 != 0:
        break

    print(i)


# 4. Continue Statement: Skip Odd Numbers

for i in range(10):
    if i % 2 != 0:
        continue

    print(i)


# 5. Break Statement: Stop at First Even Number

for i in range(10):
    if i % 2 == 0:
        break

    print(i)


# 6. Continue Statement: Skip Even Numbers

for i in range(10):
    if i % 2 == 0:
        continue

    print(i)


# 7. Break in Nested Loops

for i in range(10):
    for j in range(10):
        if i + j > 3:
            break

        print(i, j)


# 8. Break in Nested Loops using Three Variables

for i in range(5):
    for j in range(5):
        for k in range(5):
            if i + j < k:
                break

            print(i, j, k)


# 9. Break in Nested Loops using Less Than or Equal To

for i in range(5):
    for j in range(5):
        for k in range(5):
            if i + j <= k:
                break

            print(i, j, k)


# 10. Continue in the Innermost Loop

for i in range(5):
    for j in range(5):
        for k in range(5):
            if i + j < k:
                continue

            print(i, j, k)


# 11. Unreachable Code after Break

for i in range(10):
    for j in range(10):
        if i + j > 2:
            break

            # These statements never execute
            if i % 2 == 0:
                continue
            else:
                continue


# 12. Nested Conditions with Continue and Break

for i in range(10):
    for j in range(10):
        for k in range(5):

            if i % 2 == 0 and k % 2 == 0:
                continue

            elif j % 2 != 0:
                print("hello")

            else:
                break


# 13. Nested Conditions with Continue and If-Elif

for i in range(10):
    for j in range(10):

        if i % 2 != 0 and j % 2 == 0:
            continue

        elif i > 0 or j < 0:
            print("bye")

        elif i + j >= 0:
            print("hello")

        else:
            break
