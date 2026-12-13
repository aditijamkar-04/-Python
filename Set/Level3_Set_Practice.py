
# 1. Create a Function That Returns a Set

def create_func(s):
    return s


s = {1, 2, 3}
print(create_func(s))


# 2. Create a Function That Finds the Number of Unique Elements

def unique_ele(s):
    return len(s)


s = {3, 6, 5, 2, 3, 3, 2}
print(unique_ele(s))


# 3. Create a Function to Add an Element to a Set

def add_ele(s, ele):
    s.add(ele)                 # Without using add(): return s | {ele}
    return s


s = {1, 2, 3}
ele = 4
print(add_ele(s, ele))


# 4. Create a Function to Remove an Element Safely

def remove_ele(s, ele):
    s.discard(ele)             # Without using remove(): return s - {ele}
    return s


s = {1, 2, 3, 4}
ele = 4
print(remove_ele(s, ele))


# 5. Create a Function to Check Membership

def membership(s):
    return 5 in s


s = {1, 2, 3, 4}
print(membership(s))


# 6. Create a Function That Returns the Union of Two Sets

def union(a, b):
    return a.union(b)


a = {1, 2, 3}
b = {3, 4, 5}
print(union(a, b))


# 7. Create a Function That Returns Common Elements

def common_ele(a, b):
    return a.intersection(b)


print(common_ele({1, 2, 3}, {3, 4, 5}))


# 8. Create a Function That Checks Whether a Set Is Empty

def func(s):
    return len(s) == 0


print(func({1}))


# 9. Create a Function That Returns the Difference

def diff(a, b):
    return a - b


print(diff({1, 2, 3}, {3, 4, 5}))


# 10. Create a Function to Copy a Set

def copy_set(s):
    return s.copy()            # Alternative: return {*s}


print(copy_set({1, 2, 3}))


# 11. Find Elements Present in Exactly One of Two Sets

def find_ele(a, b):
    return a.symmetric_difference(b)


print(find_ele({1, 2, 3, 4}, {4, 5, 6}))


# 12. Find Elements That Occur in at Least Two of Three Sets

def in_at_least_two(a, b, c):
    return (a & b) | (a & c) | (b & c)


print(in_at_least_two({1, 2, 3}, {2, 3}, {2, 4}))


# 13. Find Elements That Are in Exactly One of Three Sets

def find_ele(a, b, c):
    return (a - b - c) | (b - a - c) | (c - a - b)


print(find_ele({1, 2}, {2, 3}, {1, 4}))
