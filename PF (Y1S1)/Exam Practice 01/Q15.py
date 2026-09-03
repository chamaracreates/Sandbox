tot_customers = 0
tot_amount = 0

while True:
    units = int(input("\nEnter the used water units (-1 to stop): "))

    if units == -1:
        break
    if units <= 50:
        fee = units * 20
    elif units <= 100:
        fee = ((units - 50) * 30) + (50 * 20)
    else:
        fee = ((units - 100) * 50) + (50 * 20) + (50 *30)

    print("Total Bill: Rs.",fee)

    tot_amount = tot_amount + fee
    tot_customers = tot_customers + 1
    avg = tot_amount / tot_customers

print("\nTotal Customers: ",tot_customers)
print("Total amount collected: Rs.",tot_amount)
print("Average Bill amount: Rs.",avg)