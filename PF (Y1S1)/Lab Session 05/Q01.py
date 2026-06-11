#Person's Eligibility to vote
age = float(input("\nEnter your age: "))
citizenship = str(input("Are you a Citizen (yes/no): "))

if age >= 18 and citizenship == "yes":
    print("\nYou are eligible to vote")
else:
    print("\nYou are not eligible to vote")
print("\n")

#NestedIF
age = float(input("\nEnter your age: "))
citizenship = str(input("Are you a Citizen (yes/no): "))

if age >= 18:
    if citizenship == "yes":
        print("\nYou are eligible to vote")
    else:
        print("\nYou have to be a Sri Lankan Citizen")
else:
    print("\nAge must be 18 years or above")
print("\n")