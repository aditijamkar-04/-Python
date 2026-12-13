
# 25. Print Dictionary in Table Format

def table(d):
    print("Key\tValue")

    for key, value in d.items():
        print(key, "\t", value)


d = {'a': 10, 'b': 20, 'c': 30}
table(d)


# 26. Count Values Associated with a Key in a Dictionary

def count_values(d, key):
    if key in d:
        print(len(d[key]))
    else:
        print(0)


d = {
    'a': [1, 2, 3, 4, 5, 6],
    'b': [10, 20]
}

count_values(d, 'a')
count_values(d, 'b')


# 27. Convert List into Nested Dictionary of Keys

def nested_list(lst):
    d = {}
    current = d

    for item in lst:
        current[item] = {}
        current = current[item]

    print(d)


lst = ['a', 'b', 'c']
nested_list(lst)


# 28. Sort a List Alphabetically in a Dictionary

def sort_list(d):
    for key in d:
        d[key].sort()

    print(d)


d = {
    'letters': ['d', 'a', 'c', 'b']
}

sort_list(d)


# 29. Remove Spaces from Dictionary Keys

def remove_spaces(d):
    result = {}

    for key, value in d.items():
        new_key = key.replace(" ", "")
        result[new_key] = value

    print(result)


d = {
    'first name': 'riya',
    'last name': 'Patil'
}

remove_spaces(d)


# 30. Get Top Three Items in a Shop

def top_three(shop):
    result = sorted(
        shop.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for item, price in result[:3]:
        print(item, price)


shop = {
    'item1': 45.50,
    'item2': 35,
    'item3': 41.30,
    'item4': 55,
    'item5': 24
}

top_three(shop)


# 31. Get Key, Value, and Item in a Dictionary

def display(d):
    for key, value in d.items():
        print("Key:", key)
        print("Value:", value)
        print("Item:", (key, value))


d = {'a': 10, 'b': 20}
display(d)


# 32. Print Dictionary Line by Line

def display(d):
    for key, value in d.items():
        print(key, ":", value)


d = {'a': 10, 'b': 20, 'c': 30}
display(d)


# 33. Check if Multiple Keys Exist in a Dictionary

def check_keys(d, keys):
    for key in keys:
        if key in d:
            print(key, "exists")
        else:
            print(key, "does not exist")


d = {'a': 10, 'b': 20, 'c': 30}
keys = ['a', 'b', 'd']

check_keys(d, keys)


# 34. Count Number of Items in Dictionary Values That Are Lists

def count_lists(d):
    for key, value in d.items():
        if isinstance(value, list):
            print(key, len(value))


d = {
    'a': [1, 2, 3],
    'b': [10, 20],
    'c': 50
}

count_lists(d)


# 35. Sort Dictionary by Value in Descending Order

def sort_values(d):
    result = sorted(
        d.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print(result)


d = {
    'Math': 81,
    'Physics': 83,
    'Chemistry': 87
}

sort_values(d)


# 36. Create Dictionary from Two Lists Without Losing Duplicate Values

def create_dict(keys, values):
    if len(keys) != len(values):
        return "Lists must have equal lengths"

    d = {}

    for i in range(len(keys)):
        key = keys[i]
        value = values[i]

        if key in d:
            d[key].add(value)
        else:
            d[key] = {value}

    print(d)


keys = ['Class-V', 'Class-VI', 'Class-VII', 'Class-VIII']
values = [1, 2, 2, 3]

create_dict(keys, values)


# 37. Replace Dictionary Values with Their Sums

def replace_values(d):
    for key in d:
        total = 0

        for value in d[key]:
            total += value

        d[key] = total

    print(d)


d = {
    'a': [10, 20, 30],
    'b': [5, 10]
}

replace_values(d)


# 38. Match Key Values in Two Dictionaries

def match(d1, d2):
    for key in d1:
        if key in d2 and d1[key] == d2[key]:
            print(
                key,
                ":",
                d1[key],
                "is present in both"
            )


d1 = {
    'key1': 1,
    'key2': 3,
    'key3': 2
}

d2 = {
    'key1': 1,
    'key2': 2
}

match(d1, d2)
