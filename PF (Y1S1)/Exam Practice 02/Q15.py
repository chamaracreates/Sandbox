marks = []
i = 1

print("\n")
while i <= 5:
    mark = int(input("Enter the marks: "))
    marks.append(mark)
    i = i + 1

i = 1
max = marks[0]
min = marks[0]
tot = 0
count = 0

while i < len(marks):
    tot = tot + marks[i]

    if marks[i] > max:
        max = marks[i]
    if marks[i] < min:
        min = marks[i]

    if marks[i] < 50:
        count = count + 1
    
    i = i + 1

avg = tot / len(marks)

print("\n")
print(marks)
print(tot)
print(avg)
print(max)
print(min)
print(count)
if avg >= 75:
    print("Grade A")
elif avg >= 65:
    print("Grade B")
elif avg >= 50:
    print("Grade C")
else:
    print("Grade F")