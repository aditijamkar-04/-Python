
# 1. Find Minimum and Maximum Characters

s = "abc"

print(min(s))
print(max(s))


# Custom min() and max() Function

def min_max(s):
    if not s:
        return None, None

    min_ele = max_ele = s[0]

    for i in range(1, len(s)):
        if ord(max_ele) < ord(s[i]):
            max_ele = s[i]

        if ord(min_ele) > ord(s[i]):
            min_ele = s[i]

    return min_ele, max_ele


s = "abc"
print(min_max(s))


# 2. Sort Characters Based on ASCII Values

s = "xanbp"
print(sorted(s))


# Custom Sorting Function

def my_sort(s):
    s1 = list(s)

    for i in range(len(s1)):
        for j in range(i + 1, len(s1)):
            if ord(s1[i]) > ord(s1[j]):
                s1[i], s1[j] = s1[j], s1[i]

    return s1


s = "xanbp"
print(my_sort(s))


# 3. Convert String into List

s = "xanbp"

# split is a method, so call it with parentheses.
print(s.split())

print(list(s))


# 4. Convert List into String Representation

st = ['x', 'a', 'n', 'b', 'p']
print(str(st))


# 5. Reverse a String Using reversed()

s = "xanbp"
print(list(reversed(s)))


# 6. Custom Reverse Function

def my_reverse(s):
    s1 = list(s)

    i = 0
    j = len(s1) - 1

    while i < j:
        s1[i], s1[j] = s1[j], s1[i]

        i += 1
        j -= 1

    return s1


s = "xanbp"
print(my_reverse(s))


# 7. Join a List of Strings

lst = ["python", "is", "a", "programming", "language"]

string = " ".join(lst)
print(string)


# 8. Custom join() Function

def my_join(lst):
    if not lst:
        return ""

    result = lst[0]

    for i in range(1, len(lst)):
        result += " " + str(lst[i])

    return result


lst = ["python", "is", "a", "programming", "language"]
print(my_join(lst))
