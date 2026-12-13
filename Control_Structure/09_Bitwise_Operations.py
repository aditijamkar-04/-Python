
# 1. Right Shift Operator

number = int(input("Enter number (1 or 2): "))
print("After Right Shift:", number >> 1)


# 2. Left Shift Operator

number = int(input("Enter number (1 or 2): "))
print("After Left Shift:", number << 1)


# 3. Swap Two Numbers Using Bitwise XOR

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before Swapping: a =", a, "b =", b)

a = a ^ b
b = a ^ b
a = a ^ b

print("After Swapping: a =", a, "b =", b)


# 4. Check Whether the Kth Bit from Right is Set

number = int(input("Enter a number: "))
k = int(input("Enter k value (starting from 0): "))

if (number >> k) & 1 == 1:
    print("Kth Bit is Set")
else:
    print("Kth Bit is Not Set")


# 5. Check Whether the Kth Bit from Left is Set

number = int(input("Enter a number: "))
k = int(input("Enter k value (starting from 1): "))

total_bits = number.bit_length()

if 1 <= k <= total_bits:
    if (number >> (total_bits - k)) & 1:
        print("Kth Bit from Left is Set")
    else:
        print("Kth Bit from Left is Not Set")
else:
    print("Invalid K Value")


# 6. Toggle the Kth Bit

a = int(input("Enter a number: "))
k = int(input("Enter k value (starting from 0): "))

a ^= (1 << k)

print("After Toggling:", a)


# 7. Toggle the Kth Bit Using Fixed Values

a = 7
k = 2

a ^= (1 << k)

print("After Toggling:", a)


# 8. Find the Negative of a Number Using Bitwise Complement

a = int(input("Enter a number: "))

a = ~a + 1

print("Negative Number:", a)


# 9. Find the Negative of a Number Without Bitwise Operator

a = int(input("Enter a number: "))

a = -a

print("Negative Number:", a)


# 10. Clear the Kth Bit

a = int(input("Enter a number: "))
k = int(input("Enter k value (starting from 0): "))

a &= ~(1 << k)

print("After Clearing Kth Bit:", a)
