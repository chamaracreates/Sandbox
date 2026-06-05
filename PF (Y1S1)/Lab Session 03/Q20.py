#Fitness Tracker Calorie Calculator
exercise_duration = float(input("\nEnter the duration of exercise in minutes: "))
calories_burned_per_minute = float(input("Enter the calories burned per minute: "))
additional_calories_burned = float(input("Enter any additional calories burned: "))

total = (exercise_duration * calories_burned_per_minute) + additional_calories_burned

print("\nTotal Calories Burned: ", total)
print("\n")