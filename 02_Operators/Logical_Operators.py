# Logical Operators in Python

a = 10
b = 5

# 1. AND Operator
print("AND:", a > 5 and b < 10)

# 2. OR Operator
print("OR:", a > 15 or b < 10)

# 3. NOT Operator
print("NOT:", not(a > 5))


# Real-Life Example: Student Eligibility

age = 21
marks = 65

# Student must be 18 or above AND marks must be 40 or above
print("\nStudent Eligible:", age >= 18 and marks >= 40)