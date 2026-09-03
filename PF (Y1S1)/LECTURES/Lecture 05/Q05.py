#Maximum out of Three Numbers
num1 = float(input("\nEnter Number 01: "))
num2 = float(input("Enter Number 02: "))
num3 = float(input("Enter Number 03: "))

if num1 >= num2 and num1 >= num3:
    print("\nMaximum is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("\nMaximum is:", num2)
else:
    print("\nMaximum is:", num3)
print("\n")