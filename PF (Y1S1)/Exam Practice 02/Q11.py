numbers = []
i = 1
tot = 0

while i <= 5:
    num = int(input(f"Enter the Number {i}: "))
    numbers.append(num)
    i = i + 1

avg = tot / len(numbers)
tot = sum(numbers)

print(numbers)
print(tot)
print(avg)