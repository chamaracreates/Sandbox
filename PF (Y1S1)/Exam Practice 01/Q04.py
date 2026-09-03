count = 1
tot = 0

while count:
    marks = int(input("Enter the marks(Enter -1 to stop): "))
    if marks == -1:
        break
    tot = tot + marks
    count = count + 1
    
print("Total:", tot)

tot = 0
marks = int(input("Enter the marks (Enter -1 to stop): "))

while marks != -1:
    tot = tot + marks
    marks = int(input("Enter the marks (Enter -1 to stop): "))

print("Total:", tot)