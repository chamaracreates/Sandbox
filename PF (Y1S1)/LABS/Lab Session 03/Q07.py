#University Course Fee Calculator
registration_fee = float(input("\nEnter Registration Fee: "))
library_fee = float(input("Enter Library Fee: "))
fee_per_module = float(input("Enter Module Fee: "))
num_of_modules = float(input("Enter Number of Modules: "))

total = registration_fee + library_fee + (fee_per_module * num_of_modules)

print("\n---Welcome to NSBM---")
print("\nRegistration Fee: ",registration_fee)
print("Library Fee: ",library_fee)
print("Fee per Module: ",fee_per_module)
print("Number of Modules: ",num_of_modules)
print("\nTotal Fee: ",total)
print("\n")