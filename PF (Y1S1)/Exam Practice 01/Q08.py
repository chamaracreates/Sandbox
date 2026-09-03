count = 0
balance = 50000
tot_withdrawn = 0

while balance > 0:
    withdrawal_amount = int(input("Enter the Withdrawal amount (-1 to stop): "))
    if withdrawal_amount == -1:
        print("THANK YOU FOR VISITING US...")
        break
    if withdrawal_amount < balance:
        balance = balance - withdrawal_amount
        tot_withdrawn = tot_withdrawn + withdrawal_amount
        count = count + 1
        print("Withrdrawal Successful...")
    else:
        print("Insufficient Balance...")

print("\nRemaining balance: Rs.",balance)
print("Total amount withdrawan: Rs.",tot_withdrawn)
print("Num of successful withdrawals: ",count)