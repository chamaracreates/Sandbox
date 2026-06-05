#Mobile Data Usage Calculator
data_usage = float(input("\nEnter data usage in GB: "))
cost = float(input("Enter cost per GB: "))
additional_service_chargers = float(input("Enter Additinal charges: "))

data_cost = (data_usage * cost)
total = (data_usage * cost) + additional_service_chargers

print("\n---Data Usage Bill---")
print("\nYour Cost for Data usage: ",data_cost)
print("Additional Charges: ",additional_service_chargers)
print("Total: ",total)
print("\n")