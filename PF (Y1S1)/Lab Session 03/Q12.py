#Event Budget Planner
hall_rental = int(input("\nEnter Hall Fee: "))
deco_cost = int(input("Enter Decoration Cost: "))
food_cost_per_person = int(input("Enter Food cost per person: "))
num_of_guests = int(input("Enter number of guests: "))
sound_rental = int(input("Enter Sound System Fee: "))

tot_food_cost = food_cost_per_person * num_of_guests
total = hall_rental + deco_cost + sound_rental + tot_food_cost

print("\nHall Rental: ",hall_rental)
print("Sound Rental: ",sound_rental)
print("Decoration Cost: ",deco_cost)
print("Food Cost: ",tot_food_cost)
print("\nTotal: ",total)
print("\n")