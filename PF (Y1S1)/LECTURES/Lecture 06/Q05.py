#Advance Challenge - Nested IF statements 
temperature = float(input("\nEnter Temperature (°C): "))
humidity = float(input("Enter Humidity (%): "))
wind_speed = float(input("Enter Wind Speed (km/h): "))

if humidity > 80:
    if temperature > 30:
        if wind_speed > 40:
            print("\nOutput: Severe Storm Warning")
        else:
            print("\nOutput: Heavy Rain Expected")
    else:
        print("\nOutput: Cloudy Weather")

else:
    if temperature > 35:
        print("\nOutput: Heat Wave Alert")
    else:
        print("\nOutput: Normal Weather")
print("\n")