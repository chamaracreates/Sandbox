#Vehicle Trip Cost Estimator
distance_traveled = float(input("\nEnter distance traveled: "))
fuel_efficiency = float(input("Enter Fuel Efficiency: "))
fuel_price = float(input("Enter price per liter: "))
highway_chargers = float(input("Enter Highway chargers: "))

fuel = distance_traveled / fuel_efficiency
fuel_cost = fuel * fuel_price
total = fuel + fuel_cost + highway_chargers

print("\n---Vehicle's Estimated Cost---")
print("Total used Fuel: ",fuel)
print("Total fuel cost: ",fuel_cost)
print("Total Cost: ", total)
print("\n")