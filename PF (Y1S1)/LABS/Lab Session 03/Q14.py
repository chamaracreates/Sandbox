#Construction Material Cost Estimator
cement_bag_count = int(input("\nEnterCement Bag Count: "))
price_per_bag = int(input("Enter price per Bag: "))
sand_cost = int(input("Enter Sand Cost: "))
labor_cost = int(input("Enter Labor Cost: "))
transportation_cost = int(input("Enter Transport Cost: "))

tot_cement = cement_bag_count * price_per_bag
total = tot_cement + sand_cost + labor_cost + transportation_cost

print("\nCement Bag Count: ",cement_bag_count)
print("Price per bag: ",price_per_bag)
print("Total Cement Cost: ",tot_cement)
print("Sand Cost: ",sand_cost)
print("Labor Cost: ",labor_cost)
print("Transportation Cost: ",transportation_cost)
print("\nTotal Cost: ",total)
print("\n")