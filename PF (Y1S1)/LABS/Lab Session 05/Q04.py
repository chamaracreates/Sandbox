#Online Examination Access System
registration = str(input("\nAre you registered (yes/no): "))

if registration == "yes":
    exam_fee = str(input("Are you paid the Examination fee (yes/no) "))
    if exam_fee == "yes":
        print("\nYou can access the online examination")
    else:
        print("\nYour exam fees are due. Please pay the fees before 31st of May")
else:
    print("\nYou should be registred to access the online examination")
print("\n")