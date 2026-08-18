# ============================================================
# NUMPY ARRAY INDEXING
# ============================================================

import numpy as np


# ============================================================
# 1. 1D ARRAY INDEXING
# ============================================================

numbers = np.array([10, 20, 30, 40, 50])

print("Array:")
print(numbers)

# Indexing starts from 0.

print("\nFirst element:")
print(numbers[0])

print("\nSecond element:")
print(numbers[1])

print("\nLast element:")
print(numbers[-1])


# ============================================================
# 2. MODIFY AN ELEMENT
# ============================================================

numbers[0] = 100

print("\nAfter changing first element:")
print(numbers)


# ============================================================
# 3. 2D ARRAY INDEXING
# ============================================================

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

print("\n2D Array:")
print(marks)


# Access first row

print("\nFirst row:")
print(marks[0])


# Access second row

print("\nSecond row:")
print(marks[1])


# Access a specific element

print("\nElement at row 1, column 2:")
print(marks[1, 2])


# ============================================================
# 4. MODIFY 2D ARRAY
# ============================================================

marks[0, 0] = 100

print("\nAfter modifying first student's first mark:")
print(marks)


# ============================================================
# 5. NEGATIVE INDEXING
# ============================================================

numbers = np.array([10, 20, 30, 40, 50])

print("\nLast element:")
print(numbers[-1])

print("\nSecond last element:")
print(numbers[-2])


# ============================================================
# 6. REAL-WORLD EXAMPLE
# ============================================================

# Student marks:
#
#             Maths  Science  English
# Student 1    80      85       90
# Student 2    70      75       80
# Student 3    90      95       88

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

# Get Student 2's Science mark

science_mark = marks[1, 1]

print("\nStudent 2 Science mark:")
print(science_mark)


# Get Student 3's English mark

english_mark = marks[2, 2]

print("\nStudent 3 English mark:")
print(english_mark)


# ============================================================
# SUMMARY
# ============================================================

# Index starts from 0.
#
# 1D:
# array[index]
#
# 2D:
# array[row, column]
#
# Negative indexing:
# -1 → Last element
# -2 → Second last element