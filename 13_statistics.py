# ============================================================
# NUMPY STATISTICS
# ============================================================

import numpy as np


# ============================================================
# 1. CREATE DATA
# ============================================================

marks = np.array([70, 80, 90, 85, 95, 60, 75])

print("Student marks:")
print(marks)


# ============================================================
# 2. MEAN
# ============================================================

# Mean means average.

mean = np.mean(marks)

print("\nMean:")
print(mean)


# ============================================================
# 3. MEDIAN
# ============================================================

# Median is the middle value
# after arranging the data.

median = np.median(marks)

print("\nMedian:")
print(median)


# ============================================================
# 4. MINIMUM
# ============================================================

minimum = np.min(marks)

print("\nMinimum:")
print(minimum)


# ============================================================
# 5. MAXIMUM
# ============================================================

maximum = np.max(marks)

print("\nMaximum:")
print(maximum)


# ============================================================
# 6. STANDARD DEVIATION
# ============================================================

# Standard deviation tells us how spread out
# the data is from the mean.

std = np.std(marks)

print("\nStandard deviation:")
print(std)


# ============================================================
# 7. VARIANCE
# ============================================================

# Variance is related to standard deviation
# and measures the spread of data.

variance = np.var(marks)

print("\nVariance:")
print(variance)


# ============================================================
# 8. PERCENTILE
# ============================================================

# Percentile tells us the value below which
# a certain percentage of data falls.

marks = np.array([50, 60, 70, 80, 90, 100])

percentile_50 = np.percentile(marks, 50)

print("\n50th percentile:")
print(percentile_50)


# ============================================================
# 9. PERCENTILE 75
# ============================================================

percentile_75 = np.percentile(marks, 75)

print("\n75th percentile:")
print(percentile_75)


# ============================================================
# 10. RANDOM DATA
# ============================================================

# Generate random student marks.

random_marks = np.random.randint(40, 101, 10)

print("\nRandom marks:")
print(random_marks)

print("\nAverage:")
print(np.mean(random_marks))

print("\nHighest:")
print(np.max(random_marks))

print("\nLowest:")
print(np.min(random_marks))


# ============================================================
# 11. REAL-WORLD EXAMPLE
# ============================================================

# Monthly sales

sales = np.array([
    25000,
    28000,
    32000,
    30000,
    35000,
    40000,
    38000
])

print("\nMonthly sales:")
print(sales)

print("\nAverage sales:")
print(np.mean(sales))

print("\nMedian sales:")
print(np.median(sales))

print("\nLowest sales:")
print(np.min(sales))

print("\nHighest sales:")
print(np.max(sales))

print("\nSales standard deviation:")
print(np.std(sales))


# ============================================================
# 12. WHY STATISTICS MATTERS IN AI
# ============================================================

# Statistics is extremely important in Machine Learning.
#
# We use statistics for:
#
# - Understanding datasets
# - Finding averages
# - Understanding data spread
# - Detecting unusual values
# - Data preprocessing
# - Feature scaling
# - Understanding model performance


# ============================================================
# SUMMARY
# ============================================================

# Important NumPy statistical functions:
#
# np.mean()
# np.median()
# np.min()
# np.max()
# np.std()
# np.var()
# np.percentile()
# np.random.randint()