#Student Scholarship Eligibility
attendence = float(input("\nEnter Student's attendence: "))

if attendence >= 80:
    average = float(input("Enter Student's Average Marks: "))
    if average >= 75:
        print("\nScolarship Awarded\n")
    else:
        print("\nScholarsip Not Awarded - Insuffcient Average\n")
else:
    print("\nInsufficient Attendence\n")