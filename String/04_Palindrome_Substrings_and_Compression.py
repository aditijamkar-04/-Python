
# 1. Check Whether a String is a Palindrome

def pallidrome(s):
    i = 0
    j = len(s) - 1

    while i < j:
        if s[i] != s[j]:
            return False

        i += 1
        j -= 1

    return True


s = "abba"
print(pallidrome(s))

s = "abbab"
print(pallidrome(s))

s = "abba"
print(s == s[::-1])


# 2. Find All Possible Substrings

def substring(s):
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            print(s[i:j])


s = "abababababababababaabababababa"
substring(s)


# 3. String Slicing Examples

s = "abababababababababaabababababa"

print(s[0:1])
print(s[0:2])
print(s[0:3])

i = 0
j = len(s) - 1

print(s[i:j])


# 4. Find All Palindromic Substrings

def is_pallidrome(s):
    i = 0
    j = len(s) - 1

    while i < j:
        if s[i] != s[j]:
            return False

        i += 1
        j -= 1

    return True


def pallidromic_substring(s):
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub = s[i:j]

            if is_pallidrome(sub):
                print(sub)


s = "abababababababababaabababababa"
pallidromic_substring(s)


# 5. Avoid Consecutive Repeated Characters

# Example: aaabbcccdeeef -> abcdef

def avoiding_str_repeatation(s):
    if not s:
        return ""

    s1 = s[0]

    for i in range(1, len(s)):
        curr = s[i]
        prev = s[i - 1]

        if prev != curr:
            s1 += curr

    return s1


s = "aaabbcccdeeef"
print(avoiding_str_repeatation(s))


# 6. String Compression

# Example: aaabbcccdeeef -> a3b2c3de3f

def str_comp(s):
    if not s:
        return ""

    s1 = s[0]
    count = 1

    for i in range(1, len(s)):
        curr = s[i]
        prev = s[i - 1]

        if prev == curr:
            count += 1
        else:
            if count > 1:
                s1 += str(count)

            count = 1
            s1 += curr

    if count > 1:
        s1 += str(count)

    return s1


s = "aaabbcccdeeef"
print(str_comp(s))


# 7. String Compression Based on Even Frequency

# If character frequency is even -> character + count
# If character frequency is odd -> only character

def str_comp_even(s):
    if not s:
        return ""

    s1 = ""
    count = 1

    for i in range(1, len(s)):
        curr = s[i]
        prev = s[i - 1]

        if prev == curr:
            count += 1
        else:
            if count % 2 == 0:
                s1 += prev + str(count)
            else:
                s1 += prev

            count = 1

    # Handle the last group
    if count % 2 == 0:
        s1 += s[-1] + str(count)
    else:
        s1 += s[-1]

    return s1


s = "aabbbccccdddeeeef"
print(str_comp_even(s))
