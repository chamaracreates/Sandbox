attempts = 0

while attempts < 3:
    pin = int(input("\nEnter the PIN number: "))
    if pin == 2468:
        print("Access granted")
        break
    else:
        print("Incorrect PIN. Try again.")
        attempts = attempts + 1

if attempts == 3:
    print("\nCard blcoked")