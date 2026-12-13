
# Tuple Built-in Functions and Basic Operations

t = (10, 20, 30, 20, 40)

print(len(t))                     # len() — Count elements
print(max(t))                     # max() — Find largest value
print(min(t))                     # min() — Find smallest value
print(sum(t))                     # sum() — Add all values
print(sorted(t))                  # sorted() — Sort the tuple     # sorted() returns a list, not a tuple.
print(tuple(sorted(t)))
print(any(t))
print(all(t))                     # all() — All values are True
print(t.count(20))                # count() — Count an element            # Because 20 appears twice.
print(t.index(30))                # index() — Find position
print(t.index(20))                # Even though 20 also exists at index 3. it will still give 1

# index(value, start) — Search for a value from a specified starting position.
# Example: t.index(20, 2)


t = (10, 20, 0, 40)               # All values are non-zero, so all are considered True.
print(all(t))                     # all()
                                  # any() → At least ONE is True
                                  # all() → EVERY value is True


t = (0, 0, 10, 0)                # any() — At least one value is True
print(any(t))                    # 0 is considered False, while any non-zero number is considered True.


# Convert the string 'python' into a tuple.
text = "python"
print(tuple(text))


numbers = [10, 20, 30]          # tuple() — Convert to tuple
t = tuple(numbers)
print(t)


t = tuple("ABC")
print(t)


t = (10, 20, 30, 40)                     # enumerate() — Index + value
for index, value in enumerate(t):
    print(index, value)


names = ("Amit", "Rahul", "Sneha")          # zip() — Combine two tuples
marks = (80, 90, 85)

for name, mark in zip(names, marks):
    print(name, mark)


t = (10, 20, 30, 40)     # Create a tuple containing 10, 20, 30, 40.
print(t)


t = (50)
print(t)
print(type(t))


t = (50,)        # Create a tuple with one element, 50.
print(t)
print(type(t))


# Operations:

t1 = (10, 20, 30, 40)
t2 = (30, 40, 50, 60)


t = (10, 20, 30, 40)         # Creating a Tuple
print(t)


t = (10,)                       # Single-element tuple the comma is important.
print(type(t))


t = (10)
print(type(t))


t = (10, 20, 30, 40)               # Accessing Elements --> Tuples use indexing.

print(t[0])
print(t[2])


# Indexing
print(t[0])

# Negative indexing
print(t[-1])

# Slicing
print(t[1:4])

# Reverse
print(t[::-1])

# Concatenation
t1 = (1, 2)
t2 = (3, 4)
print(t1 + t2)

# Repetition
t4 = (5, 6)
print(t4 * 3)

# Membership
print(10 in t)
print(10 not in t)

# Swap
# Tuple → List → Tuple
# list(t)
# print(tuple(list_t))

# Unpacking
# a, b, c = t

# Extended unpacking
# a, *b = t

# Nested tuple
# t[1][0]

# Delete tuple
del t

# Comparison
print(t1 == t2)
print(t1 < t2)

# Loop
# for x in t:
#     print(x)


# Find the first, third and last element of (11, 22, 33, 44).
t = (11, 22, 33, 44, 55)

print(t[0])
print(t[2])
print(t[-1])
print(t[0:3])    # first three elements
print(t[-3:])    # last three elements
print(t[::-1])   # Reverse
print(30 in t)       # Check whether 30 exists or not
print(50 not in t)   # Check whether 50 does not exist
