#Student GPA Calculator
subject1 = float(input("\nEnter marks for Subject 01: "))
subject2 = float(input("Enter marks for Subject 02: "))
subject3 = float(input("Enter marks for Subject 03: "))
subject4 = float(input("Enter marks for Subject 04: "))

total = subject1 + subject2 + subject3 + subject4
average = total / 4
gpa = average / 25

print("\n--- Student Academic Performance ---")
print("Total Marks: ",total)
print("Average: ",average)
print("GPA: ",gpa)
print("\n")