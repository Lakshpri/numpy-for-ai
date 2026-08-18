# ============================================================
# NUMPY MATRICES
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS A MATRIX?
# ============================================================

# A matrix is a rectangular arrangement of numbers
# organized into rows and columns.
#
# Example:
#
# [1 2 3]
# [4 5 6]
#
# This matrix has:
#
# 2 rows
# 3 columns


# ============================================================
# 2. CREATE A MATRIX
# ============================================================

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("Matrix:")
print(matrix)


# ============================================================
# 3. MATRIX SHAPE
# ============================================================

print("\nShape:")
print(matrix.shape)


# ============================================================
# 4. NUMBER OF ROWS AND COLUMNS
# ============================================================

rows, columns = matrix.shape

print("\nRows:")
print(rows)

print("\nColumns:")
print(columns)


# ============================================================
# 5. MATRIX INDEXING
# ============================================================

print("\nFirst row:")
print(matrix[0])

print("\nSecond row:")
print(matrix[1])

print("\nFirst element:")
print(matrix[0, 0])

print("\nElement at row 2, column 3:")
print(matrix[1, 2])


# ============================================================
# 6. MODIFY MATRIX
# ============================================================

matrix[0, 0] = 100

print("\nAfter modification:")
print(matrix)


# ============================================================
# 7. MATRIX ADDITION
# ============================================================

a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6],
    [7, 8]
])

result = a + b

print("\nMatrix A:")
print(a)

print("\nMatrix B:")
print(b)

print("\nA + B:")
print(result)


# ============================================================
# 8. MATRIX SUBTRACTION
# ============================================================

result = a - b

print("\nA - B:")
print(result)


# ============================================================
# 9. SCALAR MULTIPLICATION
# ============================================================

result = a * 3

print("\nA multiplied by 3:")
print(result)


# ============================================================
# 10. TRANSPOSE
# ============================================================

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("\nOriginal matrix:")
print(matrix)

print("\nTranspose:")
print(matrix.T)


# ============================================================
# 11. REAL-WORLD EXAMPLE
# ============================================================

# Student dataset:
#
#             Math Science English
# Student 1    80    85      90
# Student 2    70    75      80
# Student 3    90    95      88

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

print("\nStudent dataset:")
print(marks)

print("\nDataset shape:")
print(marks.shape)


# ============================================================
# 12. AI CONNECTION
# ============================================================

# Matrices are everywhere in AI.
#
# Examples:
#
# Images → matrices of pixel values
# Datasets → matrices
# Neural network weights → matrices
# Transformations → matrices
#
# A grayscale image can be represented as:
#
# [ 0  50 100 ]
# [20  80 150 ]
# [30 120 255 ]


# ============================================================
# SUMMARY
# ============================================================

# Matrix:
# A 2D arrangement of numbers.
#
# Important:
#
# shape
# indexing
# addition
# subtraction
# scalar multiplication
# transpose