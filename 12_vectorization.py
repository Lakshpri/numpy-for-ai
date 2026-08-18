# ============================================================
# NUMPY VECTORIZATION
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS VECTORIZATION?
# ============================================================

# Vectorization means performing an operation
# on an entire array at once instead of using
# a Python loop.
#
# This makes numerical operations:
#
# - shorter
# - cleaner
# - faster
# - more suitable for large datasets


# ============================================================
# 2. NORMAL PYTHON LOOP
# ============================================================

numbers = [10, 20, 30, 40, 50]

result = []

for number in numbers:
    result.append(number * 2)

print("Using Python loop:")
print(result)


# ============================================================
# 3. NUMPY VECTORIZATION
# ============================================================

numbers = np.array([10, 20, 30, 40, 50])

result = numbers * 2

print("\nUsing NumPy:")
print(result)


# ============================================================
# 4. ADDITION
# ============================================================

numbers = np.array([10, 20, 30, 40])

result = numbers + 10

print("\nOriginal:")
print(numbers)

print("\nAfter vectorized addition:")
print(result)


# ============================================================
# 5. MULTIPLICATION
# ============================================================

prices = np.array([100, 200, 300, 400])

discounted_prices = prices * 0.90

print("\nOriginal prices:")
print(prices)

print("\nAfter 10% discount:")
print(discounted_prices)


# ============================================================
# 6. MATHEMATICAL OPERATIONS
# ============================================================

numbers = np.array([1, 4, 9, 16, 25])

result = np.sqrt(numbers)

print("\nNumbers:")
print(numbers)

print("\nSquare roots:")
print(result)


# ============================================================
# 7. VECTORIZED CONDITION
# ============================================================

marks = np.array([45, 67, 82, 39, 91, 76])

# Add 5 marks to every student.

updated_marks = marks + 5

print("\nOriginal marks:")
print(marks)

print("\nUpdated marks:")
print(updated_marks)


# ============================================================
# 8. REAL-WORLD ML EXAMPLE
# ============================================================

# Suppose we have heights of students in centimeters.

heights = np.array([150, 160, 165, 170, 175])

# Convert centimeters to meters.

heights_in_meters = heights / 100

print("\nHeight in centimeters:")
print(heights)

print("\nHeight in meters:")
print(heights_in_meters)


# ============================================================
# 9. WHY VECTORIZATION MATTERS IN AI
# ============================================================

# Machine Learning often works with thousands
# or millions of numerical values.
#
# Instead of:
#
# for value in data:
#     do something
#
# NumPy can perform the operation on the
# entire array at once.
#
# This is one reason numerical Python code
# can be much more efficient.


# ============================================================
# SUMMARY
# ============================================================

# Loop approach:
#
# for value in numbers:
#     value * 2
#
# Vectorized approach:
#
# numbers * 2
#
# NumPy lets us work with entire arrays directly.