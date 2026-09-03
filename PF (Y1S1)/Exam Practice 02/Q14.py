courses = ["CS", "CN", "MIS", "SE", "AI", "PF"]

search = str(input("Enter the course: ")).upper()
found = False

i = 0
while i < len(courses):
    if courses.upper() == search.upper():
        found = True
    i = i + 1

if found == True:
    print("Course Available")
else:
    print("Course Not Found")