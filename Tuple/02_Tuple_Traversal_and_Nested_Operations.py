
# Tuple Traversal and Nested Operations

# List with nested list
lst = [2, 3, 4, 5, 6, [8, 9, 10]]

# sum(lst) does not directly work with a nested list.

# Function to calculate sum of nested list elements
def my_sum(lst):
    total = 0

    for i in lst:
        if type(i) == list:
            total += my_sum(i)
        else:
            total += i

    return total


lst = [2, 3, 4, 5, 6, [8, 9, 10]]
print(my_sum(lst))

# Tuple concatenation
t1 = (2, 3, 4, 5)
t2 = (6, 7, 8, 9)

print(t1 + t2)

# Traversing a tuple using for loop
for i in t2:
    print(i)

# Traversing a tuple using range()
for i in range(len(t2)):
    print(i)

# Accessing tuple elements using index
for i in range(len(t2)):
    print(t2[i])

# WAP to find average of elements of the tuple
def avg_tuple(t):
    if len(t) == 0:
        return 0

    total = 0

    for i in t:
        total += i

    avg = total / len(t)
    return avg


t = (2, 3, 4, 5, 6, 7)
print(avg_tuple(t))

# Sum of elements in a list and nested list
lst1 = [1, 2, 3, 4, [4, 5, 6]]

value = lst1[4]
lst1.remove([4, 5, 6])

sum_lst1 = sum(lst1)
sum_lst2 = sum(value)

total_sum = sum_lst1 + sum_lst2

print(total_sum)

# Sum of nested tuple
def sum_of_nested_tuple(tt):
    total = 0

    for i in tt:
        if type(i) == tuple:
            for j in i:
                total += j
        else:
            total += i

    return total


tt = (3, 4, 5, 6, 7, (7, 8, 10))
print(sum_of_nested_tuple(tt))

# Sum of nested list inside tuple
def sum_of_nested_tuple(tt):
    total = 0

    for i in tt:
        if type(i) == list:
            for j in i:
                total += j
        else:
            total += i

    return total


tt = (3, 4, 5, 6, 7, [7, 8, 10])
print(sum_of_nested_tuple(tt))

# Tuple is immutable
t = (2, 3, 4, 5)

# t.append(100)

t = (2, 3, 4, 5)
t2 = (5, 6, 7, 8)

# t.extend(2)

# We cannot use append() and extend() with tuples.
