#GYM Membership Payment System
reg_fee = float(input("\nEnter Registration Fee: "))
per_trainer_fee = float(input("Enter Personal Trainer Fee: "))
monthly_fee = float(input("Enter Monthly Fee: "))
num_of_months = float(input("Enter Number of Months: "))
tax_percentage = float(input("Enter Tax Percentage: "))

sub_total = reg_fee + per_trainer_fee + (monthly_fee * num_of_months)
tax = sub_total * (tax_percentage / 100)
total = sub_total + tax

print("\n---Payment Invoice---")
print("\nSub Total ",sub_total)
print("Tax : ",tax)
print("\nTotal Payment : ",total)
print("\n")