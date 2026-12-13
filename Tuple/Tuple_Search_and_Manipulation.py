
# 9. Find repeated items in a tuple.
t = (1, 2, 3, 2, 4, 1, 5)
repeated = []

for item in t:
    if t.count(item) > 1 and item not in repeated:
        repeated.append(item)

print(tuple(repeated))


def find_repeated(t):
    repeated = ()

    for i in range(len(t)):
        count = 0

        for j in range(len(t)):
            if t[i] == t[j]:
                count += 1

        if count > 1 and t[i] not in repeated:
            repeated = repeated + (t[i],)

    return repeated


t = (1, 2, 3, 2, 4, 1, 5)
print(find_repeated(t))


# 10. Check whether an element exists within a tuple.
t = (10, 20, 30, 40, 50)

if 30 in t:
    print("Element exists")
else:
    print("Element does not exist")


def check_element(t, element):
    for x in t:
        if x == element:
            return True

    return False


t = (10, 20, 30, 40, 50)

if check_element(t, 30):
    print("Element exists")
else:
    print("Element does not exist")


# 12. Remove an item from a tuple.
t = (10, 20, 30, 40, 50)
t = list(t)
t.remove(30)
t = tuple(t)
print(t)


def remove_item(t, item):
    new_tuple = ()

    for x in t:
        if x != item:
            new_tuple = new_tuple + (x,)

    return new_tuple


t = (10, 20, 30, 40, 50)
print(remove_item(t, 30))


# 13. Slice a tuple.
t = (10, 20, 30, 40, 50)
print(t[1:4])


def slice_tuple(t, start, end):
    result = ()

    for i in range(start, min(end, len(t))):
        result = result + (t[i],)

    return result


t = (10, 20, 30, 40, 50)
print(slice_tuple(t, 1, 4))


# 14. Find the index of an item in a tuple.
t = (10, 20, 30, 40, 50)
print(t.index(30))


def find_index(t, item):
    for i in range(len(t)):
        if t[i] == item:
            return i

    return -1


t = (10, 20, 30, 40, 50)
print(find_index(t, 30))


# 15. Find the length of a tuple.
t = (10, 20, 30, 40, 50)
print(len(t))


def tuple_length(t):
    return len(t)


t = (10, 20, 30, 40, 50)
print(tuple_length(t))


# Find length using a loop.
def tuple_length_loop(t):
    count = 0

    for x in t:
        count += 1

    return count


t = (10, 20, 30, 40, 50)
print(tuple_length_loop(t))
