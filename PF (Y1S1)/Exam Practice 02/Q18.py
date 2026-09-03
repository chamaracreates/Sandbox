p_ids = []
names = []
prices = []

i = 1

while i <= 10:
    id = input(f"Enter the Product {i} ID: ")
    p_ids.append(id)
    name = input(f"Enter the Name {i}: ")
    names.append(name)
    price = int(input(f"Enter the Price {1}: "))
    prices.append(price)

    i = i + 1

print("\n" + "-"*45)
print(f"{'Product ID':<12}) | {'Product Name':<15} | {'Price':<12}")
print("-"*45)

for id, name, price in zip(p_ids, names, prices):
    print(f"{id:<12} | {name:<15} | {price:<12.2f}")
print("-"*45)