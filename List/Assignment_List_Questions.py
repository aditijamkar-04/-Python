

# Q1.Write a  Python program to check if each number is prime in a given list of
# numbers. Return True if all numbers are prime otherwise False.
# Sample Data:      
# ([0, 3, 4, 7, 9]) -&gt; False     
# ([3, 5, 7, 13]) -&gt; True     
# ([1, 5, 3]) -&gt; False

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def all_prime(lst):
    for n in lst:
        if not is_prime(n):
            return False
    return True


print(all_prime([0, 3, 4, 7, 9]))
print(all_prime([3, 5, 7, 13]))
print(all_prime([1, 5, 3]))


def is_prime(n, i=2):
    if n < 2:
        return False
    if i * i > n:
        return True
    if n % i == 0:
        return False
    return is_prime(n, i + 1)


def all_prime(lst, index=0):
    if index == len(lst):
        return True

    if not is_prime(lst[index]):
        return False

    return all_prime(lst, index + 1)


print(all_prime([0, 3, 4, 7, 9]))
print(all_prime([3, 5, 7, 13]))
print(all_prime([1, 5, 3]))


# Q2. Write a  Python program to generate all permutations of a list in Python.     
# In mathematics, the notion of permutation relates to the act of arranging all
# the members of a set into some sequence or order, or if the set is already
# ordered, rearranging (reordering) its elements, a process called permuting.
# These differ from combinations, which are selections of some members of a
# set where order is disregarded.

def permutations(lst):
    result = [[]]

    for item in lst:
        new_result = []

        for p in result:
            for i in range(len(p) + 1):
                new_result.append(p[:i] + [item] + p[i:])

        result = new_result

    return result


print(permutations([1, 2, 3]))


def permutations(lst):
    if len(lst) == 0:
        return [[]]

    result = []

    for i in range(len(lst)):
        remaining = lst[:i] + lst[i + 1:]

        for p in permutations(remaining):
            result.append([lst[i]] + p)

    return result


print(permutations([1, 2, 3]))


# Q3. Write a Python program that uses the Sieve of Eratosthenes method to
# compute prime numbers up to a specified number.

def sieve(n):
    prime = [True] * (n + 1)

    prime[0] = False
    prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if prime[i]:
            for j in range(i * i, n + 1, i):
                prime[j] = False

    result = []

    for i in range(n + 1):
        if prime[i]:
            result.append(i)

    return result


print(sieve(30))


def mark(prime, i, j, n):
    if j > n:
        return

    prime[j] = False
    mark(prime, i, j + i, n)


def sieve_rec(prime, i, n):
    if i * i > n:
        return

    if prime[i]:
        mark(prime, i, i * i, n)

    sieve_rec(prime, i + 1, n)


def sieve(n):
    prime = [True] * (n + 1)

    prime[0] = False
    prime[1] = False

    sieve_rec(prime, 2, n)

    result = []

    for i in range(n + 1):
        if prime[i]:
            result.append(i)

    return result


print(sieve(30))


# Q4. Write a Python program to change the position of every n-th value to the
# (n+1)th in a list.         
# Sample list: [0,1,2,3,4,5]     
# Expected Output: [1, 0, 3, 2, 5, 4] would be truncated to -2.

def swap_pairs(lst):
    for i in range(0, len(lst) - 1, 2):
        lst[i], lst[i + 1] = lst[i + 1], lst[i]

    return lst


print(swap_pairs([0, 1, 2, 3, 4, 5]))


def swap_pairs(lst, i=0):
    if i >= len(lst) - 1:
        return lst

    lst[i], lst[i + 1] = lst[i + 1], lst[i]

    return swap_pairs(lst, i + 2)


print(swap_pairs([0, 1, 2, 3, 4, 5]))


# Q5. Write a Python program to compute the product of the odd digits in a
# given number, or 0 if there aren&#39;t any.     
# Input: 123456789      
# Output:    
# 945        
# Input: 2468     
# Output:     
# 0     
# Input: 13579     
# Output:    
# 945

def odd_product(n):
    product = 1
    found = False

    for digit in str(n):
        digit = int(digit)

        if digit % 2 != 0:
            product *= digit
            found = True

    if found:
        return product

    return 0


print(odd_product(123456789))
print(odd_product(2468))
print(odd_product(13579))


def odd_product(n):
    if n == 0:
        return 1

    digit = n % 10
    result = odd_product(n // 10)

    if digit % 2 != 0:
        return digit * result

    return result


def product(n):
    result = odd_product(n)

    if result == 1:
        return 0

    return result


print(product(123456789))
print(product(2468))
print(product(13579))


# Q6. Write a Python program to find the largest integer divisor of a number n
# that is less than n.       
# Input: 18     
# Output:    
# 9    
# Input: 100    
# Output:    
# 50     
# Input: 102     
# Output:     
# 51     
# Input: 500     
# Output:     
# 250       
# Input: 1000     
# Output:     
# 500      
# Input: 6500      
# Output:     
# 3250

def largest_divisor(n):
    for i in range(n // 2, 0, -1):
        if n % i == 0:
            return i


print(largest_divisor(18))
print(largest_divisor(100))
print(largest_divisor(102))
print(largest_divisor(500))
print(largest_divisor(1000))
print(largest_divisor(6500))


def largest_divisor(n, i=None):
    if i is None:
        i = n // 2

    if n % i == 0:
        return i

    return largest_divisor(n, i - 1)


print(largest_divisor(18))
print(largest_divisor(100))
print(largest_divisor(102))
print(largest_divisor(500))
print(largest_divisor(1000))
print(largest_divisor(6500))


# Q7. Write a Python program to sort the numbers in a given list by the sum of
# their digits.        
# Input: [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]       
# Output:      
# [10, 11, 20, 12, 13, 14, 15, 16, 17, 18, 19]      
# Input: [23, 2, 9, 34, 8, 9, 10, 74]       
# Output:     
# [10, 2, 23, 34, 8, 9, 9, 74]

def digit_sum(n):
    total = 0

    while n > 0:
        total += n % 10
        n //= 10

    return total


def sort_by_digit_sum(lst):
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if digit_sum(lst[i]) > digit_sum(lst[j]):
                lst[i], lst[j] = lst[j], lst[i]

    return lst


print(sort_by_digit_sum([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]))
print(sort_by_digit_sum([23, 2, 9, 34, 8, 9, 10, 74]))


def digit_sum(n):
    if n == 0:
        return 0

    return n % 10 + digit_sum(n // 10)


def sort_by_digit_sum(lst, n=None):
    if n is None:
        n = len(lst)

    if n <= 1:
        return lst

    for i in range(n - 1):
        if digit_sum(lst[i]) > digit_sum(lst[i + 1]):
            lst[i], lst[i + 1] = lst[i + 1], lst[i]

    return sort_by_digit_sum(lst, n - 1)


print(sort_by_digit_sum([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]))
print(sort_by_digit_sum([23, 2, 9, 34, 8, 9, 10, 74]))


# Q8. Write a Python program to determine which triples sum to zero from a
# given list of lists.       
# Input: [[1343532, -2920635, 332], [-27, 18, 9], [4, 0, -4], [2, 2, 2], [-20, 16, 4]]      
# Output:      
# [False, True, True, False, True]     
# Input: [[1, 2, -3], [-4, 0, 4], [0, 1, -5], [1, 1, 1], [-2, 4, -1]]      
# Output:     
# [True, True, False, False, False]

def triples_sum_zero(lst):
    result = []

    for triple in lst:
        if triple[0] + triple[1] + triple[2] == 0:
            result.append(True)
        else:
            result.append(False)

    return result


print(triples_sum_zero([
    [1343532, -2920635, 332],
    [-27, 18, 9],
    [4, 0, -4],
    [2, 2, 2],
    [-20, 16, 4]
]))

print(triples_sum_zero([
    [1, 2, -3],
    [-4, 0, 4],
    [0, 1, -5],
    [1, 1, 1],
    [-2, 4, -1]
]))


def triples_sum_zero(lst, index=0):
    if index == len(lst):
        return []

    triple = lst[index]

    if triple[0] + triple[1] + triple[2] == 0:
        value = True
    else:
        value = False

    return [value] + triples_sum_zero(lst, index + 1)


print(triples_sum_zero([
    [1343532, -2920635, 332],
    [-27, 18, 9],
    [4, 0, -4],
    [2, 2, 2],
    [-20, 16, 4]
]))


# Q9. Write a Python program to sort numbers based on strings.    
# Input: six one four one two three     
# Output:     
# one two three four six    
# Input: six one four three two nine eight     
# Output:    
# one two three four six eight nine     
# Input: nine eight seven six five four three two one     
# Output:    
# one two three four five six seven eight nine

def sort_words(s):
    words = s.split()

    numbers = {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9
    }

    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if numbers[words[i]] > numbers[words[j]]:
                words[i], words[j] = words[j], words[i]

    return " ".join(words)


print(sort_words("six one four one two three"))
print(sort_words("six one four three two nine eight"))
print(sort_words("nine eight seven six five four three two one"))


def sort_words(s):
    words = s.split()

    numbers = {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9
    }

    def sort_recursive(words, n):
        if n <= 1:
            return words

        for i in range(n - 1):
            if numbers[words[i]] > numbers[words[i + 1]]:
                words[i], words[i + 1] = words[i + 1], words[i]

        return sort_recursive(words, n - 1)

    return " ".join(sort_recursive(words, len(words)))


print(sort_words("six one four one two three"))
print(sort_words("six one four three two nine eight"))


# Q10. Write a Python program to find all even palindromes up to n.     
# Output:     
# Even palindromes up to 50 -     
# [0, 2, 4, 6, 8, 22, 44]      
# Even palindromes up to 100 -     
# [0, 2, 4, 6, 8, 22, 44, 66, 88]    
# Even palindromes up to 500 -     
# [0, 2, 4, 6, 8, 22, 44, 66, 88, 202, 212, 222, 232, 242, 252, 262, 272, 282, 292,
# 404, 414, 424, 434, 444, 454, 464, 474, 484, 494]      
# Even palindromes up to 2000 -      
# [0, 2, 4, 6, 8, 22, 44, 66, 88, 202, 212, 222, 232, 242, 252, 262, 272, 282, 292,
# 404, 414, 424, 434, 444, 454, 464, 474, 484, 494, 606, 616, 626, 636, 646,
# 656, 666, 676, 686, 696, 808, 818, 828, 838, 848, 858, 868, 878, 888, 898]

def even_palindromes(n):
    result = []

    for i in range(n + 1):
        if i % 2 == 0 and str(i) == str(i)[::-1]:
            result.append(i)

    return result


print(even_palindromes(50))
print(even_palindromes(100))
print(even_palindromes(500))
print(even_palindromes(2000))


def is_palindrome(n):
    s = str(n)

    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_palindrome(s[1:-1])


def even_palindromes(n, i=0):
    if i > n:
        return []

    if i % 2 == 0 and is_palindrome(i):
        return [i] + even_palindromes(n, i + 1)

    return even_palindromes(n, i + 1)


print(even_palindromes(50))
print(even_palindromes(100))
print(even_palindromes(500))
print(even_palindromes(2000))


# Q11. Write a Python program to find a list of all numbers that are adjacent to a
# prime number in the list, sorted without duplicates.     
# Input:                 
# [2, 17, 16, 0, 6, 4, 5]   
# Output:       
# [2, 4, 16, 17]   
# Input:     
# [1, 2, 19, 16, 6, 4, 10]    
# Output:       
# [1, 2, 16, 19]    
# Input:    
# [1, 2, 3, 5, 1, 16, 7, 11, 4]   
# Output:  
# [1, 2, 3, 4, 5, 7, 11, 16]

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def adjacent_to_prime(lst):
    result = set()

    for i in range(len(lst)):
        if is_prime(lst[i]):

            if i > 0:
                result.add(lst[i - 1])

            if i < len(lst) - 1:
                result.add(lst[i + 1])

    return sorted(result)


print(adjacent_to_prime([2, 17, 16, 0, 6, 4, 5]))
print(adjacent_to_prime([1, 2, 19, 16, 6, 4, 10]))
print(adjacent_to_prime([1, 2, 3, 5, 1, 16, 7, 11, 4]))


def is_prime(n, i=2):
    if n < 2:
        return False

    if i * i > n:
        return True

    if n % i == 0:
        return False

    return is_prime(n, i + 1)


def adjacent_to_prime(lst, i=0, result=None):
    if result is None:
        result = set()

    if i == len(lst):
        return sorted(result)

    if is_prime(lst[i]):

        if i > 0:
            result.add(lst[i - 1])

        if i < len(lst) - 1:
            result.add(lst[i + 1])

    return adjacent_to_prime(lst, i + 1, result)


print(adjacent_to_prime([2, 17, 16, 0, 6, 4, 5]))
print(adjacent_to_prime([1, 2, 19, 16, 6, 4, 10]))
print(adjacent_to_prime([1, 2, 3, 5, 1, 16, 7, 11, 4]))


# Q12. Write a Python program to sort a list of elements using Gnome sort.       
# Gnome sort is a sorting algorithm originally proposed by Dr. Hamid Sarbazi-
# Azad (Professor of Computer Engineering at Sharif University of Technology)
# in 2000 and called &quot;stupid sort&quot; (not to be confused with bogosort), and then later on described by Dick Grune and named &quot;gnome sort&quot;. The algorithm
# always finds the first place where two adjacent elements are in the wrong
# order, and swaps them. It takes advantage of the fact that performing a swap
# can introduce a new out-of-order adjacent pair only next to the two swapped
# elements.

def gnome_sort(lst):
    i = 0

    while i < len(lst):
        if i == 0 or lst[i] >= lst[i - 1]:
            i += 1
        else:
            lst[i], lst[i - 1] = lst[i - 1], lst[i]
            i -= 1

    return lst


print(gnome_sort([34, 2, 10, 1, 7, 5]))


def gnome_sort(lst, i=0):
    if i >= len(lst):
        return lst

    if i == 0 or lst[i] >= lst[i - 1]:
        return gnome_sort(lst, i + 1)

    lst[i], lst[i - 1] = lst[i - 1], lst[i]

    return gnome_sort(lst, i - 1)


print(gnome_sort([34, 2, 10, 1, 7, 5]))
