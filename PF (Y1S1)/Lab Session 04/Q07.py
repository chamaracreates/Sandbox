#Largest Number among three numbers
while True:
    num1 = int(input("\nEnter Number 01: "))
    num2 = int(input("Enter Number 02: "))
    num3 = int(input("Enter Number 03: "))

    if num1 > num2 and num1 > num3:
        print("\nLarger Number: ",num1)
    elif num2 > num1 and num2 > num3:
        print("\nLarger Number: ",num2)
    else:
        print(f"\nLarger Number: {num3}\n")