
# 1. Convert Alphabets, Numbers and Special Characters
# Alphabets -> #
# Special symbols -> *
# Numbers -> _

def convert(s):
    res = ""

    for i in s:
        if i.isalpha():
            res += "#"
        elif i.isdigit():
            res += "_"
        else:
            res += "*"

    return res


s = "gkjhdjf;woejfpiwo63t43242394819238enw@E%^^^*()^*I^&QP"
print(convert(s))


# 2. Count Vowels and Digits
# The original function was incomplete.
# Here, "no." is interpreted as numbers/digits.

def count_vowels_no(s):
    vowels = 0
    numbers = 0

    for i in s:
        if i.lower() in "aeiou":
            vowels += 1
        elif i.isdigit():
            numbers += 1

    return vowels, numbers


s = "this is python 123"
print(count_vowels_no(s))
