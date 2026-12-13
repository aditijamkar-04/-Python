
# Set Operations


# 1. intersection() — Find Common Elements

s1 = {3, 4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10}

print(s1.intersection(s2))


# Custom intersection() Function

def my_intersection(s1, s2):
    res = set()

    for i in s1:
        for j in s2:
            if i == j:
                res.add(i)

    return res


s1 = {3, 4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10}

print(my_intersection(s1, s2))


# 2. difference() — Find Elements in First Set Only

s1 = {3, 4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10}

print(s1.difference(s2))
print(s2.difference(s1))


# Custom difference() Function — s1 - s2

def my_diff(s1, s2):
    res = set()

    for i in s1:
        if i not in s2:
            res.add(i)

    return res


s1 = {3, 4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10}

print(my_diff(s1, s2))


# Custom difference() Function — s2 - s1

def my_diff_reverse(s1, s2):
    res = set()

    for i in s2:
        if i not in s1:
            res.add(i)

    return res


print(my_diff_reverse(s1, s2))


# 3. symmetric_difference() — Elements in Either Set but Not Both

# s1.symmetric_difference(s2) = (s1 - s2).union(s2 - s1)

s1 = {3, 4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10}

print(s1.symmetric_difference(s2))


# Custom symmetric_difference() Function

def sy_diff(s1, s2):
    res = set()

    for i in s1:
        if i not in s2:
            res.add(i)

    for i in s2:
        if i not in s1:
            res.add(i)

    return res


print(sy_diff(s1, s2))


# 4. issubset() — Check Whether One Set Is a Subset of Another

s2 = {1, 2, 3, 4, 5, 6}
s3 = {5, 6}

print(s2.issubset(s3))
print(s3.issubset(s2))


# Custom issubset() Function

def my_sub(s2, s3):
    for i in s2:
        if i not in s3:
            return False

    return True


print(my_sub(s2, s3))
print(my_sub(s3, s2))


# 5. issuperset() — Check Whether One Set Is a Superset of Another

print(s2.issuperset(s3))
print(s3.issuperset(s2))


# Custom issuperset() Function

def my_superset(s2, s3):
    for i in s3:
        if i not in s2:
            return False

    return True


print(my_superset(s2, s3))
print(my_superset(s3, s2))


# 6. isdisjoint() — Check Whether Two Sets Have No Common Elements

s1 = {4, 5, 6}
s2 = {7, 8, 9}

print(s1.isdisjoint(s2))
print(s2.isdisjoint(s1))


s3 = {1, 2, 3}
s4 = {3, 4, 5}

print(s3.isdisjoint(s4))
