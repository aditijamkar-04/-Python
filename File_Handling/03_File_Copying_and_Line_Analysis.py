
# 1. Create File 1

f1 = open("file1.txt", "w")

f1.write("this is a content of file1\n")
f1.write("copy the content of file1 to file2")

f1.close()


# 2. Copy Content from File 1 to File 2

f1 = open("file1.txt", "r")

f2 = open("file2.txt", "w")

data = f1.read()

f2.write(data)

f1.close()
f2.close()


# 3. Read Copied File

f2 = open("file2.txt", "r")

print(f2.read())

f2.close()


# 4. Count Vowels and Consonants in Each Line
# Write the counts into another file.

f1 = open("file1.txt", "r")

f2 = open("result.txt", "w")

lines = f1.readlines()

for line in lines:
    vowel = 0
    consonant = 0

    for ch in line.lower():
        if ch in "aeiou":
            vowel += 1
        elif ch.isalpha():
            consonant += 1

    f2.write("Vowels: " + str(vowel) + "\n")
    f2.write("Consonants: " + str(consonant) + "\n")

f1.close()
f2.close()


# 5. Read File Using readlines()

f2 = open("file2.txt", "r")

lst = f2.readlines()

print(lst)

f2.close()


# 6. Read Vowel and Consonant Counts

f2 = open("result.txt", "r")

print(f2.read())

f2.close()


# 7. Create a File for Character Counting

f3 = open("test.txt", "w")

f3.write("dfufgwbfahwg6r827362973827 nd666 &^^%^%I&(*\n")
f3.write("kdhgfrfgshdfjsdbf768 6786  766%%^(^$%^$%&#()(\n")

f3.close()


# 8. Read the Test File

f3 = open("test.txt", "r")

print(f3.read())

f3.close()


# 9. Count Alphabets, Digits, Special Symbols and Spaces
# Write each count into another file, line by line.

f3 = open("test.txt", "r")

f4 = open("new_result.txt", "w")

lines = f3.readlines()

for line in lines:
    alpha = 0
    digit = 0
    special_char = 0
    space = 0

    for ch in line:
        if ch.isalpha():
            alpha += 1
        elif ch.isdigit():
            digit += 1
        elif ch.isspace():
            space += 1
        else:
            special_char += 1

    f4.write("Alphabets: " + str(alpha) + "\n")
    f4.write("Digits: " + str(digit) + "\n")
    f4.write("Spaces: " + str(space) + "\n")
    f4.write("Special symbols: " + str(special_char) + "\n")

f3.close()
f4.close()


# 10. Read the Result File

f4 = open("new_result.txt", "r")

print(f4.read())

f4.close()


# 11. Read a File Using with Statement

# with is a context manager.
# It automatically closes the file after the block executes.

with open("new_result.txt", "r") as file:
    print(file.read())
