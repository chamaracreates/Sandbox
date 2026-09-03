#Cinema Ticket Booking System
adult_ticket_price = float(input("\nEnter Adult Ticket price: "))
child_ticket_price = float(input("Enter Child Ticket price: "))
snack_package_price = float(input("Enter Snack Package price: "))
num_of_adult_tickets = float(input("\nEnter num of Adult Tickets: "))
num_of_child_tickets = float(input("Enter num of Child Tickets: "))
num_of_snack_packages = float(input("Enter num of Snack Packages: "))

adult_tickets = num_of_adult_tickets * adult_ticket_price
child_tickets = num_of_child_tickets * child_ticket_price
snack_packages = num_of_snack_packages * snack_package_price
total = adult_tickets + child_tickets + snack_packages

print("\n--- Invoice ---")
print("\nNum of Adult Tickets: ",num_of_adult_tickets)
print("Adult Ticket Price: ",adult_tickets)
print("\nNum of Child Tickets: ",num_of_child_tickets)
print("Child Ticket Price: ",child_tickets)
print("\nNum of Snack Packages: ",num_of_snack_packages)
print("Snack Package Price: ",snack_packages)
print("\nTotal: ",total)
print("\n--- Thank You ---")
print("\n")