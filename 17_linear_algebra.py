# ============================================================
# NUMPY BASIC LINEAR ALGEBRA
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS LINEAR ALGEBRA?
# ============================================================

# Linear algebra deals with:
#
# - Vectors
# - Matrices
# - Equations
# - Transformations
#
# It is extremely important in:
#
# - Machine Learning
# - Deep Learning
# - Computer Vision
# - Natural Language Processing
# - Generative AI


# ============================================================
# 2. MATRIX
# ============================================================

matrix = np.array([
    [1, 2],
    [3, 4]
])

print("Matrix:")
print(matrix)


# ============================================================
# 3. TRANSPOSE
# ============================================================

print("\nTranspose:")
print(matrix.T)


# ============================================================
# 4. DETERMINANT
# ============================================================

# Determinant is a mathematical value
# calculated from a square matrix.

determinant = np.linalg.det(matrix)

print("\nDeterminant:")
print(determinant)


# ============================================================
# 5. MATRIX INVERSE
# ============================================================

inverse = np.linalg.inv(matrix)

print("\nInverse:")
print(inverse)


# ============================================================
# 6. MATRIX MULTIPLICATION
# ============================================================

a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6],
    [7, 8]
])

result = np.matmul(a, b)

print("\nMatrix A:")
print(a)

print("\nMatrix B:")
print(b)

print("\nMatrix multiplication:")
print(result)


# ============================================================
# 7. @ OPERATOR
# ============================================================

result = a @ b

print("\nMatrix multiplication using @:")
print(result)


# ============================================================
# 8. SOLVING LINEAR EQUATIONS
# ============================================================

# Example:
#
# 2x + y = 5
# x + 3y = 6
#
# We can represent this using matrices.

A = np.array([
    [2, 1],
    [1, 3]
])

B = np.array([5, 6])

solution = np.linalg.solve(A, B)

print("\nSolution:")
print(solution)

print("\nx =", solution[0])
print("y =", solution[1])


# ============================================================
# 9. VECTOR MAGNITUDE
# ============================================================

vector = np.array([3, 4])

magnitude = np.linalg.norm(vector)

print("\nVector:")
print(vector)

print("\nMagnitude:")
print(magnitude)


# ============================================================
# 10. AI CONNECTION
# ============================================================

# Linear algebra is one of the mathematical
# foundations of Machine Learning.
#
# Machine Learning uses:
#
# Vectors
#     ↓
# Matrices
#     ↓
# Matrix multiplication
#     ↓
# Weights
#     ↓
# Predictions
#
# Neural networks perform huge numbers of
# matrix and vector operations.


# ============================================================
# 11. SIMPLE NEURAL NETWORK IDEA
# ============================================================

inputs = np.array([2, 3])

weights = np.array([0.5, 0.8])

bias = 1

output = np.dot(inputs, weights) + bias

print("\nInputs:")
print(inputs)

print("\nWeights:")
print(weights)

print("\nBias:")
print(bias)

print("\nNeuron output:")
print(output)


# ============================================================
# SUMMARY
# ============================================================

# Important NumPy linear algebra functions:
#
# np.linalg.det()
# np.linalg.inv()
# np.linalg.solve()
# np.linalg.norm()
# np.matmul()
# np.dot()
#
# These operations form the mathematical foundation
# for many Machine Learning algorithms.