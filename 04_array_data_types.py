# ============================================================
# NUMPY ARRAY DATA TYPES
# ============================================================

import numpy as np


# ============================================================
# 1. INTEGER ARRAY
# ============================================================

numbers = np.array([10, 20, 30, 40])

print("Integer array:")
print(numbers)

print("Data type:")
print(numbers.dtype)


# ============================================================
# 2. FLOAT ARRAY
# ============================================================

prices = np.array([99.5, 120.75, 250.25])

print("\nFloat array:")
print(prices)

print("Data type:")
print(prices.dtype)


# ============================================================
# 3. BOOLEAN ARRAY
# ============================================================

values = np.array([True, False, True, True])

print("\nBoolean array:")
print(values)

print("Data type:")
print(values.dtype)


# ============================================================
# 4. STRING ARRAY
# ============================================================

names = np.array(["Alice", "Bob", "Charlie"])

print("\nString array:")
print(names)

print("Data type:")
print(names.dtype)


# ============================================================
# 5. SPECIFY DATA TYPE
# ============================================================

numbers = np.array([10, 20, 30, 40], dtype=float)

print("\nInteger values converted to float:")
print(numbers)

print("Data type:")
print(numbers.dtype)


# ============================================================
# 6. astype()
# ============================================================

numbers = np.array([10, 20, 30, 40])

float_numbers = numbers.astype(float)

print("\nOriginal array:")
print(numbers)

print("Original type:")
print(numbers.dtype)

print("\nConverted array:")
print(float_numbers)

print("Converted type:")
print(float_numbers.dtype)


# ============================================================
# 7. FLOAT TO INTEGER
# ============================================================

prices = np.array([10.5, 20.8, 30.9])

integers = prices.astype(int)

print("\nOriginal prices:")
print(prices)

print("Converted to integers:")
print(integers)


# ============================================================
# 8. REAL-WORLD EXAMPLE
# ============================================================

# Suppose a dataset contains student marks as floats.

marks = np.array([85.5, 90.8, 76.4, 92.9])

print("\nOriginal marks:")
print(marks)

print("Original type:")
print(marks.dtype)

# Convert marks to integers

marks = marks.astype(int)

print("\nConverted marks:")
print(marks)

print("New type:")
print(marks.dtype)


# ============================================================
# SUMMARY
# ============================================================

# Common NumPy data types:
#
# int
# float
# bool
# string
#
# dtype → Check data type
# astype() → Convert data type