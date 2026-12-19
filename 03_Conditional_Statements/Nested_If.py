# # Nested If Statement in Python

age = 21
has_license = True

# First, check the age
if age >= 18:
    # Then, check if the person has a license
    if has_license:
        print("You can drive")
    else:
        print("You need a license")
else:
    print("You are under 18")



