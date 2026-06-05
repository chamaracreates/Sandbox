#Online Shopping Discount
loyality_program = int(input("\nPress 1 if you are a premium / Press 0 otherwise: "))

if loyality_program == 1:
    current_total = float(input("\nEnter the amount: "))
    full_discount = (current_total - current_total * 20 / 100)
    half_discount = (current_total - current_total * 10 / 100)
    if current_total >= 10000:
        print("\n20% Discount Applied")
        print("\nTotal: ",full_discount)
        print("\n")
    else:
        print("\n10% Discount Applied")
        print("\nTotal: ",half_discount)
        print("\n")
else:
    print("\nNo Discount Available\n")