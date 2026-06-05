#Car Rental Payment Calculator
daily_rental_fee = input("\nEnter the daily rental fee: ")
number_of_days = int(input("Enter the number of days: "))
fuel_cost = int(input("Enter the fuel cost: "))
insurance_fee = int(input("Enter the insurance fee: "))

total = (daily_rental_fee * number_of_days) + fuel_cost + insurance_fee

print("\nDaily Rental Fee: ",daily_rental_fee)
print("Number of Days: ",number_of_days)
print("Fuel Cost: ",fuel_cost)
print("Insurance Fee: ",insurance_fee)
print("\nTotal Payment: ",total)
print("\n")