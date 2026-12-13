
import re


# 1. Match All Valid IPv4 Addresses

text = "My IPs are 192.168.1.1 and 10.0.0.256."

# INVALID: [0-9]+ accepts numbers greater than 255.
# Corrected: Each octet must be between 0 and 255.

pattern = r"\b(?:(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\b"

print(re.findall(pattern, text))


# 2. Extract Email Addresses

text = "Send an email to alice@example.com or bob.smith@org.co.uk."

pattern = r"\b[\w.-]+@[\w.-]+\.\w+\b"

print(re.findall(pattern, text))


# 3. Find Dates in YYYY-MM-DD Format (1900–2099)

text = "Valid: 1999-12-31, Invalid: 1899-01-01, 2100-01-01."

# Non-capturing group avoids returning only the year.

pattern = r"\b(?:19[0-9]{2}|20[0-9]{2})-[0-9]{2}-[0-9]{2}\b"

print(re.findall(pattern, text))


# 4. Match Repeated Words

text = "He said said that was strange."

pattern = r"\b(\w+)\s+\1\b"

print(re.findall(pattern, text))


# 5. Words with Two Vowels in a Row

text = "Queueing and seeing are common, but run is not."

pattern = r"\b\w*[aeiou]{2}\w*\b"

print(re.findall(pattern, text))


# 6. Valid Time in 24-Hour Format

text = "The train leaves at 14:35 and returns at 23:59, not at 25:61."

# INVALID: [0-2][0-9] also accepts hours such as 25.
# Corrected: Hours must be between 00 and 23.

pattern = r"\b(?:[01][0-9]|2[0-3]):[0-5][0-9]\b"

print(re.findall(pattern, text))


# 7. Hashtags Not in URLs

text = "Follow us #Now or check https://example.com/#anchor"

# INVALID: #\w+ also extracts hashtags inside URLs.
# Corrected: Negative lookbehind excludes a preceding slash.

pattern = r"(?<![/\w])#\w+"

print(re.findall(pattern, text))


# 8. Hex Color Codes

text = "Primary colors: #FF0000, #00FF00, #0000FF, #123abz (invalid)"

pattern = r"#[0-9A-Fa-f]{6}\b"

print(re.findall(pattern, text))


# 9. Palindrome Words

text = "Some palindromes: racecar, madam, level. Others: hello."

words = re.findall(r"\b\w+\b", text)

print([
    word for word in words
    if word.lower() == word.lower()[::-1]
])


# 10. Numbers Not Preceded by Dollar Sign

text = "He owes 100 and paid $200."

# INVALID: \d+ extracts both numbers without checking the dollar sign.
# Corrected: Negative lookbehind excludes numbers preceded by $.

pattern = r"(?<!\$)\b\d+\b"

print(re.findall(pattern, text))


# 11. Extract Username and Domain

text = "Contact me at name@example.com."

pattern = r"\b(\w+)@(\w+\.\w+)\b"

print(re.findall(pattern, text))


# 12. Capture HTML Tags and Content

text = "<b>bold</b> and <i>italic</i>"

pattern = r"<(\w+)>(\w+)</\1>"

print(re.findall(pattern, text))


# 13. Last Word in Sentences

text = "This is good. That was better!"

# INVALID: \w+[.!?] captures the last word together with punctuation.
# Corrected: Capture the word separately.

pattern = r"\b(\w+)(?=[.!?])"

print(re.findall(pattern, text))


# 14. Python Function Names

text = "def func_one(): pass\ndef anotherFunc(x): return x"

pattern = r"\bdef\s+(\w+)\s*\("

print(re.findall(pattern, text))


# 15. Repeated 2-Letter Sequence

text = "abxxab, cdcdcd, efgh"

pattern = r"(\w{2}).*\1"

print(re.findall(pattern, text))


# 16. Words Preceded by Number

text = "3 cats, 2 dogs, one horse"

pattern = r"\d+\s+(\w+)"

print(re.findall(pattern, text))


# 17. Numbers Not Followed by %

text = "Battery: 100%, 50, 75%"

# INVALID: \d+ can partially match a number followed by %.
# Corrected: Check the complete number and exclude %.

pattern = r"(?<!\d)\d+(?!\d|%)"

print(re.findall(pattern, text))


# 18. Words Not Preceded by "not"

text = "not happy, very happy"

# INVALID: \b\w+\b extracts every word.
# Corrected: Negative lookbehind excludes words immediately
# preceded by "not " (case-sensitive).

pattern = r"(?<!not )\b\w+\b"

print(re.findall(pattern, text))


# 19. Words Followed by ?

text = "Who? What? No way!"

pattern = r"\b\w+\?"

print(re.findall(pattern, text))


# 20. Dates Not in Timestamps

text = "Date: 2025-01-01, Timestamp: 2025-01-01T13:00"

# INVALID: \d{4}-\d{2}-\d{2} also matches dates inside timestamps.
# Corrected: Word boundary prevents matching before T.

pattern = r"\b\d{4}-\d{2}-\d{2}\b"

print(re.findall(pattern, text))


# 21. Remove HTML Tags

text = "<p>This is <b>bold</b> text.</p>"

pattern = r"<.*?>"

print(re.sub(pattern, "", text))


# 22. Replace Multiple Spaces with One

text = "This has     too many    spaces."

pattern = r"\s+"

print(re.sub(pattern, " ", text))


# 23. camelCase to snake_case

text = "thisIsCamelCase and AnotherExampleHere"

pattern = r"([a-z])([A-Z])"

print(re.sub(pattern, r"\1_\2", text).lower())


# 24. Replace URLs with [LINK]

text = "Visit https://example.com and http://test.org"

pattern = r"https?://\S+"

print(re.sub(pattern, "[LINK]", text))


# 25. Normalize Line Endings

text = "Line one\rLine two\r\nLine three\n"

pattern = r"\r\n|\r|\n"

print(re.sub(pattern, "\n", text))


# 26. Nested Parentheses

text = "f(x), g(y, z), h(a(b))"

# Regex below extracts innermost parentheses only.
# INVALID: A simple regular expression cannot fully parse
# arbitrarily nested parentheses.

pattern = r"\([^()]*\)"

print(re.findall(pattern, text))


# 27. Validate Credit Card Format

text = "Card: 4111-1111-1111-1111, 1234-5678-9012-3456"

# This checks the format only, not whether the card number is genuine.

pattern = r"\b\d{4}-\d{4}-\d{4}-\d{4}\b"

print(re.findall(pattern, text))


# 28. Match MAC Address

text = "00:1B:44:11:3A:B7, invalid: 00:ZZ:44:11:3A:B7"

pattern = r"\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b"

print(re.findall(pattern, text))


# 29. Unix-Style Paths

text = "/home/user/file.txt and /var/log/syslog"

pattern = r"/[\w./-]+"

print(re.findall(pattern, text))


# 30. Valid JSON Keys

text = '{"name": "Alice", "age": 30}'

# Matches quoted keys followed by a colon.

pattern = r'"(\w+)"\s*:'

print(re.findall(pattern, text))


# 31. Match Each HTML Tag Pair

text = "<b>Hello</b><b>World</b>"

pattern = r"<(\w+)>(\w+)</\1>"

print(re.findall(pattern, text))


# 32. Quoted Strings with Escapes

text = '"He said \\"hello\\"", and then left.'

# INVALID: "[^"]*" stops at escaped quotation marks.
# Corrected: Allows escaped characters inside quotes.

pattern = r'"(?:\\.|[^"\\])*"'

print(re.findall(pattern, text))


# 33. Shortest Text Between Brackets

text = "[first][second][third]"

# Lazy quantifier *? matches the shortest possible content.

pattern = r"\[(.*?)\]"

print(re.findall(pattern, text))
