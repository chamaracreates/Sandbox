tot_cus = 0
tot_sales = 0

amount = int(input("\nEnter the shopping amount (-1 to stop): "))

while amount != -1:
    if amount >= 10000:
        discount = amount * 10 / 100
    else:
        discount = 0
        print("No discount Applied")

    tot = amount - discount
    tot_cus = tot_cus + 1 
    tot_sales = tot_sales + tot
    print("\nDiscount: Rs.", discount)
    print("Total: Rs.",tot)

    amount = int(input("\nEnter the shopping amount (-1 to stop): "))

print("\n")
print("Total Sales:",tot_sales)
print("Total Customers:",tot_cus)