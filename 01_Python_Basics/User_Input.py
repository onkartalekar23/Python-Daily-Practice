# Taking User Input

name = input("Enter Your Name: ")
age = input("Enter Your Age: ")
city = input("Enter Your City: ")

# Display Student Information
print("\nStudent Information")
print("Name:", name)
print("Age:", age)
print("City:", city)


# Important Point:
# input() function always returns data in String format by default.

age = input("\nEnter Age: ")

print("Age:", age)
print(type(age))


# Converting String into Integer using int()

age = int(input("\nEnter Age: "))

print("Age:", age)
print(type(age))