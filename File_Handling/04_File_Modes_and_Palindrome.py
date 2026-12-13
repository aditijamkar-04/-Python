
# 1. Check Whether a File Contains a Palindrome

def check_palindrome(file):
    with open(file, "r") as f:
        data = f.read()

        i = 0
        j = len(data) - 1

        while i < j:
            if data[i] != data[j]:
                return False
            else:
                i += 1
                j -= 1

        return True


# 2. Create a File Containing a Palindrome

f2 = open("palindrome_file.txt", "w")

f2.write("abba")

f2.close()


# 3. Check Whether the File Contains a Palindrome

file = input("Enter a file name: ")

result = check_palindrome(file)

print(result)


# 4. Create a File Using Write Mode

f5 = open("tp.txt", "w")

f5.write("this is python file\n")
f5.write("file handling")

f5.close()


# 5. Read File Content

f5 = open("tp.txt", "r")

print(f5.read())

f5.close()


# 6. Write Mode Overwrites Existing Content

f5 = open("tp.txt", "w")

f5.write("this is a new line")

f5.close()


# 7. Read Updated Content

f5 = open("tp.txt", "r")

print(f5.read())

f5.close()


# 8. Write Multiple Lines Again

f5 = open("tp.txt", "w")

f5.write("this is python file\n")
f5.write("file handling\n")

f5.close()


# 9. Append Mode Adds Content at the End

f5 = open("tp.txt", "a")

f5.write("this is a new line")

f5.close()


# 10. Read Appended Content

f5 = open("tp.txt", "r")

print(f5.read())

f5.close()


# 11. Write Multiple Lines Using writelines()

lst = [
    "first line\n",
    "second line\n",
    "third line"
]

ff = open("new_data.txt", "w")

ff.writelines(lst)

ff.close()


# 12. Read Content Written Using writelines()

ff = open("new_data.txt", "r")

print(ff.read())

ff.close()
