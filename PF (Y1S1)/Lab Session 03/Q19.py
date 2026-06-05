#Bookstore Sales Calculator
prices_of_books =float(input("Enter the price of the books: "))
quantity_of_books = int(input("Enter the quantity of books: "))
membership_discount_percentage = float(input("Enter the membership discount percentage: "))
delivery_fee = float(input("Enter the delivery fee: "))

subtotal = (prices_of_books * quantity_of_books) + delivery_fee
membership_discount_amount = (subtotal * membership_discount_percentage) / 100
total = subtotal - membership_discount_amount

print("\nSubtotal: ", subtotal)
print("Membership Discount Amount: ", membership_discount_amount)
print("\nTotal: ", total)
print("\n")