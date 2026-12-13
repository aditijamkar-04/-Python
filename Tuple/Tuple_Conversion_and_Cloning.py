
# 6. Convert a tuple to a string.
t = ("P", "y", "t", "h", "o", "n")
s = "".join(t)
print(s)


def tuple_to_string(t):
    result = ""

    for x in t:
        result = result + str(x)

    return result


t = ("P", "y", "t", "h", "o", "n")
print(tuple_to_string(t))


# 8. Create a clone of a tuple.
t = (1, 2, 3, 4, 5)
clone = t
print(clone)


def clone_tuple(t):
    new_tuple = ()

    for x in t:
        new_tuple = new_tuple + (x,)

    return new_tuple


t = (10, 20, 30, 40)
clone = clone_tuple(t)
print(clone)


# 11. Convert a list to a tuple.
lst = [1, 2, 3, 4, 5]
t = tuple(lst)
print(t)


def list_to_tuple(lst):
    t = ()

    for x in lst:
        t = t + (x,)

    return t


numbers = [10, 20, 30, 40, 50]
print(list_to_tuple(numbers))
