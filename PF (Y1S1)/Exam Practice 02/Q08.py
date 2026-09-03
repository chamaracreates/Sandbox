tot_safe = 0
tot_main = 0
i = 1

while i <= 4:
    temp = int(input(f"Enter the temperature of Engine {i}: "))
    if 200 <= temp <= 850:
        print(f"Engine {i} is Safe")
        tot_safe = tot_safe + 1
    else:
        print(f"Engine {i} required Maintenance")
        tot_main = tot_main + 1

    i= i + 1

print("Safe Engines:",tot_safe)
print("Require Maintenance:",tot_main)