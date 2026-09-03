count = 0
tot_cus = 0
tot_amt = 0

while count !=-1:
    shopping_amount = int(input("\nEnter the Shopping Amount(-1 to stop): Rs. "))
    if shopping_amount == -1:
        break
    if shopping_amount >= 10000:
        card = str(input("Do the customer have a membership card? (yes/no): ")).lower().strip()

        if card == "yes":
            discount = shopping_amount * 15 /100
        else:
            discount = shopping_amount * 10 /100
        
        bill = shopping_amount - discount

    else:
        print("\nNo discount applied...")
        discount = 0
        bill = shopping_amount

    count = count + 1
    tot_cus = tot_cus + 1
    tot_amt = tot_amt + bill

    print("\nSub Total: Rs.",shopping_amount)
    print("Discount: Rs.",discount)
    print("Total Bill: Rs.",bill)

print("Total number of customers: ",tot_cus)
print("Total Sale: ",tot_amt)