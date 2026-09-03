attempts = 0

while attempts < 3:
    login = str(input("\nEnter the password: "))
    if login == "admin123":
        print("Login Successful...\n")
        break
    else:
        print("Wrong password. Try Again.")
        attempts = attempts + 1
    if attempts == 3:
        print("Account Locked.")