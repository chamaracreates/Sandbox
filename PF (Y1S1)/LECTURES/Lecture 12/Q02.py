#Initialize empty lists to store user data
software = []
primary_asset_type = []
monthly_subscription = []

index = 1

while index <= 5:
    name = str(input(f"\nEnter the Software Name {index} : "))
    software.append(name)
    asset_type = str(input(f"Enter the Asset type: "))
    primary_asset_type.append(asset_type)
    subscription = float(input(f"Enter the Monthly Subscription Price: "))
    monthly_subscription.append(subscription)

    index = index + 1

#Print formatted output table
print("\n" + "-"*70)
print(f"{'Software':<20} | {'Primary Asset Type':<22} | {'Monthly Subscription':<20}")
print("-"*70)
for name, asset_type, subscription in zip(software, primary_asset_type, monthly_subscription):
    print(f"{name:<20} | {asset_type:<22} | Rs.{subscription:<12.2f}")   
print("-"*70)