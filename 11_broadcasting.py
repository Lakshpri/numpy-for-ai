# ============================================================
# NUMPY BROADCASTING
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS BROADCASTING?
# ============================================================

# Broadcasting allows NumPy to perform operations
# between arrays of different shapes.
#
# NumPy automatically adjusts the smaller array
# so that the operation can be performed.


# ============================================================
# 2. ARRAY + SINGLE VALUE
# ============================================================

numbers = np.array([10, 20, 30, 40])

result = numbers + 5

print("Original array:")
print(numbers)

print("\nAfter adding 5:")
print(result)

# 5 is automatically applied to every element.


# ============================================================
# 3. ARRAY + ARRAY
# ============================================================

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

result = a + b

print("\nArray A:")
print(a)

print("\nArray B:")
print(b)

print("\nA + B:")
print(result)


# ============================================================
# 4. 2D ARRAY + 1D ARRAY
# ============================================================

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

bonus = np.array([5, 5, 5])

result = marks + bonus

print("\nOriginal marks:")
print(marks)

print("\nBonus:")
print(bonus)

print("\nMarks after bonus:")
print(result)


# ============================================================
# 5. REAL-WORLD EXAMPLE
# ============================================================

# Product prices

prices = np.array([
    [100, 200, 300],
    [150, 250, 350]
])

# Add tax to every product.
# Here we add 10% tax.

tax = prices * 0.10

final_prices = prices + tax

print("\nOriginal prices:")
print(prices)

print("\nTax:")
print(tax)

print("\nFinal prices:")
print(final_prices)


# ============================================================
# 6. NORMALIZATION EXAMPLE
# ============================================================

data = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

# Subtract the minimum value.

minimum = np.min(data)

normalized = data - minimum

print("\nOriginal data:")
print(data)

print("\nMinimum:")
print(minimum)

print("\nAfter broadcasting:")
print(normalized)


# ============================================================
# WHY BROADCASTING MATTERS IN AI
# ============================================================

# Broadcasting is heavily used in:
#
# - Machine Learning
# - Neural Networks
# - Image Processing
# - Data Normalization
# - Mathematical computations
#
# It allows us to perform operations efficiently
# without manually looping through every value.


# ============================================================
# SUMMARY
# ============================================================

# Broadcasting allows NumPy to operate on arrays
# with compatible shapes.
#
# Example:
#
# [10, 20, 30] + 5
#
# becomes:
#
# [15, 25, 35]