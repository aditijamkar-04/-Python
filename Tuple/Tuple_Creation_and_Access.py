
# 1. Create a tuple.
t = (1, 2, 3, 4, 5)
print(t)


def create_tuple():
    t = (10, 20, 30, 40, 50)
    return t


print(create_tuple())


# 2. Create a tuple with different data types.
t = (10, "Python", 3.14, True)
print(t)


def create_tuple_different_types():
    t = (10, "Python", 3.14, True)
    return t


print(create_tuple_different_types())


# 3. Create a tuple of numbers and print one item.
t = (10, 20, 30, 40, 50)
print(t[2])


def print_item(t, index):
    return t[index]


numbers = (10, 20, 30, 40, 50)
print(print_item(numbers, 2))


# 4. Add an item to a tuple.
t = (1, 2, 3)
t = list(t)
t.append(4)
t = tuple(t)
print(t)


def add_item(t, item):
    new_tuple = ()

    for x in t:
        new_tuple = new_tuple + (x,)

    new_tuple = new_tuple + (item,)
    return new_tuple


numbers = (10, 20, 30, 40)
print(add_item(numbers, 50))


# 7. Get the fourth element from the last element of a tuple.
t = (10, 20, 30, 40, 50, 60)
print(t[-4])


def fourth_from_last(t):
    if len(t) < 4:
        return None

    return t[-4]


numbers = (10, 20, 30, 40, 50, 60)
print(fourth_from_last(numbers))


# Approach using a loop.
def fourth_from_last_loop(t):
    count = 0

    for i in range(len(t) - 1, -1, -1):
        count += 1

        if count == 4:
            return t[i]

    return None


numbers = (10, 20, 30, 40, 50, 60)
print(fourth_from_last_loop(numbers))
