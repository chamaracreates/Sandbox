#Hotel Reservation and Check-in
available_rooms = str(input("\nRoom Available (yes/no): "))

if available_rooms == "yes":
    nic = str(input("Do you have a valid ID (yes/no): "))
    if nic == "yes":
        advance_payment = str(input("Advance payment completed (yes/no): "))
        if advance_payment == "yes":
            num_of_nights = int(input("Number of Nights: "))
            if num_of_nights >= 1:
                print("\nProcessing...")
                print("\nCheck-in Approved")
            else:
                print("\nInvalid Number of Nights")
        else:
            print("\nProcessing...")
            print("\nPayment Unsuccessful")
    else:
        print("\nRequired an ID")
else:
    print("\nSorry. We're fully booked at the moment")
print("\n")