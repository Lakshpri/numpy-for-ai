# ============================================================
# NUMPY DOT PRODUCT
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS DOT PRODUCT?
# ============================================================

# Dot product combines two vectors
# by multiplying corresponding values
# and then adding the results.
#
# Example:
#
# A = [1, 2, 3]
# B = [4, 5, 6]
#
# Dot product:
#
# (1 × 4) + (2 × 5) + (3 × 6)
#
# = 4 + 10 + 18
#
# = 32


# ============================================================
# 2. SIMPLE DOT PRODUCT
# ============================================================

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result = np.dot(a, b)

print("Vector A:")
print(a)

print("\nVector B:")
print(b)

print("\nDot product:")
print(result)


# ============================================================
# 3. USING @ OPERATOR
# ============================================================

result = a @ b

print("\nDot product using @:")
print(result)


# ============================================================
# 4. MANUAL CALCULATION
# ============================================================

a = np.array([2, 3, 4])
b = np.array([5, 6, 7])

result = (2 * 5) + (3 * 6) + (4 * 7)

print("\nManual dot product:")
print(result)

print("\nNumPy dot product:")
print(np.dot(a, b))


# ============================================================
# 5. REAL-WORLD EXAMPLE
# ============================================================

# Student features:
#
# Maths = 80
# Science = 90
# English = 70

student = np.array([80, 90, 70])

# Importance/weights of each subject

weights = np.array([0.3, 0.4, 0.3])

score = np.dot(student, weights)

print("\nStudent marks:")
print(student)

print("\nSubject weights:")
print(weights)

print("\nWeighted score:")
print(score)


# ============================================================
# 6. AI / MACHINE LEARNING CONNECTION
# ============================================================

# Dot product is extremely important in Machine Learning.
#
# A simple ML calculation can look like:
#
# prediction = input_features · weights
#
# For example:
#
# input:
# [x1, x2, x3]
#
# weights:
# [w1, w2, w3]
#
# Calculation:
#
# x1*w1 + x2*w2 + x3*w3
#
# This idea is fundamental to:
#
# - Linear Regression
# - Neural Networks
# - Deep Learning
# - Embeddings
# - Similarity calculations


# ============================================================
# 7. VECTOR SIMILARITY IDEA
# ============================================================

vector_a = np.array([1, 2, 3])
vector_b = np.array([1, 2, 3])

similarity = np.dot(vector_a, vector_b)

print("\nVector similarity score:")
print(similarity)


# ============================================================
# SUMMARY
# ============================================================

# Dot product:
#
# np.dot(a, b)
#
# or
#
# a @ b
#
# It is one of the most important mathematical
# operations used in Machine Learning.