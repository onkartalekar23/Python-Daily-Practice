s = {10, 20, 30}

# Take multiple numbers from the user
numbers = list(map(int, input("Enter numbers with spaces: ").split()))

# Add all numbers to the set
s.update(numbers)

print("Updated set:", s)
