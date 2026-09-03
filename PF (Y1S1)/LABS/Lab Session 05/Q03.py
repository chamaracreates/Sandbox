#Student Scholarship Evalution
marks = int(input("\nEnter student marks: "))
income = int(input("Enter Family income: "))

if marks >= 75:
    if income <= 50000:
        print("\nScholarship is Approved")
    else:
        print("\nIncome should be less than Rs.50,000")
else:
    print("\nMarks should be 75 or above")
print("\n")