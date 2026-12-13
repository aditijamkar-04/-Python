
# 1. Longest Consecutive Sequence

def longest_consecutive(nums):
    if not nums:
        return set()

    nums = set(nums)
    longest = set()

    for num in nums:
        if num - 1 not in nums:
            current = num
            sequence = set()

            while current in nums:
                sequence.add(current)
                current += 1

            if len(sequence) > len(longest):
                longest = sequence

    return longest


print(longest_consecutive({100, 4, 9, 123, 200, 1, 6, 2, 3}))
# Time: O(n) average, Space: O(n)


# 2. Happy Number

def is_happy(n):
    if n <= 0:
        return False

    seen = set()

    while n != 1:
        if n in seen:
            return False

        seen.add(n)
        n = sum(int(digit) ** 2 for digit in str(n))

    return True


print(is_happy(19))


# 3. Find Duplicate Characters

def duplicate_characters(s):
    duplicates = set()

    for ch in s:
        if s.count(ch) > 1:
            duplicates.add(ch)

    return duplicates


print(duplicate_characters("programming"))


# 4. Find Unique Element

def unique_ele(s):
    r = set()

    for i in s:
        if i in r:
            r.remove(i)
        else:
            r.add(i)

    return r


print(unique_ele([1, 2, 3, 3, 2, 5]))


# 5. Jewels and Stones

def str_count(je, s):
    r = set(je)
    count = 0

    for i in s:
        if i in r:
            count += 1

    return count


print(str_count("aA", "aAAbbbb"))  # r = {'a', 'A'}


# 6. Check Pangram
# Return True if a sentence contains every English alphabet letter at least once.

def pangram(s):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    characters = set(s.lower())

    return alphabet.issubset(characters)


print(pangram("1234141ma"))


# 7. Find Missing Characters
# Given two strings, find characters present in the first string but not in the second.

def m_char(a, b):
    s = set()

    for i in a:
        if i not in b:
            s.add(i)

    return s


print(m_char("abcdef", "abc"))


# 8. Check if Two Strings Have Common Characters

def str_char(a, b):
    s = set()

    for i in a:
        if i in b:
            return True       # s.add(i)

    return False              # return s


print(str_char("hello", "world"))
