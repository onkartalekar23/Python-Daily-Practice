t = (10, 20, 30, 20, 40)

# Take the value to search for
value = int(input("Enter a value: "))

# Check before calling index()
if value in t:
    print("Index:", t.index(value))
else:
    print("Value not found")
