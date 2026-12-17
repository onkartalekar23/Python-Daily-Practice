# Type Casting in Python

a = "100"
b = 50
c = 25.5

# Convert Data Types

x = int(a)
y = float(b)
z = str(c)

# Display Results

print("Original Value:", a)
print("Converted to Integer:", x)

print("Original Value:", b)
print("Converted to Float:", y)

print("Original Value:", c)
print("Converted to String:", z)

# Check Data Types

print(type(x))
print(type(y))
print(type(z))


# String to list

a = "Onkar"
b = list(a)

print(b)
print(type(b))

# String to list

a = "Onkar"
b = tuple(a)

print(b)
print(type(b))


# String to list

a = "banana"
b = set(a)

print(b)
print(type(b))