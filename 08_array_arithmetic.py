# ============================================================
# NUMPY ARRAY ARITHMETIC
# ============================================================

import numpy as np


# ============================================================
# 1. ADDITION
# ============================================================

numbers = np.array([10, 20, 30, 40])

result = numbers + 5

print("Original array:")
print(numbers)

print("\nAfter adding 5:")
print(result)


# ============================================================
# 2. SUBTRACTION
# ============================================================

result = numbers - 5

print("\nAfter subtracting 5:")
print(result)


# ============================================================
# 3. MULTIPLICATION
# ============================================================

result = numbers * 2

print("\nAfter multiplying by 2:")
print(result)


# ============================================================
# 4. DIVISION
# ============================================================

result = numbers / 2

print("\nAfter dividing by 2:")
print(result)


# ============================================================
# 5. POWER
# ============================================================

result = numbers ** 2

print("\nSquare of each element:")
print(result)


# ============================================================
# 6. TWO ARRAYS
# ============================================================

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print("\nArray A:")
print(a)

print("\nArray B:")
print(b)

print("\nA + B:")
print(a + b)

print("\nA - B:")
print(a - b)

print("\nA * B:")
print(a * b)

print("\nA / B:")
print(a / b)


# ============================================================
# 7. REAL-WORLD EXAMPLE
# ============================================================

# Product prices

prices = np.array([100, 200, 300, 400])

# Increase all prices by 10%

new_prices = prices * 1.10

print("\nOriginal prices:")
print(prices)

print("\nPrices after 10% increase:")
print(new_prices)


# ============================================================
# 8. STUDENT MARKS
# ============================================================

marks = np.array([70, 80, 90, 85])

# Add 5 bonus marks

updated_marks = marks + 5

print("\nOriginal marks:")
print(marks)

print("\nMarks after bonus:")
print(updated_marks)


# ============================================================
# SUMMARY
# ============================================================

# NumPy allows element-wise operations:
#
# +
# -
# *
# /
# **
#
# This is one of the reasons NumPy is extremely useful
# for numerical computing and Machine Learning.