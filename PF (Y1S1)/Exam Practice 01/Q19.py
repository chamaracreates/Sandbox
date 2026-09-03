tot_filled = 0
num_of_fuel_fillings = 0
highest = 0

while True:
    fuel = int(input("\nEnter fuel amount in liters (0 to stop): "))
    if fuel == 0:
        break
    if fuel <= 20:
        print("Low fuel amount")
    elif fuel <= 40:
        print("Half tank")
    else:
        print("Full tank")
    if fuel > highest:
        highest = fuel

    tot_filled = tot_filled + fuel
    num_of_fuel_fillings = num_of_fuel_fillings + 1

print("\nTotal liters filled: ",tot_filled)
print("Number of fuel fillings: ",num_of_fuel_fillings)
print("Highest fuel amount filled: ",highest)