i = 1
students = []

while i <= 5:
    student = []
    name = str(input(f"Enter the Student {i} Name: "))
    student.append(name)

    j = 1

    while j <= 3:
        mark = int(input(f"Enter the Subject {j} Mark: "))
        student.append(mark)
        j = j + 1

    students.append(student)

    i = i + 1

results = []

for student in students:
    tot = 0
    i = 1

    while i <= 3:
        tot = tot + student[i]
        i = i + 1

    avg = tot / 3

    results.append([avg, student[0], tot, student[1], student [2], student[3]])

print("\nStudent Results")

for student in results:
    print("Name:", student[1])
    print("Total:", student[2])
    print("Average:", student[0])
    print()

results.sort(reverse=True)

print("Ranked List")

for position, student in enumerate(results, 1):
    print(position, student[1], "Total:", student[2], "Average:", student[3])

print("Students who scored 50 or above in all subject")

for student in results:
    if student[3] >= 50 and student [4] >= 50 and student [5] >= 50:
        print(student[1])