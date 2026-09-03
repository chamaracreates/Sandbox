item_code = ["ITM001","ITM002","ITM003","ITM004","ITM005"]
item_name = ["Rice", "Sugar", "Milk", "Bread", "Eggs"]
item_price = [250, 280, 1450, 180, 520]

#Print formatted output table
print("\n" + "-" * 41)
print(f"{'Item Code':<12} | {'Item Name':<12} | {'Item Price':<12}")
print("-" * 41)
for i in range(len(item_code)):
    print(f"{item_code[i]:<12} | {item_name[i]:<12} | Rs.{item_price[i]:.2f}")
print("-" * 41)

print("\n")
con = int(input("Enter 1 for Next Item or Enter 0 to Exit: "))
total = 0
while con != 0:
    code = str(input("Enter the Item Code: "))
    quantity = int(input("Enter the Quantity: "))
    count = 0
    while count < 5:
        if item_code[count] == code:
            total = total + (item_price[count] * quantity)
        count = count + 1
    print("\n")
    con = int(input("Enter 1 for Next Item or Enter 0 to Exit: "))

print("Total bill: Rs.",total )