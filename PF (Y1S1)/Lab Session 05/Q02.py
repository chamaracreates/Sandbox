#ATM Cash Withdraw System
pin = int(input("\nEnter your PIN: "))

if pin == 1234:
    print("Entered PIN is correct")
    withdrawal_amount = int(input("\nEnter the amount: "))
    available_balance = 20000 - withdrawal_amount
    if withdrawal_amount <= 20000:
        print("Your withdraw is processing...")
        print(f"\nPROCESS COMPLETED -- Withdraw amount: {withdrawal_amount} -- Available Balance: {available_balance}")
    else: 
        print("\nInsufficient Balance")
else:
    print("\nIncorrect PIN")
print("\n")