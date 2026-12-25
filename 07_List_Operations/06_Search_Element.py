numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

search = int(input("Enter a number to search: "))

if search in numbers:
    index = numbers.index(search)
    print("Number found at index:", index)
else:
    print("Number not found.")
