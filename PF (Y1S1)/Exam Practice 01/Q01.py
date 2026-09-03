num_1 = int(input("Enter the Number 01: "))
num_2 = int(input("Enter the Number 02: "))

print(f"\nBefore Swapping: First {num_1}, Second {num_2}")
print(f"After Swapping: First {num_2}, Second {num_1}")

print(f"\nBefore Swapping: First {num_1}, Second {num_2}")

temp = num_1
num_1 = num_2
num_2 = temp

print(f"After Swapping: First {num_1}, Second {num_2}")