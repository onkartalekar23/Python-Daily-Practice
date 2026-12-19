# Match-Case Statement with User Input

# Display Menu
print("===== CANTEEN MENU =====")
print("1. Tea - Rs. 10")
print("2. Coffee - Rs. 20")
print("3. Milk - Rs. 15")
print("4. Sandwich - Rs. 40")
print("5. Burger - Rs. 50")
print("6. Pizza - Rs. 80")

# Take User Input
choice = int(input("Enter your choice: "))

# Check User Choice
match choice:
    case 1:
        print("You selected Tea")
        print("Price: Rs. 10")

    case 2:
        print("You selected Coffee")
        print("Price: Rs. 20")

    case 3:
        print("You selected Milk")
        print("Price: Rs. 15")

    case 4:
        print("You selected Sandwich")
        print("Price: Rs. 40")

    case 5:
        print("You selected Burger")
        print("Price: Rs. 50")

    case 6:
        print("You selected Pizza")
        print("Price: Rs. 80")

    case _:
        print("Invalid Choice")
        print("Please select a valid option")