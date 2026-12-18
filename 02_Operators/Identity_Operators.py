# Identity Operators in Python

a = [10, 20, 30]
b = a
c = [10, 20, 30]

# 1. IS Operator
print("a is b:", a is b)
print("a is c:", a is c)

# 2. IS NOT Operator
print("a is not b:", a is not b)
print("a is not c:", a is not c)


# Checking Memory Identity

print("\nMemory ID of Variables")

print("ID of a:", id(a))
print("ID of b:", id(b))
print("ID of c:", id(c))