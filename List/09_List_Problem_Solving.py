
# 1. Find the sum of squares of even numbers from 1 to 10.
n = 10
i = 1
even_sum = 0

while i <= n:
    if i % 2 == 0:
        even_sum += i ** 2
    i += 1

print(even_sum)



# 1. Ishaan Loves Chocolate
def isshan_loves_chocolate(bar):
    if not bar:
        return None

    i = 0
    j = len(bar) - 1

    while i < j:
        if bar[i] > bar[j]:
            i += 1
        else:
            j -= 1

    return bar[i]


bar = [5, 3, 1, 6, 9]
print(isshan_loves_chocolate(bar))


# 2. Sort a list.
lst = [5, 3, 1, 6, 9]
lst.sort()
print(lst)


# 3. Find the product of the two largest elements using sorting.
def approach1(lst):
    if len(lst) < 2:
        return None

    lst.sort()
    return lst[-1] * lst[-2]


lst = [1, 4, 3, 6, 7, 0]
print(approach1(lst))


# 4. Find the product of the two largest distinct elements.
def product_of_max_two_elements(lst):
    largest = None
    sec_largest = None

    for i in lst:
        if largest is None or i > largest:
            sec_largest = largest
            largest = i
        elif i != largest and (sec_largest is None or i > sec_largest):
            sec_largest = i

    if sec_largest is None:
        return None

    return largest * sec_largest


print(product_of_max_two_elements([1, 4, 3, 6, 7, 0]))


# 5. Check whether a list is sorted or not.
def lst_sorted(lst):
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False

    return True


lst = [1, 2, 3, 4, 5, 6, 7]
print(lst_sorted(lst))

lst = [9, 2, 3, 4, 5, 6, 7]
print(lst_sorted(lst))

lst = [1, 2, 4, 5, 6, 7]
print(lst_sorted(lst))


# 6. Shift zeros towards the right using an extra list.
def shifting_zeros_towards_right(lst):
    result = []

    for i in lst:
        if i != 0:
            result.append(i)

    for j in lst:
        if j == 0:
            result.append(j)

    return result


lst = [2, 0, 3, 0, 0, 7]
print(shifting_zeros_towards_right(lst))
# Output: [2, 3, 7, 0, 0, 0]


# 7. Shift zeros towards the right without an extra list or append.
def shifting_zeros_in_place(lst):
    position = 0

    for i in range(len(lst)):
        if lst[i] != 0:
            lst[position] = lst[i]
            position += 1

    while position < len(lst):
        lst[position] = 0
        position += 1

    return lst


lst = [2, 0, 3, 0, 0, 7]
print(shifting_zeros_in_place(lst))
# Output: [2, 3, 7, 0, 0, 0]


# 8. Sort a binary list containing only 0s and 1s.
def sort_binary(lst):
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] > lst[j]:
                lst[i], lst[j] = lst[j], lst[i]

    return lst


lst = [0, 1, 1, 1, 0, 1, 0, 0, 0, 1]
print(sort_binary(lst))


# 9. Make alternate elements zero if that alternate element is even.
def alternate(lst):
    for i in range(1, len(lst), 2):
        if lst[i] % 2 == 0:
            lst[i] = 0

    return lst


lst = [3, 4, 5, 6, 8, 10, 24, 18]
print(alternate(lst))
# Output: [3, 0, 5, 0, 8, 0, 24, 0]



# 1. Sort a list using the built-in sort() method.
def sort_list(lst):
    lst.sort()
    return lst


lst = [0, 1, 1, 1, 0, 1, 0, 0, 0, 1]
print(sort_list(lst))


# 2. Find the factorial of the sum of list elements.
def factorial(n):
    if n < 0:
        return None

    i = 1
    fact = 1

    while i <= n:
        fact *= i
        i += 1

    return fact


def result(lst):
    sum_lst = 0

    for i in lst:
        sum_lst += i

    return factorial(sum_lst)


lst = [2, 4, 5, 6, 8]
print(result(lst))
