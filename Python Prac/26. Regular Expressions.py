"""
Regular Expressions:
Real-world applications:
- Email validation
- Mobile number validation
- Password validation
- Extracting numbers from text
- Finding and replacing words
- Extracting dates from documents

2. Important RegEx functions:
    A. re.search()
    B. re.match()
    C. re.findall()
    D. re.sub()
    E. re.split()
    
3. Important RegEx symbols
Symbol	    Meaning	                        Example
.	          Any character except newline	  a.c
^	          Starts with	                    ^Hello
$	          Ends with	                      World$
*	          Zero or more	                  ab*
+	          One or more	                    ab+
?	          Zero or one	                    ab?
{n}	        Exactly n times	                \d{4}
{n,m}	      Between n and m times          	\d{2,4}
[]	        Character set	                  [abc]
\d	        Digit (0–9)	                    \d+
\w	        Word character	                \w+
\s	        Whitespace	                    \s+
\D	        Non-digit	                      \D+
\W	        Non-word character	            \W+
\S	        Non-whitespace	                \S+

EX:
import re
text = "I am learning Python"
a = re.search("Python", text)
print(a.group())

Questons:
Q1.
Use re.search() to find the word "Python" in the string "I love Python programming".
Q2.
Use re.findall() to extract all numbers from the string "My marks are 80, 90 and 95".
Q3.
Use re.sub() to replace "Java" with "Python" in "I am learning Java".
Q4.
Use re.split() to split "Python,Java;SQL" using comma and semicolon.
Q5.
Extract all words from "Hello Python Welcome to Data Science" using re.findall().
Q6.
Extract all lowercase letters from "PyThOn123".
Q7.
Check whether a string starts with "Python" using re.match().
Q8.
Extract all words that start with a capital letter from "Python is Easy and Powerful".
Q9.
Count how many digits are present in "Python123Data45Science6".
Q10.
Validate whether an email address has a basic valid format.
Q11.
Validate an Indian mobile number containing exactly 10 digits and starting with 6, 7, 8 or 9.
Q12.
Extract dates in DD-MM-YYYY format from a string.
Q13.
Replace multiple spaces with a single space.
Q14.
Extract all words containing at least 5 characters.
Q15.
Validate a password with the following conditions:
- At least 8 characters.
- At least one uppercase letter.
- At least one lowercase letter.
- At least one digit.
- At least one special character.

"""

#1
import re

def py():
    text = "I love Python programming"
    a = re.search(r"Python", text)

    if a:
        return a.group()
    return "Not Found"

print(py())

#2
import re

def py():
    text = "My marks are 80, 90 and 95"
    return re.findall(r"\d+", text)

print(py())

#3
import re

def py():
    text = "I am learning Java"
    return re.sub(r"Java", "Python", text)

print(py())

#4
import re

def py():
    text = "Python,Java;SQL"
    return re.split(r"[,;]", text)

print(py())

#5
import re

def py():
    text = "Hello Python Welcome to Data Science"
    return re.findall(r"\w+", text)

print(py())

#6
import re

def py():
    text = "PyThOn123"
    return re.findall(r"[a-z]", text)

print(py())

#7
import re

def py():
    text = "Python is easy"
    a = re.match(r"^Python", text)

    if a:
        return "Matched"
    return "Not Matched"

print(py())

#8
import re

def py():
    text = "Python is Easy and Powerful"
    return re.findall(r"\b[A-Z][a-z]*\b", text)

print(py())

#9
import re

def py():
    text = "Python123Data45Science6"
    a = re.findall(r"\d", text)

    return len(a)

print(py())

#10
import re

def py(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if re.fullmatch(pattern, email):
        return "Valid Email"
    return "Invalid Email"

print(py("adi@gmail.com"))
print(py("adigmail.com"))

#11
import re

def py(number):
    pattern = r"^[6-9]\d{9}$"

    if re.fullmatch(pattern, number):
        return "Valid Mobile Number"
    return "Invalid Mobile Number"

print(py("9876543210"))
print(py("1234567890"))

#12
import re

def py():
    text = "Dates are 25-12-2026 and 01-01-2027"
    return re.findall(r"\b\d{2}-\d{2}-\d{4}\b", text)

print(py())

#13
import re

def py():
    text = "Python     is    very     easy"
    return re.sub(r"\s+", " ", text)

print(py())

#14
import re

def py():
    text = "Python is useful for data science"
    return re.findall(r"\b\w{5,}\b", text)

print(py())

#15
import re

def py(password):
    pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$"

    if re.fullmatch(pattern, password):
        return "Strong Password"
    return "Weak Password"

print(py("Python@123"))
print(py("python123"))
