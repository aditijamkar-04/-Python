
# Converted from Jupyter Notebook; cell order is preserved.
# Source notebook: 13.Inbiuild data structure in python and in List.ipynb


# 1. Nested Lists

# A nested list is a list that contains another list as an element.
# Nested lists are useful for representing matrices and tabular data.

lst = [1, 2, 3, 4, [5, 6, 7, 8]]

print("Nested list:", lst)


# 2. Accessing Elements from a Nested List

# Use multiple indices to access elements inside nested lists.
# First index accesses the inner list.
# Second index accesses an element inside that inner list.

print("Inner list:", lst[4])
print("Element from inner list:", lst[4][2])


# 3. Traversing a Matrix

# A matrix is a two-dimensional collection of elements.
# A nested list can represent a matrix.
#
# Outer loop traverses rows.
# Inner loop traverses elements in each row.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:

    print("Row:", row)

    for element in row:
        print(element)


# 4. Searching an Element in a Matrix

# searching() - Checks whether a given element exists
# in the matrix.
# Returns True if found, otherwise False.


def searching(matrix, element):

    for row in matrix:

        for value in row:

            if value == element:
                return True

    return False


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Element found:", searching(matrix, 5))
print("Element found:", searching(matrix, 15))


# 5. Finding the Sum of All Matrix Elements

# Approach:
# Traverse every row and every element.
# Add each element to the total.


def sum_matrix(matrix):

    total = 0

    for row in matrix:

        for element in row:
            total += element

    return total


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Sum of matrix elements:", sum_matrix(matrix))


# 6. Finding the Trace of a Matrix

# Trace of a square matrix is the sum of its principal diagonal.
# Principal diagonal elements have equal row and column indices.
#
# Example:
# 1  2  3
# 4  5  6
# 7  8  9
#
# Trace = 1 + 5 + 9 = 15


def trace_matrix(matrix):

    n = len(matrix)

    if n == 0:
        raise ValueError("Matrix cannot be empty")

    if any(len(row) != n for row in matrix):
        raise ValueError("Trace requires a square matrix")

    total = 0

    for i in range(n):
        total += matrix[i][i]

    return total


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Trace of matrix:", trace_matrix(matrix))


# 7. Checking Whether a Matrix Is a Square Matrix

# A square matrix has an equal number of rows and columns.
# Example: 2 x 2, 3 x 3, 4 x 4.


def is_square(matrix):

    rows = len(matrix)

    if rows == 0:
        return False

    for row in matrix:

        if len(row) != rows:
            return False

    return True


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Is square matrix:", is_square(matrix))


# 8. Checking Whether a Matrix Is a Scalar Matrix

# A scalar matrix is a square diagonal matrix in which:
# 1. All diagonal elements are equal.
# 2. All non-diagonal elements are zero.
#
# Example:
# 5  0  0
# 0  5  0
# 0  0  5


def is_scalar(matrix):

    if not is_square(matrix):
        return False

    n = len(matrix)

    diagonal_value = matrix[0][0]

    for i in range(n):

        for j in range(n):

            if i == j:

                if matrix[i][j] != diagonal_value:
                    return False

            else:

                if matrix[i][j] != 0:
                    return False

    return True


# Test Case
matrix = [
    [5, 0, 0],
    [0, 5, 0],
    [0, 0, 5]
]

print("Is scalar matrix:", is_scalar(matrix))


# 9. Checking Whether a Matrix Is an Upper Triangular Matrix

# An upper triangular matrix is a square matrix in which
# all elements below the principal diagonal are zero.
#
# Example:
# 1  2  3
# 0  4  5
# 0  0  6


def upper_triangular(matrix):

    if not is_square(matrix):
        return False

    n = len(matrix)

    for i in range(n):

        for j in range(i):

            if matrix[i][j] != 0:
                return False

    return True


# Test Case
matrix = [
    [1, 2, 3],
    [0, 4, 5],
    [0, 0, 6]
]

print("Is upper triangular:", upper_triangular(matrix))


# 10. Checking Whether a Matrix Is a Lower Triangular Matrix

# A lower triangular matrix is a square matrix in which
# all elements above the principal diagonal are zero.
#
# Example:
# 1  0  0
# 2  3  0
# 4  5  6


def lower_triangular(matrix):

    if not is_square(matrix):
        return False

    n = len(matrix)

    for i in range(n):

        for j in range(i + 1, n):

            if matrix[i][j] != 0:
                return False

    return True


# Test Case
matrix = [
    [1, 0, 0],
    [2, 3, 0],
    [4, 5, 6]
]

print("Is lower triangular:", lower_triangular(matrix))


# 11. Adding Two Matrices

# Matrix addition:
# Corresponding elements of two matrices are added.
#
# Both matrices must have the same number of rows
# and the same number of columns.


def matrix_addition(m1, m2):

    if len(m1) != len(m2):
        raise ValueError("Matrices must have the same dimensions")

    result = []

    for i in range(len(m1)):

        if len(m1[i]) != len(m2[i]):
            raise ValueError("Matrices must have the same dimensions")

        row = []

        for j in range(len(m1[i])):

            row.append(m1[i][j] + m2[i][j])

        result.append(row)

    return result


# Test Case
m1 = [
    [1, 2],
    [3, 4]
]

m2 = [
    [5, 6],
    [7, 8]
]

result = matrix_addition(m1, m2)

print("Matrix addition result:")

for row in result:
    print(row)


# 12. Transposing a Square Matrix

# Transpose:
# Converts rows into columns and columns into rows.
#
# In this implementation, the original square matrix
# is modified in place.
#
# Elements above the principal diagonal are swapped
# with their corresponding elements below the diagonal.


def transpose_matrix(matrix):

    if not is_square(matrix):
        raise ValueError("Transpose function requires a square matrix")

    n = len(matrix)

    for i in range(n):

        for j in range(i + 1, n):

            matrix[i][j], matrix[j][i] = (
                matrix[j][i],
                matrix[i][j]
            )

    return matrix


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = transpose_matrix(matrix)

print("Transposed matrix:")

for row in result:
    print(row)


# 13. Finding the Sum of Each Row

# Approach:
# Traverse each row separately.
# Calculate the sum of all elements in that row.


def sum_of_each_row(matrix):

    result = []

    for row in matrix:

        total = 0

        for element in row:
            total += element

        result.append(total)

    return result


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Sum of each row:", sum_of_each_row(matrix))


# 14. Finding the Sum of Each Column

# Approach:
# Traverse each column.
# Calculate the sum of elements present in that column.
#
# This implementation also supports rectangular matrices.


def sum_of_each_col(matrix):

    if len(matrix) == 0:
        return []

    columns = len(matrix[0])

    if any(len(row) != columns for row in matrix):
        raise ValueError("Matrix rows must have equal lengths")

    result = []

    for j in range(columns):

        total = 0

        for i in range(len(matrix)):
            total += matrix[i][j]

        result.append(total)

    return result


# Test Case
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Sum of each column:", sum_of_each_col(matrix))


# 15. Matrix Elements in C Order

# Original notebook contains only a heading for printing
# matrix elements in C order, without an implementation.
# Therefore, no code is added for this topic.
