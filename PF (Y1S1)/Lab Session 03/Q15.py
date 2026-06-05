#Freelancer Income Calculator
num_of_projects = int(input("\nEnter the number of projects: "))
payment_per_project = int(input("Enter the payment per project: "))
platform_fee_percentage = int(input("Enter the platform fee percentage: "))
tax_percentage = int(input("Enter the tax percentage: "))

gross_income = num_of_projects * payment_per_project
platform_fee = (platform_fee_percentage / 100) * gross_income
tax = (tax_percentage / 100) * gross_income
net_income = gross_income - platform_fee - tax

print("Gross Income: ",gross_income)
print("Platform Fee: ",platform_fee)
print("Tax: ",tax)
print("Monthly Net Income: ",net_income)
print("\n")