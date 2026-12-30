"""
File Handling:
Mode	Meaning
"r"  	Read 
"w"	  Write 
"a"	  Append 
"x"	  Create
Syntax:
file = open("data.txt", "r")
file.close()

Q1. Create and Write a File
Create a function py().
- Open a file named "student.txt" in write mode.
- Write "Welcome to Python" into the file.
- Close the file.
Q2. Read a File
Create a function py().
- Open "student.txt" in read mode.
- Read the complete content.
- Return the content.
- Close the file.
Q3. Append Data to a File
Create a function py().
- Open "student.txt" in append mode.
- Add "I am learning File Handling" to the existing content.
- Close the file.
- Read and display the updated content.
Q4. Read File Line by Line
Question: Create a function py().
- Open student.txt in read mode.
- Read the file one line at a time using readline().
- Display each line.
Q5. Read All Lines into a List
Question: Create a function py().
- Open student.txt in read mode.
- Read all lines using readlines().
- Return all lines as a list.
Q6. Count Lines, Words and Characters
Question: Create a function py().
- Read student.txt.
- Count total lines.
- Count total words.
- Count total characters.
- Return all three counts.
Q7. Copy Content from One File to Another
Question: Create a function py().
- Read content from student.txt.
- Copy the complete content into backup.txt.
- Display the copied content.
Q8. Search a Word in a File
Question: Create a function py(word).
- Read student.txt.
- Check whether the given word exists.
- Return "Word Found" or "Word Not Found".
Q9. Replace a Word in a File
Question: Create a function py(old, new).
- Read student.txt.
- Replace the old word with the new word.
- Save the updated content in the same file.
- Return updated content.
Q10. Handle File Not Found Error
Question: Create a function py().
- Try to open "unknown.txt".
- Read its content.
- Handle FileNotFoundError.
- Return "File Not Found" if the file doesn't exist.

"""

#1
def py():
    file = open("student.txt", "w")
    file.write("Welcome to Python")
    file.close()
py()

#2
def py():
    file = open("student.txt", "r")
    content = file.read()
    file.close()
    return content
print(py())

#3
def py():
    file = open("student.txt", "a")
    file.write("\nI am learning File Handling")
    file.close()
    file = open("student.txt", "r")
    content = file.read()
    file.close()
    return content
print(py())

#4
def py():
    with open("student.txt", "r") as file:
        line = file.readline()
        while line:
            print(line, end="")
            line = file.readline()
py()

#5
def py():
    with open("student.txt", "r") as file:
        content = file.readlines()
    return content
print(py())

#6
def py():
    with open("student.txt", "r") as file:
        content = file.read()
    lines = content.splitlines()
    words = content.split()
    characters = len(content)
    return len(lines), len(words), characters
print(py())

#7
def py():
    with open("student.txt", "r") as file:
        content = file.read()
    with open("backup.txt", "w") as file:
        file.write(content)
    return content
print(py())

#8
def py(word):
    with open("student.txt", "r") as file:
        content = file.read()
    if word in content.split():
        return "Word Found"
    else:
        return "Word Not Found"
print(py("Python"))
print(py("Java"))

#9
def py(old, new):
    with open("student.txt", "r") as file:
        content = file.read()
    content = content.replace(old, new)
    with open("student.txt", "w") as file:
        file.write(content)
    return content
print(py("Python", "Java"))

#10
def py():
    try:
        with open("unknown.txt", "r") as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return "File Not Found"
print(py())
