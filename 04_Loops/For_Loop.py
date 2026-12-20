# For Loop in Python

# Example 1: Print numbers from 1 to 5
print("Numbers from 1 to 5")

for i in range(1, 6):
    print(i)


# Example 2: Print even numbers
print("\nEven Numbers")

for i in range(2, 11, 2):
    print(i)


# Example 3: Print a multiplication table
print("\nTable of 5")

number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
