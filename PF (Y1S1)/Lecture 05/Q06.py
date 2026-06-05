#Exam Marks Grade Counter
marks = int(input("\nEnter student marks: "))

if marks >= 75:
    print("Grade: A")
elif marks >= 65:
    print("Grade: B")
elif marks >= 55:
    print("Grade: C")
elif marks >= 45:
    print("Grade: S")
else:
    print("Grade: Fail")
print("\n")