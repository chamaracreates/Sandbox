med_code = ["MED001", "MED002", "MED003"]
med_name = ["Paracetamol", "Vitamin C", "Cough Syrup"]
med_price = [120, 450, 780]

bill_names = []
bil_qty = []
bill_price = []
bill_subtot = []

tot_bill = 0

while True:
    con = int(input("Enter 1 for Next Item or 0 to EXIT: "))

    if con == 1:
        code = input("Enter the Medicine Code: ").upper()
        qty = int(input("Enter the Quantity: "))

        i = 0
        tot = 0

        while i < len(med_code):
            if med_code[i] == code:
                tot = med_price[i] * qty
                tot_bill = tot_bill + tot

                bill_names.append(med_name[i])
                bil_qty.append(qty)
                bill_price.append(med_price[i])
                bill_subtot.append(tot)

            i = i + 1

    elif con == 0:
        print("-"*45)
        print("PHARAMACY BILL")
        print("-"*45)

        i = 0

        while i < len(bill_names):
            print("Medicine Name :",bill_names[i])
            print("Quantity.     :",bil_qty[i])
            print("Unit Price.   :",bill_price[i])
            print(f"Sub Total.    :{bill_subtot:.2f}")
            print("-"*45)

            i = i + 1

        print(f"Total Bill.   :{tot_bill:.2f}")        
        print("-"*45)
        print("THANK YOU FOR VISITING US")
        print("-"*45)
        
        break 