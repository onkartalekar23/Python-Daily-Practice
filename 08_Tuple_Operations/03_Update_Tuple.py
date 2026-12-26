t = (10, 20, 30)

# Convert tuple to list
l = list(t)

# Update second element
l[1] = int(input("Enter new value: "))

# Convert list back to tuple
t = tuple(l)

print("Updated tuple:", t)
