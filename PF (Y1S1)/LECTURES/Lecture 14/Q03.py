tasks = []
for i in range(10):
    print("\nEnter Task", i + 1)
    task_id = float(input("\nEnter Task ID: "))
    aircraft_id = float(input("Enter Aircraft ID(Tail Number): "))
    task_description = float(input("Enter Task Description: "))
    est_cost = int(input("Enter Estimated Cost: Rs."))
    est_time = int(input("Enter Estimated Time: "))

task = {
    "task_id": task_id,
    "aircraft_id": aircraft_id,
    "task_description": task_description,
    "est_cost": est_cost,
    "est_time": est_time,
}

tasks.append(task)

total_cost = 0
total_time = 0
aircraft_time = {}

for task in tasks:
    status = input("\nWas Task " + task["task_id"] + " completed? (yes/no): ")

    if status == "yes":
        task["completed"] = True

        total_cost = total_cost + task["est_cost"]
        total_time = total_time + task["est_time"]

        aircraft = task["aircraft_id"]

        if aircraft in aircraft_time:
            aircraft_time[aircraft] = aircraft_time[aircraft] + task["est_time"]
        else:
            aircraft_time[aircraft] = task["est_time"]

print("\nTotal cost of completed tasks:", total_cost)
print("Total maintenance time:", total_time, "hours")

print("\nOVERLOADED AIRCRAFT")

for aircraft in aircraft_time:

    if aircraft_time[aircraft] > 8:

        print(
            aircraft,
            "-",
            aircraft_time[aircraft],
            "hours - Overload"
        )


income_loss = total_time * 20000
print("\nTotal Income Loss: Rs.", income_loss)

print("\nCOMPLETED TASK REPORT")

for task in tasks:

    if task["completed"] == True:

        print("Task ID:", task["task_id"])
        print("Aircraft ID:", task["aircraft_id"])
        print("Description:", task["description"])
        print("Time:", task["time"], "hours")
        print("Cost: Rs.", task["cost"])