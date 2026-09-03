#Values before swapping and after swapping - Tuple Method
num1 = int(input("\nEnter Number 01: "))
num2 = int(input("Enter Number 02: "))

print(f"\nBefore Swapping: First = {num1}, Second = {num2}")

num1, num2 = num2, num1

print(f"After Swapping: First = {num1}, Second = {num2}")
print("\n")

#Values before swapping and after swapping - Temp Method
num1 = int(input("\nEnter Number 01: "))
num2 = int(input("Enter Number 02: "))

print(f"\nBefore Swapping: First = {num1}, Second = {num2}")

temp = num1
num1 = num2
num2 = temp

print(f"After Swapping: First = {num1}, Second = {num2}")
print("\n")

#Values before swapping and after swapping - Arithmetic Method
num1 = int(input("\nEnter Number 01: "))
num2 = int(input("Enter Number 02: "))

print(f"\nBefore Swapping: First = {num1}, Second = {num2}")

num1 = num1 + num2
num2 = num1 - num2
num1 = num1 - num2

print(f"After Swapping: First = {num1}, Second = {num2}")
print("\n")