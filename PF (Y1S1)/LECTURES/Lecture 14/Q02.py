med_code = ["MED001","MED002","MED003","MED004","MED005","MED006","MED007","MED008","MED009","MED010"]
med_name = ["Paracetamol","Vitamin C","Cough Syrup","Antacid","Pain Relief Gel","Face Mask Pack","Hand Sanitizer","Bandage Roll","Antibiotic Cream","Digital Thermometer"]
med_price = [120,450,780,350,920,180,520,250,680,2150]

print("\n" + "-" * 58)
print(f"{'Medicine Code':<15} | {'Medicine Name':<22} | {'Medicine Price':<20}")
print("-" * 58)
for i in range(len(med_code)):
    print(f"{med_code[i]:<15} | {med_name[i]:<22} | Rs.{med_price[i]:>10.2f}")
print("-" * 58)

bill = []
tot_bill = 0

print("\n")
con = int(input("Enter 1 to add a medicine or Enter 0 to exit: "))
total = 0
while con !=0:
    code = str(input("Enter the Medicine Code: "))
    quantity = int(input("Enter the Quantity: "))
    count = 0
    while count < len(med_code):
        if med_code[count] == code:
            total = total + (med_price[count] * quantity)
            tot_bill = tot_bill + total
            bill.append([med_code[count], med_name[count], quantity, med_price[count], total])

            print("\nMedicine Added.")
            break

        count = count + 1
       
    if count == len(med_code):
        print("\nInvalid Medicine Code")

    con = int(input("\nEnter 1 to add more medicine or Enter 0 to Exit: "))

print("\n" + "-" * 30)
print("PHARMACY BILL")
print("-" * 30)

count = 0

while count < len(bill):
    print("Medicine Name : ", bill[count][1])
    print("Quantity      : ", bill[count][2])
    print("Unit Price.   : Rs.", f"{bill[count][3]:.2f}")
    print("Total Price   : Rs.", f"{bill[count][4]:.2f}")
    print("-" * 30)

    count = count + 1

print("Total Bill: Rs.",f"{tot_bill:.2f}")
print("-" * 30)
print("THANK YOU FOR VISITING US")
print("-" * 30)