#Employee Payroll System
basic_salary = float(input("\nEnter basic salary: "))
ovetime_hours = float(input("Enter overtime hours: "))
overtime_rate = float(input("Enter overtime rate: "))
bonus = float(input("Enter bonus amount: "))
tax_percentage = float(input("Enter tax percentage: "))

gross_salary = basic_salary + (ovetime_hours * overtime_rate) + bonus
tax = gross_salary * (tax_percentage / 100)
net_salary = gross_salary - tax

print("\n---Employee Payroll---")
print("Gross Salary: ",gross_salary)
print("Tax: ",tax)
print("\nNet Salary: ",net_salary)
print("\n")