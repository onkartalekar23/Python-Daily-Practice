# Output Formatting in Python

name = "Onkar"
age = 21
city = "Akole"

# 1. Using Comma
print("Name:", name)
print("Age:", age)
print("City:", city)


# 2. Using f-string
print("\nUsing f-string")

print(f"My name is {name}")
print(f"My age is {age}")
print(f"I live in {city}")


# 3. Using format() Method
print("\nUsing format() Method")

print("My name is {}".format(name))
print("My age is {}".format(age))
print("I live in {}".format(city))


# 4. Using New Line (\n)
print("\nStudent Information")
print("Name:", name, "\nAge:", age, "\nCity:", city)


# 5. Using Tab (\t)
print("\nUsing Tab")
print("Name\tAge\tCity")
print(name, age, city, sep="\t")