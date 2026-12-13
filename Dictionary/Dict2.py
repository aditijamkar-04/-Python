
# 13. Map Two Lists into a Dictionary

def create_dict(keys, values):
    if len(keys) != len(values):
        return "Lists must have equal lengths"

    d = {}

    for i in range(len(keys)):
        d[keys[i]] = values[i]

    print(d)


keys = ['a', 'b', 'c']
values = [10, 20, 30]

create_dict(keys, values)


# 14. Sort Dictionary by Key

def sort_by_key(d):
    result = {}

    for key in sorted(d):
        result[key] = d[key]

    print(result)


d = {'c': 30, 'a': 10, 'b': 20}
sort_by_key(d)


# 15. Get Maximum and Minimum Values of a Dictionary

def max_min(d):
    if not d:
        print("Dictionary is empty")
        return

    maximum = max(d.values())
    minimum = min(d.values())

    print("Maximum:", maximum)
    print("Minimum:", minimum)


d = {'a': 10, 'b': 50, 'c': 20}
max_min(d)


# 16. Display Dictionary Fields

def get_fields(d):
    for key, value in d.items():
        print(key, ":", value)


d = {
    "name": "Adi",
    "age": 22,
    "branch": "AI & DS"
}

get_fields(d)


# 17. Remove Duplicate Values from Dictionary

def remove_duplicates(d):
    result = {}

    for key, value in d.items():
        if value not in result.values():
            result[key] = value

    print(result)


d = {'a': 10, 'b': 20, 'c': 10, 'd': 30}
remove_duplicates(d)


# 18. Check if a Dictionary is Empty

def check_empty(d):
    if len(d) == 0:
        print("Dictionary is empty")
    else:
        print("Dictionary is not empty")


d = {}
check_empty(d)


# 19. Combine Two Dictionaries by Adding Values

def combine(d1, d2):
    result = {}

    for key in d1:
        result[key] = d1[key]

    for key in d2:
        if key in result:
            result[key] += d2[key]
        else:
            result[key] = d2[key]

    print(result)


d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}

combine(d1, d2)


# 20. Print All Distinct Values in a Dictionary List

def distinct_values(data):
    result = set()

    for d in data:
        for value in d.values():
            result.add(value)

    print("Unique Values:", result)


data = [
    {"V": "S001"},
    {"V": "S002"},
    {"VI": "S001"},
    {"VI": "S005"},
    {"VII": "S005"},
    {"V": "S009"},
    {"VII": "S007"}
]

distinct_values(data)


# 21. Create Combinations of Letters from Dictionary Keys

def combinations(d):
    for x in d['1']:
        for y in d['2']:
            print(x + y)


d = {
    '1': ['a', 'b'],
    '2': ['c', 'd']
}

combinations(d)


# 22. Find Highest 3 Values of Corresponding Keys

def highest_three(d):
    result = sorted(
        d.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for key, value in result[:3]:
        print(key, value)


d = {
    'a': 50,
    'b': 90,
    'c': 70,
    'd': 100,
    'e': 60
}

highest_three(d)


# 23. Combine Values in a List of Dictionaries

def combine(data):
    result = {}

    for item in data:
        name = item['item']
        amount = item['amount']

        if name in result:
            result[name] += amount
        else:
            result[name] = amount

    print(result)


data = [
    {'item': 'item1', 'amount': 400},
    {'item': 'item2', 'amount': 300},
    {'item': 'item1', 'amount': 750}
]

combine(data)


# 24. Create Dictionary from a String (Letter Frequency)

def count_letters(text):
    d = {}

    for ch in text:
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1

    print(d)


count_letters("w3resource")
