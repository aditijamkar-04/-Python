
# 1. Sort Dictionary by Value
# Sort in ascending and descending order.

def sort_dict(d):
    ascending = dict(sorted(d.items(), key=lambda x: x[1]))
    descending = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))

    print("Ascending:", ascending)
    print("Descending:", descending)


d = {'a': 3, 'b': 1, 'c': 2}
sort_dict(d)


# 2. Add Key to Dictionary
# Expected: {0: 10, 1: 20, 2: 30}

def add_key(d):
    d[2] = 30
    print(d)


d = {0: 10, 1: 20}
add_key(d)


# 3. Concatenate Dictionaries

def combine(d1, d2, d3):
    result = {}

    for key in d1:
        result[key] = d1[key]

    for key in d2:
        result[key] = d2[key]

    for key in d3:
        result[key] = d3[key]

    print(result)


dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}

combine(dic1, dic2, dic3)


# 4. Check Key Existence in Dictionary

def check_key(d, key):
    if key in d:
        print("Key exists")
    else:
        print("Key does not exist")


d = {'a': 10, 'b': 20}
check_key(d, 'a')


# 5. Iterate Over Dictionary Using For Loop

def display(d):
    for key in d:
        print(key, d[key])


d = {'a': 10, 'b': 20, 'c': 30}
display(d)


# 6. Generate Dictionary of Numbers and Their Squares

def squares(n):
    d = {}

    for i in range(1, n + 1):
        d[i] = i * i

    print(d)


squares(5)


# 7. Dictionary with Keys 1 to 15 and Their Squares

def create_dict():
    d = {}

    for i in range(1, 16):
        d[i] = i * i

    print(d)


create_dict()


# 8. Merge Two Python Dictionaries

def merge(d1, d2):
    result = {}

    for key in d1:
        result[key] = d1[key]

    for key in d2:
        result[key] = d2[key]

    print(result)


d1 = {'a': 10, 'b': 20}
d2 = {'c': 30, 'd': 40}

merge(d1, d2)


# 9. Iterate Over Dictionaries Using items()

def display(d):
    for key, value in d.items():
        print(key, value)


d = {'a': 10, 'b': 20, 'c': 30}
display(d)


# 10. Sum All Items in a Dictionary

def total(d):
    total_sum = 0

    for value in d.values():
        total_sum += value

    print(total_sum)


d = {'a': 10, 'b': 20, 'c': 30}
total(d)


# 11. Multiply All Items in a Dictionary

def multiply(d):
    result = 1

    for value in d.values():
        result *= value

    print(result)


d = {'a': 2, 'b': 3, 'c': 4}
multiply(d)


# 12. Remove a Key from a Dictionary

def remove_key(d, key):
    if key in d:
        del d[key]

    print(d)


d = {'a': 10, 'b': 20, 'c': 30}
remove_key(d, 'b')
