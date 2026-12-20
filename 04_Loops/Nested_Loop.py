# Nested Loop in Python

# Example 1: Print 3 rows and 3 columns
print("3 x 3 Star Pattern")

for i in range(1, 4):
    for j in range(1, 4):
        print("*", end=" ")
    print()


# Example 2: Print a multiplication table
print("\nMultiplication Table")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, "x", j, "=", i * j)