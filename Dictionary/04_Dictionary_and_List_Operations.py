
# 1. Find common elements between two lists.
def common_elements(lst1, lst2):
    result = []

    for i in lst1:
        for j in lst2:
            if i == j:
                result.append(i)

    return result


lst1 = [3, 4, 5, 6, 7]
lst2 = [6, 7, 8, 9]

print(common_elements(lst1, lst2))


# 2. Find common elements using a dictionary.
# Optimized approach using dictionary lookup.
def common_element_optimized_version(lst1, lst2):
    result = []
    small = {}

    for i in lst2:
        small[i] = 1

    for i in lst1:
        if i in small:
            result.append(i)

    return result


lst1 = [3, 4, 5, 6, 7]
lst2 = [6, 7, 8, 9]

print(common_element_optimized_version(lst1, lst2))


# 3. Access elements from a dictionary containing lists.
dict1 = {
    1: [4, 5, 6, 7, 8],
    5: [6, 7, 8, 9, 10],
    7: [100, 200, 500]
}

print(dict1[5][4])
print(dict1[7][2])


# 4. Add an element to a list stored inside a dictionary.
dict1[5].append(1000)
print(dict1)


# 5. Separate even and odd numbers into dictionary lists.
def even_odd_dict(lst):
    result = {
        "even": [],
        "odd": []
    }

    for i in lst:
        if i % 2 == 0:
            result["even"].append(i)
        else:
            result["odd"].append(i)

    return result


lst = [2, 3, 4, 5, 6, 7, 8, 10, 16, 19]
print(even_odd_dict(lst))


# 6. Separate vowels and consonants into dictionary lists.
def my_string(string):
    result = {
        "vowels": [],
        "consonants": []
    }

    for i in string:
        if i.lower() in ["a", "e", "i", "o", "u"]:
            result["vowels"].append(i)
        elif i.isalpha():
            result["consonants"].append(i)

    return result


string = "jai shree mahakal"

for i in string:
    print(i)

print(my_string(string))


# 7. Create a dictionary containing each number and
# the sum of that number and the next number.
def sum_alternate(lst):
    result = {}

    for i in range(len(lst) - 1):
        result[lst[i]] = lst[i] + lst[i + 1]

    return result


lst = [3, 4, 5, 6, 7, 8, 9, 1]
print(sum_alternate(lst))
