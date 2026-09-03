num = int(input("Enter the number: "))
factorial = 1
i = 1

while i <= num:
    factorial = factorial * i
    i = i + 1

print(factorial)

num = int(input("Enter the number: "))
factorial = 1

while num >= 1:
    factorial = factorial * num
    num = num - 1

print(factorial)