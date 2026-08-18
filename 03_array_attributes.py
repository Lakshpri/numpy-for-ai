# ============================================================
# NUMPY ARRAY ATTRIBUTES
# ============================================================

import numpy as np


# ============================================================
# 1. CREATE ARRAY
# ============================================================

numbers = np.array([10, 20, 30, 40, 50])

print("Array:")
print(numbers)


# ============================================================
# 2. ndim
# ============================================================

# ndim tells us the number of dimensions.

print("\nNumber of dimensions:")
print(numbers.ndim)


# ============================================================
# 3. shape
# ============================================================

# shape tells us the size of each dimension.

print("\nShape:")
print(numbers.shape)


# ============================================================
# 4. size
# ============================================================

# size tells us the total number of elements.

print("\nTotal number of elements:")
print(numbers.size)


# ============================================================
# 5. dtype
# ============================================================

# dtype tells us the data type of the elements.

print("\nData type:")
print(numbers.dtype)


# ============================================================
# 6. 2D ARRAY
# ============================================================

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

print("\n2D Array:")
print(marks)

print("\nNumber of dimensions:")
print(marks.ndim)

print("\nShape:")
print(marks.shape)

print("\nTotal elements:")
print(marks.size)

print("\nData type:")
print(marks.dtype)


# ============================================================
# 7. 3D ARRAY
# ============================================================

data = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])

print("\n3D Array:")
print(data)

print("Dimensions:", data.ndim)
print("Shape:", data.shape)
print("Size:", data.size)
print("Data type:", data.dtype)


# ============================================================
# 8. REAL-WORLD EXAMPLE
# ============================================================

# Imagine an image represented as numerical data.

image = np.zeros((28, 28))

print("\nImage dimensions:")
print(image.ndim)

print("Image shape:")
print(image.shape)

print("Total pixels:")
print(image.size)


# ============================================================
# SUMMARY
# ============================================================

# Important NumPy attributes:
#
# ndim  → Number of dimensions
# shape → Size of each dimension
# size  → Total number of elements
# dtype → Data type of elements