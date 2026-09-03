#Electricity Bill Calculator
units = int(input("\nEnter Number of Units: "))

if units <= 30:
    total = units * 20
else:    
    if units <= 60:
        total = (30 * 20) + ((units - 30) * 40)
    else:
        total = (30 * 20) + (30 * 40) ((units - 60) * 60)

print("\nCosumed Units: ",units)
print("Total Bill: ",total)
print("\n")