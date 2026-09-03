#Determine whether a number is postive or negative or zero
while True:
    num = int(input("\nEnter the number: "))

    if num > 0:
        print(f"{num} is a postive number\n")
    elif num < 0:
        print(f"{num} is a negative number\n")
    else:
        print(f"{num} is zero\n")