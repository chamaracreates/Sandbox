#Employee Promotion
service = float(input("\nEnter Years of Service: "))

if service >= 3:
    performance_score = float(input("Enter Performance Score: "))
    if performance_score >= 85:
        print("\nPromotion Approved\n")
    else:
        print("\nPerformance Improvement Required\n")
else:
    print("\nMore Experience Required\n")