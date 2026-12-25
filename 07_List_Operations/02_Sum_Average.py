numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

total = sum(numbers)

print("List:", numbers)
print("Sum:", total)

if n > 0:
    average = total / n
    print("Average:", average)
