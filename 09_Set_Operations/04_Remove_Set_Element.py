s = {10, 20, 30, 40}

value = int(input("Enter a number to remove: "))

# Remove the value if it exists
if value in s:
    s.remove(value)
    print("Updated set:", s)
else:
    print("Value not found")
