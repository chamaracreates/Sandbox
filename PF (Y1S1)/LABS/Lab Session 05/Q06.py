#Online Shopping Checkout System
login_us = str(input("\nUsername: "))
login_pw = str(input("Password: "))

if login_us == "user" and login_pw == "123":
    print("Login Successfull...")
    cart_val = int(input("\nCart Value: "))
    if cart_val >= 1000:
        payment = str(input("Payment Successful (yes/no): "))
        print("\nProcessing...")
        if payment == "yes":
            print("\nOrder Confirmed")
        else:
            print("\nPayment Unsuccessful")
    else:
        print("\nCart Value must exceed Rs.1,000")
else:
    print("\nLogin Failed")
print("\n")