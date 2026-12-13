
import re

# 1. Search a Pattern Anywhere in String

s = "ababababa"
pattern = "aba"

match = re.search(pattern, s)
print(match.group() if match else "Invalid")


# 2. Find All Occurrences

s = "ababababa"
pattern = "aba"

print(re.findall(pattern, s))


# 3. Search Email Username

string = "mayur3423423@gmail.com"
pattern = r"[a-z0-9]+"

match = re.search(pattern, string)
print(match.group() if match else "Invalid")


# 4. Find All Email Username Matches

string = "mayur3423423@gmail.com"
pattern = r"[a-z0-9]+"

print(re.findall(pattern, string))


# 5. Extract Email Parts Using Groups

string = "mayurkulkarni5657@gmail.com"

pattern = r"([a-z0-9]+)(@)([a-z]+)(\.)([a-z]+)"

match = re.search(pattern, string)

if match:
    print(match.group(1))
    print(match.group(2))
    print(match.group(3))
    print(match.group(4))
    print(match.group(5))
else:
    print("Invalid")


# 6. Extract Email Parts for Masking

string = "mayurkulkarni5657@gmail.com"

pattern = r"([a-z])([a-z0-9]+)(@)([a-z]+)(\.)([a-z]+)"

match = re.search(pattern, string)

if match:
    print(match.group(1))
    print(match.group(2))
    print(match.group(3))
    print(match.group(4))
    print(match.group(5))
    print(match.group(6))

    masked_email = (
        match.group(1)
        + len(match.group(2)) * "#"
        + match.group(3)
        + match.group(4)
        + match.group(5)
        + match.group(6)
    )

    print(masked_email)
else:
    print("Invalid")


# 7. Mask Phone Number

string = "7777-8888-9999"

pattern = r"(\d)(\d+)(-)(\d+)(-)(\d{3})(\d)"

match = re.search(pattern, string)

if match:
    masked_number = (
        match.group(1)
        + len(match.group(2)) * "#"
        + match.group(3)
        + len(match.group(4)) * "#"
        + match.group(5)
        + len(match.group(6)) * "#"
        + match.group(7)
    )

    print(masked_number)
else:
    print("Invalid")


# 8. Match Repeated Group Using {3}

st1 = "hahaha"
pattern = r"(ha){3}"

match = re.match(pattern, st1)
print(match.group() if match else "Invalid")


# 9. Mask Email While Keeping First Two Characters

string1 = "mayur6769@hotmail.com"

pattern = r"(\w{2})(\w+)(@)(\w+)(\.)(\w+)"

match = re.search(pattern, string1)

if match:
    print(match.group(1))
    print(match.group(2))
    print(match.group(3))
    print(match.group(4))
    print(match.group(5))
    print(match.group(6))

    masked_email = (
        match.group(1)
        + len(match.group(2)) * "#"
        + match.group(3)
        + match.group(4)
        + match.group(5)
        + match.group(6)
    )

    print(masked_email)
else:
    print("Invalid")
