
# Typecasting and String Operations


# 1. Input Without Typecasting

num1 = input("Enter 1st number: ")
num2 = input("Enter 2nd number: ")

# Both inputs are strings, so + performs concatenation.
print(num1 + num2)


# 2. Input With Typecasting

num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))

print(num1 + num2)


# 3. Type Promotion

num1 = 20
num2 = 20.5

print(num1 + num2)
print(num1 * num2)


# 4. Typecasting and Number Conversion

a = 11

f = float(a)
print(f)

b = hex(a)
print(b)

c = oct(a)
print(c)

d = bin(a)
print(d)


# 5. ord() and chr()

char = "A"

e = ord(char)
print(e)

e = 65

char = chr(e)
print(char)


# 6. Escape Characters

print("I'll call you later")

# Invalid: the apostrophe ends the string early.
# print('I'll call you later')

print('I\'ll call you later')

# Invalid: inner double quotes need escaping.
# print("Prepare well for "GATE-2026" exam")

print("Prepare well for \"GATE-2026\" exam")


# 7. Basic String

a = "Hello, Smashers!"

print(a)


# 8. Newline Character

a = "Hello, \nSmashers!"

print(a)


# 9. Tab Character

a = "Hello, \tSmashers!"

print(a)


# 10. Multiple Tab Characters

a = "Hello, \t\tSmashers!"

print(a)


# 11. Carriage Return

x = "no__benefites__of_study\rHuge_benefites"

print(x)


# 12. String Indexing and Slicing

my_str = "Hello world"

print(my_str[8:])  # rld
print(my_str)

# Invalid: empty slice syntax is not allowed.
# print(my_str[])


# 13. String Slicing With Step

my_str = "Hello world"

print(my_str[0:11:2])  # Hlowrd


# 14. Slicing and upper()

str1 = "Gate Smasher"

substr = str1[5:10].upper()

print(substr)


# 15. Newline Escape Character: \n

# Breaks the string into a new line.
print("Hello, World!\nWelcome to Python.")


# 16. Tab Escape Character: \t

# Inserts tab space between words or characters.
print("Name\tAge\tLocation")


# 17. Backslash Escape Character: \\

# Inserts a literal backslash.
print("This is a backslash: \\")


# 18. Single Quote Escape Character: \'

# Allows a single quote inside a single-quoted string.
print('It\'s a great day!')


# 19. Double Quote Escape Character: \"

# Allows double quotes inside a double-quoted string.
print("He said, \"Hello!\"")


# 20. Carriage Return Escape Character: \r

# Moves the cursor to the beginning of the line.
print("Hello, World!\rHi")


# 21. Newline Character: \n

print("Hello, World!\nHi")


# 22. Backspace Escape Character: \b

print("Hello, World!\b")


# 23. Form Feed Escape Character: \f

print("Hello\fWorld!")


# 24. Vertical Tab Escape Character: \v

print("Hello\vWorld!")


# 25. Hexadecimal Escape Character: \xhh

# Represents a character using its hexadecimal value.
print("Hello \x48\x65\x6C\x6C\x6F")
