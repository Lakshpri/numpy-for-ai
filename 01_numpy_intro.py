# ============================================================
# NUMPY INTRODUCTION
# ============================================================

# NumPy stands for Numerical Python.
#
# NumPy is a Python library mainly used for:
# 1. Numerical calculations
# 2. Working with arrays
# 3. Mathematical operations
# 4. Linear algebra
# 5. Data processing
# 6. Machine Learning and AI
#
# NumPy is much faster and more efficient than normal
# Python lists when working with large amounts of numbers.


# ============================================================
# 1. IMPORT NUMPY
# ============================================================

import numpy as np

# "np" is the standard alias used for NumPy.
# Instead of writing:
# numpy.array()
#
# We usually write:
# np.array()


# ============================================================
# 2. CREATING A NUMPY ARRAY
# ============================================================

marks = np.array([85, 90, 78, 92, 88])

print("Student marks:")
print(marks)


# ============================================================
# 3. PYTHON LIST VS NUMPY ARRAY
# ============================================================

python_list = [10, 20, 30, 40]

numpy_array = np.array([10, 20, 30, 40])

print("\nPython List:")
print(python_list)

print("\nNumPy Array:")
print(numpy_array)


# ============================================================
# 4. NUMPY ARRAY OPERATIONS
# ============================================================

numbers = np.array([10, 20, 30, 40])

# Add 5 to every element
result = numbers + 5

print("\nOriginal array:")
print(numbers)

print("\nAfter adding 5:")
print(result)


# ============================================================
# 5. REAL-WORLD EXAMPLE
# ============================================================

# Suppose we have the marks of 5 students.

marks = np.array([75, 82, 90, 68, 95])

# Calculate the average marks
average = np.mean(marks)

print("\nStudent Marks:")
print(marks)

print("Average Marks:", average)


# ============================================================
# 6. WHY NUMPY IS IMPORTANT FOR AI
# ============================================================

# Machine Learning works heavily with numerical data.
#
# Example:
#
# Student data
#      ↓
# NumPy Arrays
#      ↓
# Mathematical Operations
#      ↓
# Machine Learning Model
#
# Images, datasets, vectors and matrices are all
# represented using numerical structures.


# ============================================================
# SUMMARY
# ============================================================

# NumPy:
#
# - Numerical Python
# - Used for numerical computing
# - Provides powerful arrays
# - Faster numerical operations
# - Important for Machine Learning
# - Important for Data Science
# - Important for AI