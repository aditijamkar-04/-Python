
# 1. Create a Set

def create_set():
    s = {10, 20, 30, 40}
    print(s)


create_set()


# 2. Iterate Over Sets

def iterate_set(s):
    for item in s:
        print(item)


s = {10, 20, 30, 40}
iterate_set(s)


# 3. Add Member(s) to a Set

def add_members(s):
    s.add(40)
    s.add(50)
    print(s)


s = {10, 20, 30}
add_members(s)


# Add Multiple Members to a Set

def add_multiple_members(s, values):
    for value in values:
        s.add(value)

    print(s)


s = {10, 20, 30}
values = [40, 50, 60]
add_multiple_members(s, values)


# 4. Remove Item(s) from a Given Set

def remove_items(s, values):
    for value in values:
        s.remove(value)

    print(s)


s = {10, 20, 30, 40, 50}
values = [20, 40]
remove_items(s, values)


# 5. Remove an Item from a Set if Present

def remove_item(s, value):
    if value in s:
        s.remove(value)
        print("Item removed")
    else:
        print("Item not found")

    print(s)


s = {10, 20, 30, 40}
remove_item(s, 20)


# 6. Create an Intersection of Sets

def intersection(s1, s2):
    result = set()

    for item in s1:
        if item in s2:
            result.add(item)

    print(result)


s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
intersection(s1, s2)


# 7. Create a Union of Sets

def union(s1, s2):
    result = set()

    for item in s1:
        result.add(item)

    for item in s2:
        result.add(item)

    print(result)


s1 = {1, 2, 3}
s2 = {3, 4, 5}
union(s1, s2)


# 8. Create Set Difference

def difference(s1, s2):
    result = set()

    for item in s1:
        if item not in s2:
            result.add(item)

    print(result)


s1 = {1, 2, 3, 4}
s2 = {3, 4, 5}
difference(s1, s2)


# 9. Create a Symmetric Difference

def symmetric_difference(s1, s2):
    result = set()

    for item in s1:
        if item not in s2:
            result.add(item)

    for item in s2:
        if item not in s1:
            result.add(item)

    print(result)


s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
symmetric_difference(s1, s2)


# 10. Check if a Set is a Subset of Another Set

def check_subset(s1, s2):
    for item in s1:
        if item not in s2:
            print("Not a subset")
            return

    print("Subset")


s1 = {1, 2}
s2 = {1, 2, 3, 4}
check_subset(s1, s2)


# 12. Remove All Elements from a Given Set

def remove_all(s):
    for item in list(s):
        s.remove(item)

    print(s)


s = {10, 20, 30, 40}
remove_all(s)


# 13. Use Frozensets

# Frozensets behave like sets, but they are immutable.

def frozen_set():
    s = frozenset([10, 20, 30, 40])

    for item in s:
        print(item)


frozen_set()


# Frozenset Operations

def operations():
    s1 = frozenset([1, 2, 3])
    s2 = frozenset([3, 4, 5])

    for item in s1:
        print(item)

    print("Union:", s1 | s2)
    print("Intersection:", s1 & s2)


operations()


# 14. Find Maximum and Minimum Values in a Set

def max_min(s):
    maximum = None
    minimum = None

    for item in s:
        if maximum is None or item > maximum:
            maximum = item

        if minimum is None or item < minimum:
            minimum = item

    print("Maximum:", maximum)
    print("Minimum:", minimum)


s = {10, 50, 20, 5, 30}
max_min(s)


# 15. Find the Length of a Set

def length_set(s):
    count = 0

    for item in s:
        count = count + 1

    print("Length:", count)


s = {10, 20, 30, 40}
length_set(s)


# 16. Check if a Given Value is Present in a Set

def check_value(s, value):
    for item in s:
        if item == value:
            print("Value is present")
            return

    print("Value is not present")


s = {10, 20, 30, 40}
check_value(s, 30)


# 17. Check if Two Sets Have No Elements in Common

def check_common(s1, s2):
    for item in s1:
        if item in s2:
            print("Sets have common elements")
            return

    print("Sets have no common elements")


s1 = {1, 2, 3}
s2 = {4, 5, 6}
check_common(s1, s2)


# 18. Check if a Set is a Superset

def check_superset(s1, s2):
    for item in s2:
        if item not in s1:
            print("Not a superset")
            return

    print("Superset")


s1 = {1, 2, 3, 4}
s2 = {1, 2}
check_superset(s1, s2)


# 19. Find Elements in a Set Not in Another

def find_difference(s1, s2):
    result = set()

    for item in s1:
        if item not in s2:
            result.add(item)

    print(result)


s1 = {1, 2, 3, 4, 5}
s2 = {3, 4, 5, 6}
find_difference(s1, s2)


# 20. Remove Intersection of a Second Set with a First Set

def remove_intersection(s1, s2):
    for item in list(s1):
        if item in s2:
            s1.remove(item)

    print(s1)


s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
remove_intersection(s1, s2)
