
# Conditional Statements, Arithmetic Operators and Loops


# 1. If-Elif-Else: Weird or Not Weird

if __name__ == "__main__":

    n = int(input("Enter a number: ").strip())

    if n % 2 != 0:
        print("Weird")

    elif n % 2 == 0 and 2 <= n <= 5:
        print("Not Weird")

    elif n % 2 == 0 and 6 <= n <= 20:
        print("Weird")

    else:
        print("Not Weird")


# 2. Arithmetic Operators

if __name__ == "__main__":

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a + b)
    print(a - b)
    print(a * b)


# 3. Division Operators

if __name__ == "__main__":

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    # Floor Division
    print(a // b)

    # Normal Division
    print(a / b)


# 4. Loops: Print Squares from 0 to n-1

if __name__ == "__main__":

    n = int(input("Enter a number: "))

    for i in range(n):
        print(i ** 2)
