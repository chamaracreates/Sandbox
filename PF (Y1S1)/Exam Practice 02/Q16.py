i = 1
cart = []

while i <= 4:
    name = str(input(f"Enter the Item {i} Name: "))
    price = str(input(f"Enter the Item {i} Price: "))
    cart.append([name, price])
    i = i + 1

for position, item in enumerate(cart, 1):
    print(position, item[0], item[1])

remove_name = input("Enter the item name to remove: ")

found = False
i = 0

while i < len(cart) and found == False:
    if cart[i][0].lower() == remove_name.lower():
       cart.pop(i)
       found = True
    else:
        i = i + 1

if found == True:
    print("Item Removed")
else:
    print("Item not found")

tot = 0
i = 0

while i < len(cart):
    tot = tot + cart[i][1]
    i = i + 1

print("Total price:",tot)