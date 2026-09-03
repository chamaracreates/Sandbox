num_of_deposits = 0
tot_deposits = 0
highest = 0

deposit = int(input("Enter the deposit amount(0 to stop): Rs. "))

while deposit !=0:
    if deposit == 0:
        break
    if deposit >= 100000:
        print("Large Deposit")
    elif deposit >= 50000:
        print ("Medium deposit")
    else:
        print("Small Deposit")

    if deposit > highest:
        highest = deposit

    tot_deposits = tot_deposits + deposit
    num_of_deposits = num_of_deposits + 1

print(tot_deposits)
print(num_of_deposits)
print(highest)