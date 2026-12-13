
# 1. popitem() removes and returns the last inserted item.
dict12 = {
    2: 100,
    5: 600,
    7: 800,
    10: 1000,
    11: 45
}

print(dict12.popitem())
print(dict12)


# 2. Custom implementation of popitem().
# Returns the last inserted item and the updated dictionary.
def my_popitem(dict1):
    if not dict1:
        return None, dict1

    last_key = None

    for key in dict1:
        last_key = key

    value = dict1[last_key]
    del dict1[last_key]

    return (last_key, value), dict1


dict1 = {
    1: 200,
    2: 500,
    6: 700,
    8: 1000
}

print(my_popitem(dict1))


# 3. Delete an item using del.
dict12 = {
    2: 100,
    5: 600,
    7: 800,
    10: 1000,
    11: 45
}

del dict12[10]
print(dict12)


# 4. Find the last key using a loop.
dict12 = {
    2: 100,
    5: 600,
    7: 800,
    10: 1000,
    11: 45
}

value = None

for key in dict12:
    value = key

print(value)


# 5. popitem() example.
dict1 = {
    1: 200,
    2: 500,
    6: 700,
    8: 1000
}

print(dict1.popitem())
print(dict1)


# 6. Sum of all dictionary values.
def sum_of_values_of_dict(dict1):
    total = 0

    for key in dict1:
        total += dict1[key]

    return total


dict1 = {
    1: 200,
    2: 500,
    6: 700,
    8: 1000
}

print(sum_of_values_of_dict(dict1))


# 7. Remove a key using pop().
dict1 = {
    2: 300,
    5: 700,
    8: 900,
    10: 1000
}

print(dict1.pop(2))
print(dict1)


# 8. Custom pop() using a new dictionary.
def my_pop_copy(dict1, key):
    if key not in dict1:
        return None, dict1

    value = dict1[key]
    small = {}

    for k in dict1:
        if k != key:
            small[k] = dict1[k]

    return value, small


dict1 = {
    2: 300,
    5: 700,
    8: 900,
    10: 1000
}

key = 8
print(my_pop_copy(dict1, key))


# 9. Custom pop() by modifying the original dictionary.
def my_pop(dict1, key):
    if key not in dict1:
        return None, dict1

    value = dict1[key]
    del dict1[key]

    return value, dict1


dict1 = {
    2: 300,
    5: 700,
    8: 900,
    10: 1000
}

key = 8
print(my_pop(dict1, key))


# 10. Custom del() using a new dictionary.
def my_del(dict1, key):
    new_dict = {}

    for k in dict1:
        if k != key:
            new_dict[k] = dict1[k]

    return new_dict


dict1 = {
    2: 300,
    5: 700,
    8: 900,
    10: 1000
}

key = 8
print(my_del(dict1, key))


# 11. Copy a dictionary using the built-in copy() method.
dict1 = {
    2: 300,
    5: 700,
    8: 900,
    10: 1000
}

dict2 = {}
dict2 = dict1.copy()

print(dict2)


# 12. Custom copy() implementation.
def my_copy(dict1, dict2):
    for k in dict1:
        dict2[k] = dict1[k]

    return dict2


dict1 = {
    2: 300,
    5: 700,
    8: 900,
    10: 1000
}

dict2 = {}
print(my_copy(dict1, dict2))


# 13. Update a dictionary using update().
dict1 = {
    "name": "abc",
    "city": "Hyd"
}

dict1.update({
    "marks": 75,
    "Grade": "A"
})

print(dict1)


# 14. Add a new item using a key.
dict1["school"] = "xyz"
print(dict1)


# 15. Custom update() implementation.
def my_update(dict1, update_items):
    new_dict = {}

    for k in dict1:
        new_dict[k] = dict1[k]

    for k in update_items:
        new_dict[k] = update_items[k]

    return new_dict


dict1 = {
    "name": "abc",
    "city": "Hyd"
}

update_items = {
    "marks": 75,
    "Grade": "A"
}

print(my_update(dict1, update_items))


# 16. Clear all dictionary items using clear().
dict1 = {
    "sub": "maths,eng,phy"
}

dict1.clear()
print(dict1)
