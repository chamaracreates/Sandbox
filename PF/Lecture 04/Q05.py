d = float(input("Enter Distance travelled (km): "))
f = float(input("Enter Fuel Economy (km per liter): "))
c = float(input("Enter Fuel Price (per liter)"))
h = float(input("Enter Highway chargers: "))

fuel_consumed = d / f
fuel_cost = f * c
tot = fuel_cost + h

print("Total Fuel consumed: ", fuel_consumed)
print("Fuel cost: ", fuel_cost)
print("Total cost for the Journey: ", tot)