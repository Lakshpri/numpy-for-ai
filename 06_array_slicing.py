# ============================================================
# NUMPY ARRAY SLICING
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS SLICING?
# ============================================================

# Slicing means taking a portion of an array.
#
# Syntax:
#
# array[start : stop : step]
#
# start → starting index
# stop  → ending index (not included)
# step  → how many positions to move


# ============================================================
# 2. BASIC 1D SLICING
# ============================================================

numbers = np.array([10, 20, 30, 40, 50, 60])

print("Original array:")
print(numbers)

print("\nFirst three elements:")
print(numbers[0:3])

print("\nElements from index 2 to 4:")
print(numbers[2:5])


# ============================================================
# 3. OMITTING START
# ============================================================

# If start is omitted, slicing starts from index 0.

print("\nFirst four elements:")
print(numbers[:4])


# ============================================================
# 4. OMITTING STOP
# ============================================================

# If stop is omitted, slicing continues until the end.

print("\nFrom index 3 to end:")
print(numbers[3:])


# ============================================================
# 5. USING STEP
# ============================================================

print("\nEvery second element:")
print(numbers[::2])


# ============================================================
# 6. REVERSE ARRAY
# ============================================================

print("\nReverse array:")
print(numbers[::-1])


# ============================================================
# 7. 2D ARRAY SLICING
# ============================================================

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88],
    [65, 72, 78]
])

print("\nStudent marks:")
print(marks)


# First two rows

print("\nFirst two rows:")
print(marks[:2])


# First two columns

print("\nFirst two columns:")
print(marks[:, :2])


# Rows 2 and 3, columns 2 and 3

print("\nSelected portion:")
print(marks[1:3, 1:3])


# ============================================================
# 8. REAL-WORLD EXAMPLE
# ============================================================

# Monthly sales for one year

sales = np.array([
    25000, 28000, 31000,
    29500, 35000, 38000,
    40000, 42000, 39000,
    45000, 47000, 50000
])

# First quarter

first_quarter = sales[:3]

print("\nFirst quarter sales:")
print(first_quarter)

# Last three months

last_three = sales[-3:]

print("\nLast three months:")
print(last_three)


# ============================================================
# SUMMARY
# ============================================================

# array[start:stop:step]
#
# array[:3]       → first 3 elements
# array[3:]       → from index 3
# array[::2]      → every second element
# array[::-1]     → reverse
# array[:, :2]    → first 2 columns of 2D array