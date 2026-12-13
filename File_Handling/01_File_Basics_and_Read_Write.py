
# File Handling
# 8th September 2026

# A file is a named location on secondary storage (HDD/SSD).
# Files are mainly of two types:
# 1. Text files: Store readable characters.
# 2. Binary files: Store images, videos, audio, PDFs, etc.
#
# Why do we need files?
# To preserve data even after a program finishes.
#
# Data can be stored using:
# 1. Files
# 2. Databases
#
# File handling operations:
# 1. Open a file
# 2. Read a file
# 3. Write to a file
# 4. Append data
# 5. Close a file
#
# open() modes:
# "r" -> Read
# "w" -> Write (creates or overwrites a file)
# "a" -> Append (adds content at the end)
# "x" -> Create a new file; raises an error if it exists.
# Default mode is "r".


# Basic Input and Output

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)


# 1. Write Age into a File

f = open("demo.txt", "w")

age = input("Enter your age: ")

f.write(age)

f.close()


# 2. Read Content from a File

f = open("demo.txt", "r")

print(f.read())

f.close()


# 3. Write Multiple Lines into a File

f1 = open("myfile.txt", "w")

f1.write("This is a Python class\n")
f1.write("File handling topic is going")

f1.close()


# 4. Read Multiple Lines from a File

f1 = open("myfile.txt", "r")

print(f1.read())

f1.close()


# 5. Write Content into a New File

f2 = open("new_file.txt", "w")

f2.write("hrhegfsefhulkebsfjhsebdjkfdsav\n")
f2.write("#%$&^^^&%&^)(()(&(*^&%&%$^$^%^&$&%\n")
f2.write("742356492374723428942736388743264")

f2.close()


# 6. Read Content from the New File

f2 = open("new_file.txt", "r")

print(f2.read())

f2.close()


# 7. Replace Alphabets, Digits and Special Symbols

# Alphabet -> #
# Digit -> *
# Special symbol -> &

f2 = open("new_file.txt", "r")

content = f2.read()

f2.close()

result = ""

for ch in content:
    if ch == "\n":
        result += "\n"
    elif ch.isalpha():
        result += "#"
    elif ch.isdigit():
        result += "*"
    else:
        result += "&"

print(result)
