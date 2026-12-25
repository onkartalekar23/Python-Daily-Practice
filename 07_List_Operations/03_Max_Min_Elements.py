numbers = []
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

if numbers:
    largest = max(numbers)
    smallest = min(numbers)

    print("List:", numbers)
    print("Largest number:", largest)
    print("Smallest number:", smallest)
else:
    print("List is empty.")
