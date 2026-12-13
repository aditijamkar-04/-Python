
# Set
# 31st Aug 2026

# Set is an unordered collection.
# It allows heterogeneous data items.
# Set does not allow duplicate values.
# Set is mutable, but its elements must be immutable/hashable.
#
# Syntax:
# set_name = {item1, item2, ...}


# 1. Create an Empty Set

s1 = {}                  # This creates an empty dictionary.
print(type(s1))

s2 = set()               # This creates an empty set.
print(type(s2))


# 2. Create a Set

s3 = {2, 3, 4, 5, 6, 7}
print(s3)


# Sets do not support indexing or item assignment.
# print(s3[3])            # TypeError
# s3[3] = 1000            # TypeError


# 3. Iterate Over a Set

for i in s3:
    print(i)


# Sets do not support index-based access.
# for i in range(len(s3)):
#     print(s3[i])


# 4. add() — Add a Single Element

s3.add(1000)
print(s3)


# Custom add() Function

def my_add(s, element):
    lst = list(s)
    lst.append(element)
    return set(lst)


s = {2, 3, 4, 5, 6, 7}
element = 2000
print(my_add(s, element))


# 5. update() — Add Multiple Elements

s3.update([45, 67, 90])
print(s3)


# Custom update() Function

def my_update(s, lst):
    lst1 = list(s)
    res = lst1 + lst
    return set(res)


ss = {2, 3, 4, 5, 6, 7, 45, 67}
lst = [1000, 2000, 5000]

print(my_update(ss, lst))


# 6. remove() — Remove an Element

s3.remove(1000)
print(s3)


# Custom remove() Function

def my_remove(s, element):
    res = []

    for i in s:
        if i != element:
            res.append(i)

    return set(res)


s = {2, 3, 4, 5, 6, 7, 45, 67, 90, 1000}
element = 1000
print(my_remove(s, element))


# 7. discard() — Remove an Element Safely

s3.discard(1000)
print(s3)


# Custom discard() Function

def my_discard(s, element):
    res = []

    for i in s:
        if i != element:
            res.append(i)

    return set(res)


s = {2, 3, 4, 5, 6, 7, 45, 67}
element = 1000

print(my_discard(s, element))


# 8. pop() — Remove an Arbitrary Element

print(s3)

print(s3.pop())
print(s3)

print(s3.pop())
print(s3)


# 9. copy() — Copy a Set

s4 = s3.copy()
print(s4)


# Custom copy() Function

def my_copy(s, copy_set):
    copy_lst = list(copy_set)
    lst = list(s)

    for i in lst:
        copy_lst.append(i)

    return set(copy_lst)


s = {2, 3, 4, 5, 6, 7, 45, 67}
copy_set = set()

copy_set = my_copy(s, copy_set)
print(copy_set)

print(my_copy(s, copy_set))
