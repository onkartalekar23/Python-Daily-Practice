numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

search = int(input("Enter a number to count: "))

count = numbers.count(search)

print("List:", numbers)
print("Number of times:", count)
