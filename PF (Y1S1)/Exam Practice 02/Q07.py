tot_stu = 0
tot_fee = 0
classroom = 1

while classroom <= 5:
    student = 1
    while student <= 25:
        tot_stu = tot_stu + 1
        tot_fee = tot_fee + 500
        student = student + 1
    classroom = classroom + 1

print("Total Students:",tot_stu)
print("Total Fee Collected:",tot_fee)