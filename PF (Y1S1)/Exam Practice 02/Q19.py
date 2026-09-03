item_code = ["ITM001", "ITM002", "ITM003"]
item_name = ["Rice", "Sugar", "Milk Powder"]
price = [250, 280, 1450]

while True:
    con = int(input("Enter 1 for Next Item or 0 to Exit: "))
    if con == 1:
        code = input("Enter the Item Code: ")
        qty = int(input("Enter the Quantity: "))

        i = 0
        tot = 0

        while i < len(item_code):
            if item_code[i] == code:
                tot = tot + (price[i] * qty)

            i = i + 1

    if con == 0:
        print(f"Total Bill: Rs.{tot:.2f}")
        break