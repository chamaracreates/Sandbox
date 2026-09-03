#Aircraft Engine Temperature Monitoring
safe_count = 0
maintenance_count = 0
engine_num = 1

while engine_num <= 4:
    temp = float(input(f"\nEnter temperature for Engine: {engine_num}: "))
    
    if 200 <= temp <= 850:
        print(f"Engine {engine_num}: Safe")
        safe_count += 1
    else:
        print(f"Engine {engine_num}: Maintenance Required")
        maintenance_count += 1
        
    engine_num += 1

print(f"\nSafe Engines = {safe_count}")
print(f"Maintenance Required = {maintenance_count}\n")