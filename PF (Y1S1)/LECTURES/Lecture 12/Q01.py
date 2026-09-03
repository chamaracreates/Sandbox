#Declare 3 empty lists to store values
p_id = []
name = []
price = []

index = 1

while index <= 2:
    pid = str(input(f"\nEnter the Product {index} ID: "))
    p_id.append(pid)
    pname = str(input(f"Enter the {index} Name: "))
    name.append(pname)
    pprice = float(input(f"Enter the {index} Price: "))
    price.append(pprice)

    index = index + 1

print("\n" + "-"*45)
print(f"{'Product ID':<12} | {'Product Name':<15} | {'Price':<12}")
print("-"*45)
for pid, pname, pprice in zip(p_id, name, price):
    print(f"{pid:<12} | {pname:<15} | Rs.{pprice:<12.2f}")
    
print("-"*45)