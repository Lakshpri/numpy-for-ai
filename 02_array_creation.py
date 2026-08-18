# ============================================================
# NUMPY ARRAY CREATION
# ============================================================

import numpy as np


# ============================================================
# 1. CREATE ARRAY FROM PYTHON LIST
# ============================================================

numbers = np.array([10, 20, 30, 40, 50])

print("Array:")
print(numbers)


# ============================================================
# 2. CREATE ARRAY FROM TUPLE
# ============================================================

numbers = np.array((10, 20, 30, 40))

print("\nArray from tuple:")
print(numbers)


# ============================================================
# 3. CREATE 2D ARRAY
# ============================================================

# A 2D array contains rows and columns.

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

print("\n2D Array:")
print(marks)


# ============================================================
# 4. np.zeros()
# ============================================================

# Creates an array filled with zeros.

zeros = np.zeros(5)

print("\nArray of zeros:")
print(zeros)


# ============================================================
# 5. np.ones()
# ============================================================

# Creates an array filled with ones.

ones = np.ones(5)

print("\nArray of ones:")
print(ones)


# ============================================================
# 6. np.arange()
# ============================================================

# Creates numbers within a given range.

numbers = np.arange(1, 11)

print("\nNumbers from 1 to 10:")
print(numbers)


# ============================================================
# 7. np.arange() WITH STEP
# ============================================================

numbers = np.arange(0, 20, 2)

print("\nEven numbers:")
print(numbers)


# ============================================================
# 8. np.linspace()
# ============================================================

# Creates evenly spaced numbers
# between a starting and ending value.

numbers = np.linspace(0, 10, 5)

print("\nEvenly spaced numbers:")
print(numbers)


# ============================================================
# 9. EMPTY ARRAY
# ============================================================

empty_array = np.empty(5)

print("\nEmpty array:")
print(empty_array)


# ============================================================
# 10. REAL-WORLD EXAMPLE
# ============================================================

# Monthly sales for 6 months

sales = np.array([
    25000,
    28000,
    31000,
    29500,
    35000,
    38000
])

print("\nMonthly Sales:")
print(sales)


# ============================================================
# SUMMARY
# ============================================================

# Common array creation functions:
#
# np.array()
# np.zeros()
# np.ones()
# np.arange()
# np.linspace()
# np.empty()