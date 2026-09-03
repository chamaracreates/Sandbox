#Finding the Maximum Sale
sales = int(input("\nEnter sales: "))
max = sales
count = 2

while count <= 10:
    sales = int(input("Enter sales: "))
    if sales > max:
        max = sales
    count = count + 1
print ("\nMaximum is ",max)
print("\n")