numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("Original list:", numbers)
print("List without duplicates:", unique)
