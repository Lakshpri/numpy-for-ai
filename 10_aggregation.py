# ============================================================
# NUMPY AGGREGATION FUNCTIONS
# ============================================================

import numpy as np


# ============================================================
# 1. CREATE ARRAY
# ============================================================

marks = np.array([70, 80, 90, 85, 95])

print("Marks:")
print(marks)


# ============================================================
# 2. SUM
# ============================================================

total = np.sum(marks)

print("\nTotal marks:")
print(total)


# ============================================================
# 3. MEAN
# ============================================================

average = np.mean(marks)

print("\nAverage marks:")
print(average)


# ============================================================
# 4. MINIMUM
# ============================================================

minimum = np.min(marks)

print("\nLowest mark:")
print(minimum)


# ============================================================
# 5. MAXIMUM
# ============================================================

maximum = np.max(marks)

print("\nHighest mark:")
print(maximum)


# ============================================================
# 6. STANDARD DEVIATION
# ============================================================

standard_deviation = np.std(marks)

print("\nStandard deviation:")
print(standard_deviation)


# ============================================================
# 7. VARIANCE
# ============================================================

variance = np.var(marks)

print("\nVariance:")
print(variance)


# ============================================================
# 8. 2D ARRAY
# ============================================================

marks = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 88]
])

print("\nStudent marks:")
print(marks)


# ============================================================
# 9. TOTAL OF ALL VALUES
# ============================================================

print("\nTotal:")
print(np.sum(marks))


# ============================================================
# 10. ROW-WISE AGGREGATION
# ============================================================

print("\nTotal of each student:")
print(np.sum(marks, axis=1))


# ============================================================
# 11. COLUMN-WISE AGGREGATION
# ============================================================

print("\nTotal of each subject:")
print(np.sum(marks, axis=0))


# ============================================================
# 12. ROW-WISE AVERAGE
# ============================================================

print("\nAverage of each student:")
print(np.mean(marks, axis=1))


# ============================================================
# 13. COLUMN-WISE AVERAGE
# ============================================================

print("\nAverage of each subject:")
print(np.mean(marks, axis=0))


# ============================================================
# 14. REAL-WORLD EXAMPLE
# ============================================================

sales = np.array([
    25000,
    30000,
    28000,
    35000,
    40000
])

print("\nMonthly sales:")
print(sales)

print("\nTotal sales:")
print(np.sum(sales))

print("\nAverage sales:")
print(np.mean(sales))

print("\nLowest sales:")
print(np.min(sales))

print("\nHighest sales:")
print(np.max(sales))


# ============================================================
# WHY THIS MATTERS FOR AI
# ============================================================

# Aggregation is used constantly when analysing datasets.
#
# Examples:
#
# mean      → average
# sum       → total
# min       → minimum
# max       → maximum
# std       → spread of data
# var       → variance
#
# These concepts appear frequently in
# Machine Learning and statistics.


# ============================================================
# SUMMARY
# ============================================================

# Important aggregation functions:
#
# np.sum()
# np.mean()
# np.min()
# np.max()
# np.std()
# np.var()
#
# axis=0 → operate column-wise
# axis=1 → operate row-wise