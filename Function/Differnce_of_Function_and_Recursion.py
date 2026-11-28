# Finction for Factorial

def iterative_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(iterative_factorial(4))  # Output: 24


# Recursion for Factorial

def recursive_factorial(n):
    # 1. Base Case: stops the function from spinning forever
    if n == 1:
        return 1
    # 2. Recursive Case: the function calls itself
    else:
        return n * recursive_factorial(n - 1)

print(recursive_factorial(4))  # Output: 24
