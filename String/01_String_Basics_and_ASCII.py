
# String
# 1st Sep 2026

# String is a sequence of characters.
# String indexing starts from 0.
# Strings can be created using single or double quotes.

# 1. String Creation

str1 = "mayur"
print(str1)


# 2. Access String Elements

print(str1[2])
print(str1[1:4])


# 3. String Immutability

# Strings are immutable.
# We cannot change individual characters.

# str1[0] = "p"       # TypeError
# str1[0] = 30        # TypeError


# 4. String Concatenation

print(str1 + "pqr")


# 5. String Length

s = "abbabababababababa"
print(len(s))


# 6. Iterate Over a String

for i in s:
    print(i)


# 7. Count Number of a's and b's

def find_a_and_b(s):
    a_count = 0
    b_count = 0

    for i in s:
        if i == "a":
            a_count += 1
        elif i == "b":
            b_count += 1

    return a_count, b_count


s = "abbabababababababa"
print(find_a_and_b(s))


# 8. Convert String to Uppercase and Lowercase

s2 = "mayur"

print(s2.upper())

res = s2.upper()
print(res)

print(res.lower())


# 9. ASCII Values Using ord()

print(ord("A"))
print(ord("a"))
print(ord("A") + ord("a"))
print(ord("A") + 32)


# 10. Convert ASCII Value to Character Using chr()

print(chr(ord("A") + 32))


# 11. Custom Uppercase Function

def my_upper(s):
    res = ""

    for i in s:
        if "a" <= i <= "z":
            var = ord(i) - 32
            res += chr(var)
        else:
            res += i

    return res


s = "mayur"
print(my_upper(s))


# 12. Convert Lowercase to Uppercase and Uppercase to Lowercase

def convert(s):
    res = ""

    for char in s:
        if "a" <= char <= "z":
            res += chr(ord(char) - 32)
        elif "A" <= char <= "Z":
            res += chr(ord(char) + 32)
        else:
            res += char

    return res


s = "MaYuR"
print(convert(s))


# ASCII Reference:
# Lowercase to Uppercase -> ASCII - 32
# Uppercase to Lowercase -> ASCII + 32
