# Break Statement in Python

# Example 1: Stop a for loop at 5
print("For Loop")

for i in range(1, 11):
    if i == 5:
        break
    print(i)


# Example 2: Stop a while loop at 4
print("\nWhile Loop")

i = 1

while i <= 10:
    if i == 4:
        break
    print(i)
    i += 1