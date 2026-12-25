numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("Original list:", numbers)

index = int(input("Enter an index: "))
value = int(input("Enter a number to insert: "))

numbers.insert(index, value)

print("Updated list:", numbers)
