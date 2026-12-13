
# 1. Combine two dictionaries.
# If a key exists in both dictionaries, add their values.

d1 = {
    1: 200,
    3: 500,
    5: 600
}

d2 = {
    3: 500,
    5: 700,
    8: 900
}


def combine_dict(d1, d2):
    result = {}

    for key in d1:
        if key in d2:
            result[key] = d1[key] + d2[key]
        else:
            result[key] = d1[key]

    for key in d2:
        if key not in result:
            result[key] = d2[key]

    return result


print(combine_dict(d1, d2))


# 2. Convert a list into a dictionary.
# List values become keys and their indices become values.

lst = [3, 4, 5, 6, 7, 8, 9]

small = {}

for i in lst:
    small[i] = 1

print(small)


def converting_list_to_dict(lst):
    new_dict = {}

    for i in range(len(lst)):
        new_dict[lst[i]] = i

    return new_dict


lst = [3, 4, 5, 6, 7, 8, 9]
print(converting_list_to_dict(lst))


# 3. Find the minimum and maximum dictionary values.
def finding_min_max_dict(dict2):
    if not dict2:
        print("Dictionary is empty.")
        return

    values = dict2.values()

    min_val = min(values)
    max_val = max(values)

    print("Minimum value:", min_val)
    print("Maximum value:", max_val)


dict2 = {
    1: 200,
    3: 1000,
    5: 1300,
    8: 900
}

finding_min_max_dict(dict2)


# 4. Convert a list of tuples into a dictionary.
def converting_list_to_dict(data):
    return dict(data)


data = [
    (12, "abc"),
    (20, "pqr"),
    (30, "xyz")
]

print(converting_list_to_dict(data))
