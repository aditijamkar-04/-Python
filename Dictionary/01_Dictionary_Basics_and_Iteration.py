
# Dictionary
#
# Dictionary:
# - A dictionary stores data in key-value pairs.
# - Each key-value pair is called a dictionary item.
# - Dictionary keys must be unique.
# - Values can be duplicated.
# - Dictionary is mutable.
#
# Syntax:
# dict_name = {
#     "key1": value1,
#     "key2": value2
# }
#
# Dictionary keys must be hashable.
# Common immutable key types:
# 1. Integer
# 2. Float
# 3. Complex
# 4. Boolean
# 5. String
# 6. Tuple (if all its elements are hashable)
#
# Lists, sets and dictionaries cannot be used as dictionary keys.
# A custom class object can be a key if it is hashable.
#
# Dictionaries use a hash table internally.
# A hash function maps a key to a hash value.
# Python provides the hash() function.
#
# Average time complexity:
# Insertion, deletion and lookup: O(1)
# Worst-case time complexity can be O(n).


# 1. Create an empty dictionary.
dict1 = {}
print(type(dict1))


# 2. Dictionary with integer keys.
dict2 = {
    1: 200,
    2: 300,
    5: 600
}
print(dict2)


# 3. Dictionary with float keys.
dict3 = {
    2.1: 2000,
    3.2: 5000,
    5.6: 7000
}
print(dict3)


# 4. Dictionary with complex keys.
dict4 = {
    3 + 5j: 600,
    7 + 8j: 700
}
print(dict4)


# 5. Dictionary with Boolean keys.
dict5 = {
    True: 100,
    False: 200
}
print(dict5)


# 6. Dictionary with string keys.
dict6 = {
    "abc": 100,
    "pqr": 200
}
print(dict6)


# 7. Lists cannot be dictionary keys because they are mutable.
# dict7 = {
#     [1, 2, 3]: 4000,
#     [5, 6, 7]: 7000
# }
# TypeError: unhashable type: 'list'


# 8. Tuples can be dictionary keys if their elements are hashable.
dict8 = {
    (1, 2, 3): 4000,
    (5, 6, 7): 7000
}
print(dict8)


# 9. Sets cannot be dictionary keys.
# dict9 = {
#     {1, 2, 3}: 4000,
#     {5, 6, 7}: 7000
# }
# TypeError: unhashable type: 'set'


# 10. Dictionaries cannot be dictionary keys.
# dict10 = {
#     {1: 200, 2: 300}: 5000,
#     {5: 400, 6: 700}: 7000
# }
# TypeError: unhashable type: 'dict'


# 11. Access and update a dictionary.
print(dict2)

dict2[10] = 9000
print(dict2)


# 12. Duplicate keys are not allowed.
# The latest value replaces the previous value.
dict10 = {
    1: 200,
    1: 300,
    5: 400,
    5: 700
}
print(dict10)


# 13. Iterate through dictionary keys.
for key in dict10:
    print(key)


# 14. Iterate through dictionary values.
for key in dict10:
    print(dict10[key])


# 15. Iterate through keys and values using items().
for key, value in dict10.items():
    print(key, value)


# 16. Display dictionary.
print(dict10)


# 17. Display dictionary keys.
print(dict10.keys())


# 18. Display dictionary values.
print(dict10.values())
