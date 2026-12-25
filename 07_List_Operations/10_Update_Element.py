numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("Original list:", numbers)

index = int(input("Enter an index to update: "))

if 0 <= index < len(numbers):
    value = int(input("Enter a new number: "))
    numbers[index] = value
    print("Updated list:", numbers)
else:
    print("Invalid index.")
