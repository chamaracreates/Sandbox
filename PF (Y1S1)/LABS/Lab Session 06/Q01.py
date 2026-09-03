#Baggage Extra Charge Calculator
bag_weight = int(input("\nEnter the Baggage Weight: "))

if bag_weight <= 20:
    print("No charge applied.")
elif bag_weight <= 30:
    extra_weight = bag_weight - 20
    extra_charge = extra_weight * 200
    print("Extra Charges: Rs.",extra_charge)
else:
    print("The Baggage is not allowed")