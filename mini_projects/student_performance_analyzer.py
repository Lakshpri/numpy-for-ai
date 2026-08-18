import numpy as np


# ============================================================
# STUDENT PERFORMANCE ANALYZER
# ============================================================

print("=" * 55)
print("          STUDENT PERFORMANCE ANALYZER")
print("=" * 55)


# ============================================================
# 1. CREATE DATASET
# ============================================================

# Columns:
# Math, Science, English, Programming

students = np.array([
    [85, 90, 78, 88],
    [72, 65, 80, 75],
    [95, 92, 96, 90],
    [60, 70, 65, 68],
    [88, 85, 90, 92]
])

subjects = np.array([
    "Math",
    "Science",
    "English",
    "Programming"
])


# ============================================================
# 2. BASIC DATASET INFORMATION
# ============================================================

print("\n--- DATASET INFORMATION ---")

print("Student Marks:")
print(students)

print("\nSubjects:")
print(subjects)

print("\nNumber of Students:", students.shape[0])
print("Number of Subjects:", students.shape[1])
print("Shape:", students.shape)
print("Dimensions:", students.ndim)
print("Total Number of Marks:", students.size)


# ============================================================
# 3. TOTAL MARKS FOR EACH STUDENT
# ============================================================

print("\n--- STUDENT TOTAL MARKS ---")

# axis=1 means calculate across columns
# In our case, each row represents one student

student_totals = np.sum(students, axis=1)

print("Total marks of each student:")
print(student_totals)


# ============================================================
# 4. AVERAGE MARKS FOR EACH STUDENT
# ============================================================

print("\n--- STUDENT AVERAGES ---")

student_averages = np.mean(students, axis=1)

print("Average marks of each student:")

for i in range(len(student_averages)):
    print(
        "Student", i + 1,
        "-> Total:", student_totals[i],
        "| Average:", round(student_averages[i], 2)
    )


# ============================================================
# 5. SUBJECT-WISE AVERAGE
# ============================================================

print("\n--- SUBJECT-WISE AVERAGE ---")

# axis=0 means calculate down each column

subject_averages = np.mean(students, axis=0)

for i in range(len(subjects)):
    print(
        subjects[i],
        "->",
        round(subject_averages[i], 2)
    )


# ============================================================
# 6. HIGHEST AND LOWEST SUBJECT
# ============================================================

print("\n--- SUBJECT PERFORMANCE ---")

highest_subject_index = np.argmax(subject_averages)
lowest_subject_index = np.argmin(subject_averages)

print(
    "Highest Average:",
    subjects[highest_subject_index],
    "->",
    round(subject_averages[highest_subject_index], 2)
)

print(
    "Lowest Average:",
    subjects[lowest_subject_index],
    "->",
    round(subject_averages[lowest_subject_index], 2)
)


# ============================================================
# 7. TOP PERFORMING STUDENT
# ============================================================

print("\n--- TOP PERFORMER ---")

# np.argmax() gives the index of the highest value

top_student_index = np.argmax(student_averages)

print("Top Student: Student", top_student_index + 1)
print("Total Marks:", student_totals[top_student_index])
print("Average:", round(student_averages[top_student_index], 2))

print("Marks:")
print(students[top_student_index])


# ============================================================
# 8. LOWEST PERFORMING STUDENT
# ============================================================

print("\n--- LOWEST PERFORMER ---")

lowest_student_index = np.argmin(student_averages)

print("Lowest Student: Student", lowest_student_index + 1)
print("Total Marks:", student_totals[lowest_student_index])
print("Average:", round(student_averages[lowest_student_index], 2))


# ============================================================
# 9. PASS / FAIL ANALYSIS
# ============================================================

print("\n--- PASS / FAIL ANALYSIS ---")

# Student passes if average >= 50

pass_condition = student_averages >= 50

print("Pass/Fail condition:")
print(pass_condition)

for i in range(len(student_averages)):

    if student_averages[i] >= 50:
        print("Student", i + 1, "-> PASS")
    else:
        print("Student", i + 1, "-> FAIL")


# ============================================================
# 10. FILTER HIGH PERFORMERS
# ============================================================

print("\n--- HIGH PERFORMERS ---")

# Students with average >= 80

high_performers = students[student_averages >= 80]

print("Students with average >= 80:")

print(high_performers)


# ============================================================
# 11. PERFORMANCE CATEGORIES
# ============================================================

print("\n--- PERFORMANCE CATEGORIES ---")

for i in range(len(student_averages)):

    average = student_averages[i]

    if average >= 90:
        category = "Excellent"

    elif average >= 75:
        category = "Very Good"

    elif average >= 60:
        category = "Good"

    elif average >= 50:
        category = "Average"

    else:
        category = "Fail"

    print(
        "Student", i + 1,
        "-> Average:", round(average, 2),
        "| Category:", category
    )


# ============================================================
# 12. ADD 5 BONUS MARKS
# ============================================================

print("\n--- BONUS MARK ANALYSIS ---")

# Add 5 marks to every subject of every student

bonus_marks = 5

updated_students = students + bonus_marks

print("Original Marks:")
print(students)

print("\nMarks after adding 5 bonus marks:")
print(updated_students)


# ============================================================
# 13. NEW AVERAGES AFTER BONUS
# ============================================================

print("\n--- AVERAGE AFTER BONUS ---")

updated_averages = np.mean(updated_students, axis=1)

for i in range(len(updated_averages)):

    print(
        "Student", i + 1,
        "->",
        round(updated_averages[i], 2)
    )


# ============================================================
# 14. STATISTICS
# ============================================================

print("\n--- STATISTICS ---")

print("Overall Mean:", np.mean(students))
print("Overall Median:", np.median(students))
print("Minimum Mark:", np.min(students))
print("Maximum Mark:", np.max(students))
print("Standard Deviation:", round(np.std(students), 2))
print("Variance:", round(np.var(students), 2))


# ============================================================
# 15. SUBJECT-WISE STATISTICS
# ============================================================

print("\n--- SUBJECT-WISE STATISTICS ---")

for i in range(len(subjects)):

    subject_marks = students[:, i]

    print("\n", subjects[i])

    print("Mean:", round(np.mean(subject_marks), 2))
    print("Median:", np.median(subject_marks))
    print("Minimum:", np.min(subject_marks))
    print("Maximum:", np.max(subject_marks))
    print("Standard Deviation:", round(np.std(subject_marks), 2))


# ============================================================
# 16. VECTOR REPRESENTATION
# ============================================================

print("\n--- STUDENT FEATURE VECTOR ---")

# A single student's marks can be represented
# as a feature vector

student_1 = students[0]

print("Student 1 Vector:")
print(student_1)

print("Shape:", student_1.shape)
print("Number of Features:", student_1.size)


# ============================================================
# 17. WEIGHTED PERFORMANCE SCORE
# ============================================================

print("\n--- WEIGHTED PERFORMANCE SCORE ---")

# Different subjects have different importance

weights = np.array([
    0.25,   # Math
    0.25,   # Science
    0.20,   # English
    0.30    # Programming
])

print("Weights:")
print(weights)

print("Sum of weights:", np.sum(weights))


# ============================================================
# 18. DOT PRODUCT
# ============================================================

# Dot product combines:
#
# Marks × Weights
#
# Example:
#
# Math × 0.25
# Science × 0.25
# English × 0.20
# Programming × 0.30

weighted_scores = np.dot(students, weights)

print("\nWeighted Scores:")

for i in range(len(weighted_scores)):

    print(
        "Student", i + 1,
        "->",
        round(weighted_scores[i], 2)
    )


# ============================================================
# 19. BEST STUDENT USING WEIGHTED SCORE
# ============================================================

print("\n--- BEST STUDENT BY WEIGHTED SCORE ---")

best_weighted_index = np.argmax(weighted_scores)

print(
    "Best Student: Student",
    best_weighted_index + 1
)

print(
    "Weighted Score:",
    round(weighted_scores[best_weighted_index], 2)
)


# ============================================================
# 20. MATRIX MULTIPLICATION
# ============================================================

print("\n--- MATRIX OPERATION ---")

# Convert weights into a column matrix

weight_matrix = weights.reshape(4, 1)

print("Weight Matrix:")
print(weight_matrix)

print("\nShape of Student Matrix:")
print(students.shape)

print("\nShape of Weight Matrix:")
print(weight_matrix.shape)

# Matrix multiplication

matrix_scores = students @ weight_matrix

print("\nScores using Matrix Multiplication:")
print(matrix_scores)


# ============================================================
# 21. FINAL REPORT
# ============================================================

print("\n")
print("=" * 55)
print("                 FINAL REPORT")
print("=" * 55)

print("\nTotal Students:", students.shape[0])

print(
    "Overall Class Average:",
    round(np.mean(students), 2)
)

print(
    "Highest Individual Mark:",
    np.max(students)
)

print(
    "Lowest Individual Mark:",
    np.min(students)
)

print(
    "Top Student: Student",
    top_student_index + 1
)

print(
    "Top Student Average:",
    round(student_averages[top_student_index], 2)
)

print(
    "Best Subject:",
    subjects[highest_subject_index]
)

print(
    "Weakest Subject:",
    subjects[lowest_subject_index]
)


# ============================================================
# END
# ============================================================

print("\n" + "=" * 55)
print("        ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 55)