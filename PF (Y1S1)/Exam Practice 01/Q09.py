tot_cus = 0
tot_amt = 0
units = 0

while units !=-1:
    units = int(input("Enter the units consumed(-1 to stop): "))
    if units == -1:
        break
    if units <= 100:
        bill = units * 10
    elif units <= 200:
        bill = ((units - 100) * 15) + (100 * 10)
    else:
        bill = ((units - 200) * 20) + (100 * 10) + (100 * 15)
    print("Bill Amount: ",bill)

    tot_cus = tot_cus + 1
    tot_amt = tot_amt + bill

if tot_cus > 0:
    avg = tot_amt / tot_cus
else:
    avg = 0

print("\nTotal number of customers:", tot_cus)
print("Total amount collected: Rs.", tot_amt)
print("Average bill amount: Rs.", avg)