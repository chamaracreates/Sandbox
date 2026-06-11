#Loan Approval System
salary = int(input("\nEnter your monthly salary: "))
credit = int(input("Enter your credit score: "))

if salary >= 50000:
    if credit >= 700:
        print("\nLoan Approved")
    else:
        print("\nInsufficient Credit Score")
else:
    print("\nMonthly Salary must be Rs.50,000 or above")
print("\n")