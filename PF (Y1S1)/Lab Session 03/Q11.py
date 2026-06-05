#Electricity Power Consumption Analyzer
appliance_wattage = int(input("\nEnter Appliance Wattage: "))
hours_per_day = int(input("Enter Hours used per day: "))
cost_per_kwh = int(input("Enter Cost per kWh: "))

tot_power_consumption = appliance_wattage * hours_per_day
total = tot_power_consumption * cost_per_kwh

print("\nTotal Power Consumption: ",tot_power_consumption)
print("Total Bill: ",total)
print("\n")