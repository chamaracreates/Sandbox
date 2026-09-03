count = 1
largest = 0

while count <= 3:
    num = int(input("Enter the number: "))
    if num > largest:
        largest = num
    count = count + 1
print(largest)