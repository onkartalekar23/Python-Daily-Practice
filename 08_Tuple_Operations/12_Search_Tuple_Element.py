t = (10, 20, 30, 40)

# Take a value from the user
value = int(input("Enter a value to search: "))

# Check if the value is in the tuple
if value in t:
    print("Value found")
else:
    print("Value not found")
