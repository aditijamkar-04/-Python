
import re


# 1. Validate Email Addresses

emails = [
    "abc123@gmail.com",
    "abc@gmail.com",
    "abc123@hotmail.com",
    "a@bc.com"
]

# Basic email validation:
# username@domain.extension

def valid_emails(emails):
    result = []
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    for email in emails:
        if re.fullmatch(pattern, email):
            result.append(True)
        else:
            result.append(False)

    return result


print(valid_emails(emails))


# 2. Validate Emails Using a Loop

emails = [
    "abc123@gmail.com",
    "@abc@gmail.com",
    "abc345@gmail",
    "abc123@hotmail.com",
    "a@bc.com"
]

result = []

for email in emails:
    ans = valid_emails([email])
    result.append(ans[0])

print(result)


# 3. Extract YouTube Video IDs from URLs

urls = [
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "https://youtu.be/abc123XYZ",
    "https://www.youtube.com/watch?v=K4TOrB7at0Y",
    "https://youtu.be/X7aK8l9mN2",
    "https://www.youtube.com/watch?v=Python123",
]

# Extract alphanumeric parts from each URL

pattern = r"([a-zA-Z0-9]+)"

for url in urls:
    print(re.findall(pattern, url))


# 4. Extract Alphanumeric Parts from Individual URLs

string = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
print(re.findall(pattern, string))

string = "https://youtu.be/abc123XYZ"
print(re.findall(pattern, string))

string = "https://www.youtube.com/watch?v=K4TOrB7at0Y"
print(re.findall(pattern, string))

string = "https://youtu.be/X7aK8l9mN2"
print(re.findall(pattern, string))

string = "https://www.youtube.com/watch?v=Python123"
print(re.findall(pattern, string))


# 5. Extract the Last Alphanumeric Part from Each URL

result = []

for url in urls:
    ans = re.findall(pattern, url)

    if ans:
        result.append(ans[-1])
    else:
        result.append("Invalid")

print(result)


# 6. Extract Words Starting with 'a'

string = "apple orange ant animal rupees"

pattern = r"(a\w*)"
print(re.findall(pattern, string))


# 7. Extract Words Starting with 'a' Using Word Boundary

string = "apple orange ant animal rupees"

pattern = r"\ba\w*"
print(re.findall(pattern, string))


# 8. Extract Words Starting with 'a' Having More Characters

string = "apple orange ant animal rupees"

pattern = r"\ba\w+"
print(re.findall(pattern, string))


# 9. Check Whether a String Contains Only Digits

string = "123456789g"

pattern = r"\d+"
print(re.findall(pattern, string))

if re.fullmatch(pattern, string):
    print("True")
else:
    print("False")


# 10. Check Whether a String Ends with .com

string = "www.google.com"

pattern = r"\.com$"

if re.search(pattern, string):
    print("True")
else:
    print("False")


# 11. Extract Non-Digit Characters

string = "www.google.com"

pattern = r"\D+"
print(re.findall(pattern, string))


# 12. Extract Words Having Exactly 5 Characters

string = "python is fun and great"

pattern = r"([a-z]{5})"
print(re.findall(pattern, string))


# 13. Extract Exact 5-Length Words

string = "python is fun and great"

pattern = r"\b[a-z]{5}\b"
print(re.findall(pattern, string))


# 14. Validate Indian Mobile Number

string = "+914631586127"

pattern = r"\+91[6-9]\d{9}"

if re.fullmatch(pattern, string):
    print("True")
else:
    print("False")


# 15. Validate Password
# Requirements:
# At least 8 characters
# At least one uppercase letter
# At least one digit

password = input("Enter password: ")

if (
    len(password) >= 8
    and re.search(r"[A-Z]", password)
    and re.search(r"\d", password)
):
    print("True")
else:
    print("False")


# 16. Extract Words Having Even Length

string = "this is python programming language"

res = re.findall(r"\w+", string)

res1 = []

for word in res:
    if len(word) % 2 == 0:
        res1.append(word)

print(res1)


# 17. Extract Words Having Even Length Using Regex

string = "this is python programming language"

pattern = r"\b(?:[a-z]{2})+\b"

print(re.findall(pattern, string))


# 18. Extract Repeated Consecutive Words

string = "Hello Hello this ia python"

pattern = r"\b([a-zA-Z]+)\s+\1\b"

print(re.findall(pattern, string))


# 19. Remove # from a String

string = "I love #python, #ML and #AI"

pattern = "#"

print(re.sub(pattern, "", string))


# 20. Extract Words Having Exactly 7 Characters from HTML

string = "<HTML><HEAD><TITLE>welCoMe</TITLE></HEAD></HTML>"

pattern = r"[a-zA-Z]{7}"

print(re.findall(pattern, string))
