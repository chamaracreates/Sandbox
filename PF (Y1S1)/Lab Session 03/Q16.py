#Restaurant Billing System
prices_of_meals = input("\nEnter the prices of meals: ")
prices_beverages = input("Enter the prices of beverages: ")
prices_of_desserts = input("Enter the prices of desserts: ")
service_charge_percentage = int(input("Enter the service charge percentage: "))
tax_percentage = int(input("Enter the tax percentage: "))

sub_tot = prices_of_meals + prices_beverages + prices_of_desserts
service_charge = (service_charge_percentage / 100) * sub_tot
tax = (tax_percentage / 100) * sub_tot
total = sub_tot + service_charge + tax

print("Subtotal: ",sub_tot)
print("Service Charge: ",service_charge)
print("Tax: ",tax)
print("\nTotal Bill: ",total)
print("\n")