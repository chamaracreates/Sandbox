#Flight Ticket Cost Calculator
ticket_price = int(input("\nEnter Ticket Price: "))
baggage_fee = int(input("Enter Baggage Fee: "))
airport_tax = int(input("Enter Airport Tax: "))
hotel_booking_charge = int(input("Hotel Booking Fee: "))

total = ticket_price + baggage_fee + airport_tax + hotel_booking_charge

print("\n---Total Travel Summary---")
print("\nTicket Price: ",ticket_price)
print("Baggage Fee: ",baggage_fee)
print("Airport Tax: ",airport_tax)
print("Hotel Booking Fee: ",hotel_booking_charge)
print("\nTotal: ",total)
print("\n")