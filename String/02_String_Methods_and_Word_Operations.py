
# 1. Split Using a Specific Character

ss4 = "screen resolution 1600x2400"
print(ss4.split("x"))


# 2. Find Maximum and Minimum Length Words

def max_min(s):
    lst = s.split()

    if not lst:
        return None, None

    max_word = min_word = lst[0]

    for ele in lst:
        if len(ele) > len(max_word):
            max_word = ele

        if len(ele) < len(min_word):
            min_word = ele

    return min_word, max_word


s = "This is a python programming"
print(max_min(s))


# 3. Split Sentence and Find Length of Each Word

lst2 = s.split()
print(lst2)

res = []

for i in lst2:
    res.append(len(i))

print(res)


# 4. Check Whether a String Contains Only Digits

s = "345"
print(s.isdigit())

s = "Hi"
print(s.isdigit())


# 5. Check Whether a String Contains Only Alphabets

s = "Hi"
print(s.isalpha())

s = "78"
print(s.isalpha())


# 6. Convert String Containing GB into Integer

s = "16GB"

# print(int(s))       # ValueError

print(s.replace("GB", ""))

r = s.replace("GB", "")
print(int(r))


# 7. Replace Using String Methods

s = "hello world"
print(s.replace("world", "python"))


# 8. Check Startswith()

string = "python is a programming language"

print(string.startswith("py"))
print(string.startswith("sd"))


# 9. Custom startswith() Function

def starts_with(string, word):
    if len(word) > len(string):
        return False

    for i in range(len(word)):
        if string[i] != word[i]:
            return False

    return True


string = "python is a programming language"
word = "python"
print(starts_with(string, word))

word = "pn"
print(starts_with(string, word))


# 10. Check endswith()

print(string.endswith("lan"))
print(string.endswith("ge"))


# 11. Custom endswith() Function

def ends_with(string, word):
    if len(word) > len(string):
        return False

    start = len(string) - len(word)

    for i in range(len(word)):
        if string[start + i] != word[i]:
            return False

    return True


string = "I am learning python"
word = "python"
print(ends_with(string, word))


# 12. Custom capitalize() Function

string = "python is a programming language"

print(string.capitalize())


def my_capitalize(string):
    result = ""

    for i in range(len(string)):
        if i == 0:
            if "a" <= string[i] <= "z":
                result += chr(ord(string[i]) - 32)
            else:
                result += string[i]
        else:
            result += string[i]

    return result


print(repr(my_capitalize(string)))


# 13. Custom title() Function

print(string.title())


def my_title(string):
    result = ""

    for i in range(len(string)):
        if i == 0 or string[i - 1] == " ":
            if "a" <= string[i] <= "z":
                result += chr(ord(string[i]) - 32)
            else:
                result += string[i]
        else:
            result += string[i]

    return result


print(my_title(string))
