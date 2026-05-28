#Online Shopping Invoice
product1_price = float(input("\nEnter the price of Product01: "))
product1_quantity = float(input("Enter the quantity of Product01: "))
product2_price = float(input("\nEnter the price of Product02: "))
product2_quantity = float(input("Enter the quantity of Product02: "))
product3_price = float(input("\nEnter the price of Product03: "))
product3_quantity = float(input("Enter the quantity of Product03: "))
delivery_charge = float(input("\nEnter the Delivery charge: "))
discount_percentage = float(input("\nEnter the Discount Percentage: "))

sub_total = (product1_price * product1_quantity) + (product2_price * product2_quantity) + (product3_price * product3_quantity) + delivery_charge
discount = sub_total * (discount_percentage / 100)
total = sub_total - discount

print("\n---Invoice---")
print("\nProduct 01 Price: ",product1_price)
print("Product 01 Quantity: ",product1_quantity)
print("\nProduct 02 Price: ",product2_price)
print("Product 02 Quantity: ",product2_quantity)
print("\nProduct 03 Price: ",product3_price)
print("Product 03 Quantity: ",product3_quantity)
print("\nDelivery Charge: ",delivery_charge)
print("\nSub Total: ",sub_total)
print("Discount: ",discount)
print("\nTotal: ",total)
print("\n---Come Again!---\n")