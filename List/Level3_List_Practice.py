
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Level3_list_practice.ipynb

# ============================================================
# 1. Find the Third-Largest Element
# ============================================================

numbers = [10, 25, 15, 30, 13, 49, 45, 56]

numbers.sort()

if len(numbers) >= 3:
    print("Third Largest:", numbers[-3])
else:
    print("Not Enough Elements")


# ============================================================
# 2. Find the Third-Smallest Element
# ============================================================

numbers = [10, 25, 15, 30, 13, 49, 45, 56]

numbers.sort()

if len(numbers) >= 3:
    print("Third Smallest:", numbers[2])
else:
    print("Not Enough Elements")


# ============================================================
# 3. Find the Largest and Smallest Element Together
#    Without Using min() and max()
# ============================================================

numbers = [10, 25, 15, 30, 13, 49, 45, 56]

numbers.sort()

print("Smallest:", numbers[0])
print("Largest:", numbers[-1])


# ============================================================
# 4. Find the Smallest and Largest Element Using min() and max()
# ============================================================

numbers = [40, 10, 50, 20, 30]

print("Smallest:", min(numbers))
print("Largest:", max(numbers))


# ============================================================
# 5. Find the Difference Between Maximum and Minimum
# ============================================================

numbers = [40, 10, 50, 20, 30]

difference = max(numbers) - min(numbers)

print("Difference:", difference)


# ============================================================
# 6. Find the Sum of the Largest and Smallest Numbers
# ============================================================

numbers = [40, 10, 50, 20, 30]

total = max(numbers) + min(numbers)

print("Sum:", total)


# ============================================================
# 7. Move All Zeros to the End
# ============================================================

numbers = [0, 10, 0, 20, 30, 0]

result = []

for i in numbers:
    if i != 0:
        result.append(i)

for i in numbers:
    if i == 0:
        result.append(i)

print(result)


# ============================================================
# 8. Find Common Elements Between Two Lists
# ============================================================

a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]

result = []

for i in a:
    if i in b and i not in result:
        result.append(i)

print(result)


# ============================================================
# 9. Find Elements Present in the First List but Not the Second
# ============================================================

a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]

result = []

for i in a:
    if i not in b:
        result.append(i)

print(result)


# ============================================================
# 10. Combine Two Lists Without Duplicate Elements
# ============================================================

a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]

result = []

for i in a:
    if i not in result:
        result.append(i)

for j in b:
    if j not in result:
        result.append(j)

print(result)


# ============================================================
# 11. Combine Two Lists Using the + Operator
# ============================================================

list1 = [10, 20, 30]
list2 = [40, 50, 60]

result = list1 + list2

print(result)


# ============================================================
# 12. Reverse a List Using reversed()
# ============================================================

numbers = [1, 2, 3, 4, 5]

numbers = list(reversed(numbers))

print(numbers)


# ============================================================
# 13. Reverse a List Without Using reversed()
# ============================================================

numbers = [1, 2, 3, 4, 5]

result = numbers[::-1]

print(result)


# ============================================================
# 14. Create a Sorted Copy Without Changing the Original List
# ============================================================

numbers = [45, 34, 32, 1, 5, 9]

result = sorted(numbers)

print("Original List:", numbers)
print("Sorted Copy:", result)


# ============================================================
# 15. Sort a List Using sort()
# ============================================================

numbers = [45, 34, 32, 1, 5, 9]

numbers.sort()

print(numbers)


# ============================================================
# 16. Sort a List in Descending Order Using sorted()
# ============================================================

numbers = [45, 34, 32, 1, 5, 9]

result = sorted(numbers, reverse=True)

print(result)


# ============================================================
# 17. Check Whether a List Contains Duplicate Elements
# ============================================================

numbers = [10, 20, 30, 20]

duplicate = False

for x in numbers:
    if numbers.count(x) > 1:
        duplicate = True
        break

print(duplicate)


# ============================================================
# 18. Find All Duplicate Elements
# ============================================================

numbers = [45, 1, 5, 34, 32, 1, 5, 9]

duplicates = []

for i in numbers:
    if numbers.count(i) > 1 and i not in duplicates:
        duplicates.append(i)

print(duplicates)


# ============================================================
# 19. Find the First Duplicate Element
# ============================================================

numbers = [45, 9, 1, 5, 34, 32, 1, 5, 9]

seen = []
first_duplicate = None

for i in numbers:
    if i in seen:
        first_duplicate = i
        break
    seen.append(i)

print("First Duplicate:", first_duplicate)


# ============================================================
# 20. Find the Element with the Highest Frequency
# ============================================================

numbers = [1, 2, 3, 45, 45, 1, 2, 45]

element = numbers[0]

for i in numbers:
    if numbers.count(i) > numbers.count(element):
        element = i

print("Highest Frequency Element:", element)


# ============================================================
# 21. Find the Frequency of Each Unique Element
# ============================================================

numbers = [1, 2, 3, 45, 45, 1, 2, 2]

frequency = []

for i in numbers:
    if i not in [x[0] for x in frequency]:
        frequency.append([i, numbers.count(i)])

print(frequency)


# ============================================================
# 22. Find the Element with the Lowest Frequency
# ============================================================

numbers = [1, 2, 3, 45, 45, 1, 2, 45]

element = numbers[0]

for i in numbers:
    if numbers.count(i) < numbers.count(element):
        element = i

print("Lowest Frequency Element:", element)


# ============================================================
# 23. Check Whether Two Lists Are Equal
# ============================================================

a = [1, 2, 3]
b = [1, 2, 3, 4]

if a == b:
    print(True)
else:
    print(False)


# ============================================================
# 24. Find the Total Number of Elements in Two Lists
# ============================================================

a = [1, 2, 3]
b = [1, 23, 3, 4]

total = len(a + b)

print("Total Elements:", total)


# ============================================================
# 25. Find the Average of Only Even Numbers
# ============================================================

numbers = [1, 2, 94, 4, 6, 77, 48, 23]

even_numbers = []

for i in numbers:
    if i % 2 == 0:
        even_numbers.append(i)

print("Even Numbers:", even_numbers)

if len(even_numbers) > 0:
    average = sum(even_numbers) / len(even_numbers)
    print("Average:", average)
else:
    print("No Even Numbers Found")


# ============================================================
# 26. Remove All Occurrences of a Particular Value
# ============================================================

numbers = [1, 2, 94, 3, 5, 44, 1, 3, 1]

while 1 in numbers:
    numbers.remove(1)

print(numbers)


# ============================================================
# 27. Find the First and Last Occurrence of an Element
# ============================================================

numbers = [1, 2, 94, 3, 5, 44, 1, 3]

if 1 in numbers:
    first = numbers.index(1)
    last = len(numbers) - 1 - numbers[::-1].index(1)

    print("First Occurrence:", first)
    print("Last Occurrence:", last)
else:
    print("Element Not Found")


# ============================================================
# 28. Split a List into Two Halves
# ============================================================

numbers = [10, 20, 30, 40, 50, 60]

half = len(numbers) // 2

first_half = numbers[:half]
second_half = numbers[half:]

print("First Half:", first_half)
print("Second Half:", second_half)


# ============================================================
# 29. Find All Positions of an Element
# ============================================================

numbers = [10, 20, 10, 30, 10]

positions = []

for i in range(len(numbers)):
    if numbers[i] == 10:
        positions.append(i)

print(positions)


# ============================================================
# 30. Convert User Input into a Single-Element List
# ============================================================

value = input("Enter a value: ")

result = [value]

print(result)


# ============================================================
# 31. Find the Sum of the First Half and Second Half
# ============================================================

numbers = [10, 20, 30, 40, 50, 60]

half = len(numbers) // 2

first_half = numbers[:half]
second_half = numbers[half:]

print("First Half Sum:", sum(first_half))
print("Second Half Sum:", sum(second_half))


# ============================================================
# 32. Rotate a List One Position to the Right
# ============================================================

numbers = [10, 20, 30, 40, 50, 60]

result = []

if len(numbers) > 0:
    result.append(numbers[-1])

    for i in numbers[:-1]:
        result.append(i)

print(result)


# ============================================================
# 33. Rotate a List One Position to the Left
# ============================================================

numbers = [10, 20, 30, 40, 50, 60]

result = []

if len(numbers) > 0:
    for i in numbers[1:]:
        result.append(i)

    result.append(numbers[0])

print(result)


# ============================================================
# 34. Check Whether a List Is Sorted in Ascending Order
# ============================================================

numbers = [10, 20, 30, 70, 50, 60]

if numbers == sorted(numbers):
    print("List is Sorted")
else:
    print("List is Not Sorted")


# ============================================================
# 35. Find the Missing Number from 1 to 5
# ============================================================

numbers = [3, 2, 5]

expected = sum(range(1, 6))
actual = sum(numbers)

missing = expected - actual

print("Missing Number:", missing)


# ============================================================
# 36. Find Pairs Whose Sum Is 10
# ============================================================

numbers = [2, 8, 3, 7, 5, 5]

pairs = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == 10:
            pairs.append([numbers[i], numbers[j]])

print(pairs)
