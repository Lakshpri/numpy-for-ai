# ============================================================
# NUMPY BOOLEAN FILTERING
# ============================================================

import numpy as np


# ============================================================
# 1. COMPARISON WITH NUMPY ARRAY
# ============================================================

marks = np.array([45, 67, 82, 39, 91, 76])

print("Marks:")
print(marks)

# Check which marks are greater than 60.

result = marks > 60

print("\nMarks greater than 60?")
print(result)


# ============================================================
# 2. GET ACTUAL VALUES
# ============================================================

# We can use the condition directly
# to filter the array.

passed_students = marks[marks >= 50]

print("\nMarks >= 50:")
print(passed_students)


# ============================================================
# 3. FILTER VALUES GREATER THAN 80
# ============================================================

high_marks = marks[marks > 80]

print("\nMarks greater than 80:")
print(high_marks)


# ============================================================
# 4. FILTER VALUES LESS THAN 50
# ============================================================

low_marks = marks[marks < 50]

print("\nMarks below 50:")
print(low_marks)


# ============================================================
# 5. MULTIPLE CONDITIONS
# ============================================================

# Marks between 50 and 80

result = marks[(marks >= 50) & (marks <= 80)]

print("\nMarks between 50 and 80:")
print(result)


# ============================================================
# 6. OR CONDITION
# ============================================================

# Marks below 50 OR above 90

result = marks[(marks < 50) | (marks > 90)]

print("\nMarks below 50 OR above 90:")
print(result)


# ============================================================
# 7. REAL-WORLD EXAMPLE
# ============================================================

ages = np.array([17, 21, 25, 16, 30, 19])

adults = ages >= 18

print("\nAges:")
print(ages)

print("\nAdult check:")
print(adults)

print("\nAdult ages:")
print(ages[adults])


# ============================================================
# 8. DATA FILTERING
# ============================================================

salary = np.array([
    25000,
    35000,
    45000,
    60000,
    75000
])

high_salary = salary[salary > 40000]

print("\nSalaries:")
print(salary)

print("\nSalaries above 40000:")
print(high_salary)


# ============================================================
# WHY THIS MATTERS FOR AI
# ============================================================

# In Machine Learning and Data Science,
# we frequently need to filter numerical data.
#
# Example:
#
# Remove negative values
# Select high scores
# Select customers above a certain age
# Select data within a range
#
# NumPy Boolean filtering makes this easy.


# ============================================================
# SUMMARY
# ============================================================

# Examples:
#
# array > value
# array < value
# array >= value
# array <= value
# array == value
#
# Multiple conditions:
#
# & → AND
# | → OR