
# 1. Find Intersection Between Three Sets

def common_element(s1, s2, s3):
    res = set()

    for i in s1:
        for j in s2:
            for k in s3:
                if i == j and j == k:
                    res.add(i)

    return res


s1 = {4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10, 11}
s3 = {9, 10, 11}

print(common_element(s1, s2, s3))


# 2. Find Elements Present Only in the First Set
# Elements in s1 but not in s2 and s3.

def set_diff(s1, s2, s3):
    res = set()

    for i in s1:
        if i not in s2 and i not in s3:
            res.add(i)

    return res


s1 = {4, 5, 6, 7, 8, 9}
s2 = {7, 8, 9, 10, 11}
s3 = {9, 10, 11}

print(set_diff(s1, s2, s3))


# 3. Happy Number

# Example:
# 19 -> 1² + 9² = 82
# 82 -> 8² + 2² = 68
# 68 -> 6² + 8² = 100
# 100 -> 1² + 0² + 0² = 1
# Therefore, 19 is a Happy Number.


def happy_no(n):
    if n <= 0:
        return False

    seen = set()

    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(digit) ** 2 for digit in str(n))

    return n == 1


n = 19
print(happy_no(n))

print(happy_no(20))
