#Water Consumption Billing System
water_usage = float(input("\nEnter the water usage in liters: "))
price_per_liter = float(input("Enter the price per liter: "))
maintenance_fee = float(input("Enter the maintenance fee: "))
tax_percentage = float(input("Enter the tax percentage: "))

subtotal = (water_usage * price_per_liter) + maintenance_fee
tax_amount = (subtotal * tax_percentage) / 100
total = subtotal + tax_amount

print("\nSubtotal: ", subtotal)
print("Tax Amount: ", tax_amount)
print("\nTotal: ", total)
print("\n")