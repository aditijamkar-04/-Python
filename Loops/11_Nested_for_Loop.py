
# 1. Nested For Loop with Three Loops

for i in range(10):
    for j in range(10):
        if i < j and i % 2 == 0:
            for k in range(5):
                print(i + j - 3 > 2)


# 2. Nested Loops with User-Defined Limits

n = 10
m = 5

for i in range(n):
    for j in range(n):
        if i < j and i % 2 == 0:
            for k in range(m):
                print(i + j + k)
