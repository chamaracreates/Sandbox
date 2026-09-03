count = 1
while count:
    age = int(input("\nEnter the age(Enter -1 to stop): "))
    if age == -1:
        print("Program Ended\n")
        break
    if age >= 18:
        print("Eligible to vote")
    else:
        print("Not eligible to vote")
    count = count + 1