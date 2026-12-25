numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("Original list:", numbers)

delete = int(input("Enter a number to remove: "))

if delete in numbers:
    numbers.remove(delete)
    print("Updated list:", numbers)
else:
    print("Number not found.")
