cashiers = ["Kasun", "Nimal", "Sunimal", "Kamal", "Nirmal"]
cashier_codes = ["C01", "C02", "C03", "C04", "C05"]
customer_categories = ["Adult", "Student", "Child"]

print("\n-" * 55)
print("       CINEMA TICKET BOOKING & BILLING SYSTEM       ")
print("-" * 55)
print("\n")

con = int(input("Enter 1 to add a customer or Enter 0 to exit: "))

while con !=0:
    cashier_code = str(input("Enter the Cashier's Code: ")).upper()
    for i in range(len(cashiers)):
        if cashier_code == cashier_codes[i]:
            cashier_name = cashiers[i]

    customer_name = str(input("Enter the Customer's Name: "))
    customer_category = int(input("Enter the category (1 - Adult, 2 - Student, 3 - Child): "))
    con = int(input("Enter 1 to add a category or Enter 0 to exit: "))
    while con !=0:
        cashier_code = str(input("Enter the category (1 - Adult, 2 - Student, 3 - Child): ")).upper()
        con = int(input("Enter 1 to add a category or Enter 0 to exit: "))
    while customer_category < 1 or customer_category > 3:
        print("Invalid customer category.")

    category_name = customer_categories[customer_category - 1]

    num_of_tickets = int(input("Enter the Number of Tickets: "))
    while num_of_tickets <= 0:
        print("Invalid number of tickets.")

    con = int(input("Enter 1 to add another customer or Enter 0 to exit: "))