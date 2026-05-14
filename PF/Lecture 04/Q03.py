P = float(input("Enter the Principal Amount: "))
r = float(input("Enter the Annual Interest Rate: "))
t = float(input("Enter the Number of Years: "))

x = (1 + r/100)**t
CI = P*x-P

print("Your Compund Interest is ", CI)