
# 16. Character Type Classification

# Check whether the entered character is:
# 1. Alphabet
# 2. Digit
# 3. Special character

word = input("Enter anything: ")

if ('A' <= word <= 'Z') or ('a' <= word <= 'z'):
    print("Alphabet")
elif '0' <= word <= '9':
    print("Digit")
else:
    print("Special character")


# Original Code Observation:
# The above comparison works correctly for a single character.
# If the user enters multiple characters, the classification may be incorrect.
# Example: "ABC" is not classified as an alphabet.


# 17. Vowel or Consonant Check

# Vowels: a, e, i, o, u
# Other alphabets are consonants.

al = input("Enter alphabet: ")

if (al == 'a') or (al == 'e') or (al == 'i') or (al == 'o') or (al == 'u'):
    print("Vowel")
else:
    print("Consonant")



# The original logic checks only lowercase vowels.
# Uppercase vowels such as A, E, I, O, U are not handled.
