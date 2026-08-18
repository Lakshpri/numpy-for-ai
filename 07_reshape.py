# ============================================================
# NUMPY RESHAPING
# ============================================================

import numpy as np


# ============================================================
# 1. WHAT IS RESHAPING?
# ============================================================

# Reshaping changes the structure of an array
# without changing its data.


# ============================================================
# 2. 1D ARRAY
# ============================================================

numbers = np.array([1, 2, 3, 4, 5, 6])

print("Original array:")
print(numbers)

print("\nOriginal shape:")
print(numbers.shape)


# ============================================================
# 3. RESHAPE INTO 2D
# ============================================================

matrix = numbers.reshape(2, 3)

print("\nReshaped array:")
print(matrix)

print("\nNew shape:")
print(matrix.shape)


# ============================================================
# 4. RESHAPE INTO 3D
# ============================================================

numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8])

data = numbers.reshape(2, 2, 2)

print("\n3D array:")
print(data)

print("\nShape:")
print(data.shape)


# ============================================================
# 5. TOTAL ELEMENTS MUST MATCH
# ============================================================

numbers = np.arange(12)

print("\nOriginal:")
print(numbers)

# 12 elements → 3 rows × 4 columns

matrix = numbers.reshape(3, 4)

print("\n3 × 4 matrix:")
print(matrix)


# ============================================================
# 6. USING -1
# ============================================================

# NumPy can automatically calculate one dimension.

numbers = np.arange(12)

matrix = numbers.reshape(3, -1)

print("\nUsing -1:")
print(matrix)

print("\nShape:")
print(matrix.shape)


# ============================================================
# 7. REAL-WORLD IMAGE EXAMPLE
# ============================================================

# Suppose we have 12 pixel values.

pixels = np.array([
    10, 20, 30, 40,
    50, 60, 70, 80,
    90, 100, 110, 120
])

# Convert into a 3 × 4 image-like structure.

image = pixels.reshape(3, 4)

print("\nImage-like data:")
print(image)


# ============================================================
# SUMMARY
# ============================================================

# reshape() changes the dimensions of an array.
#
# Important:
# Number of elements must remain the same.
#
# 12 elements:
#
# 3 × 4
# 2 × 6
# 1 × 12
#
# are all possible.