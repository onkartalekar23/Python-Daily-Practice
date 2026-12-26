t = (10, 20, 30, 40)

# Convert tuple to list
l = list(t)

# Take the value to remove
value = int(input("Enter value to remove: "))

if value in l:
    l.remove(value)
    t = tuple(l)
    print("Updated tuple:", t)
else:
    print("Value not found")
