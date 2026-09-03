#Loan Interest & Final Settlement Calculator
loan_amount = int(input("\nEnter Loan Amount: "))
interest_rate = int(input("Enter Interest Rate: "))
repayment_period = int(input("Enter Repayment Period(Years): "))

tot_interest = loan_amount * interest_rate / 100
final_payment = loan_amount + tot_interest
monthly_installement = final_payment / repayment_period

print("\nTotal Interest: ",tot_interest)
print("Final Payment: ",final_payment)
print("Monthly Installment: ",monthly_installement)
print("\n")