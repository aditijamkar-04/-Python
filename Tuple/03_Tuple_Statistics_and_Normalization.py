
# Tuple Statistics and Normalization

# Calculate mean and standard deviation
def std(t):
    total = 0
    mean = 0
    var = 0
    sd = 0

    for i in t:
        total += i

    mean = total / len(t)

    for i in t:
        var += (i - mean) ** 2

    var /= len(t)
    sd = var ** 0.5

    return mean, sd


t = (3, 4, 5, 6, 7, 8, 9, 10)
print(std(t))

# Using NumPy
import numpy as np

a = np.array([3, 4, 5, 6, 7, 8, 9, 10])

m = np.mean(a)
print(m)

sd = np.std(a)
print(sd)

# Standardization using Z-score
print((a - m) / sd)

# Standardization of tuple values
def std(t):
    total = 0
    mean = 0
    var = 0
    sd = 0
    result = []

    if len(t) == 0:
        return ()

    for i in t:
        total += i

    mean = total / len(t)

    for i in t:
        var += (i - mean) ** 2

    var /= len(t)
    sd = var ** 0.5

    if sd == 0:
        return tuple(0 for i in t)

    for i in t:
        res = (i - mean) / sd
        result.append(res)

    return tuple(result)


t = (3, 4, 5, 6, 7, 8, 9, 10)
print(std(t))

# WAP each value in the tuple should be in the range of 0 to 1
# Normalization

def nor(t):
    if len(t) == 0:
        return ()

    min_val = min(t)
    max_val = max(t)

    normalized_list = []

    if max_val == min_val:
        return tuple(0 for x in t)

    for x in t:
        normalized_list.append((x - min_val) / (max_val - min_val))

    return tuple(normalized_list)


t = (12, 45, 23, 11, 27, 17)
print(nor(t))
