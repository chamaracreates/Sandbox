#Hotel Billing System
room_charge_per_day = float(input("\nEnter the room charge per day: "))
num_days = int(input("Enter the number of days: "))
food_chagers = float(input("Enter the food chargers: "))
service_charge_percentage = float(input("Enter the service charge percentage: "))

room_subtotal = room_charge_per_day * num_days
sub_total = room_subtotal + food_chagers
service_charge = sub_total * (service_charge_percentage / 100)
total = sub_total + service_charge

print("\n--- Reciept ---")
print("Sub total is Rs. ", sub_total)
print("Service Charge is Rs. ", service_charge)
print("Total is Rs. ", total)
print("\n--- Come Agian! ---\n")