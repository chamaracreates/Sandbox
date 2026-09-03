num_of_tickets = int(input("\nEnter the number of tickets: "))
sub_tot = 800 * num_of_tickets

if num_of_tickets >= 5:
    card = str(input("Do you have a loyalty card (yes/no): ")).lower().strip()
    if card == "yes":
        discount = sub_tot * 20 / 100
    else:
        discount = sub_tot * 10 / 100
    
else:
    discount = 0

tot = (800 * num_of_tickets) - discount 

print("\nSub Total: Rs.",sub_tot)
print("Discount: Rs.",discount)
print("Total: Rs.",tot)