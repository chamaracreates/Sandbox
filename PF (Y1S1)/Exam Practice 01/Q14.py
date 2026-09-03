inital_balance = 10000
num_of_reloads = 0
tot_reload_amount = 0

while inital_balance > 0:
    reload = int(input("\nEnter the reload amount(-1 to stop): Rs."))
    if reload == -1:
        break
    if reload <= inital_balance:
        inital_balance = inital_balance - reload
        tot_reload_amount = tot_reload_amount + reload
        num_of_reloads = num_of_reloads + 1
        print("Reload Successful")
    else: 
        print("Not enough balance")

print("\nRemaining Balanace: Rs.",inital_balance)
print("Total reload amount used: Rs.",tot_reload_amount)
print("Successful Reloads: ",num_of_reloads)