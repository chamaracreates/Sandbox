b = float(input("Enter the Basic Salary:"))
d = int(input("Enter the Number of Working Days:"))
t = int(input("Enter the Extra Hours:"))

tot = b + (d*(b*0.05)) + t * 250
tax = tot * 0.12
salary = tot - tax

print("Salary is ", salary)