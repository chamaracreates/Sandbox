#Finding the given value stored in a list
data = [12,48,7,25,36,9,63,31]
value = 25
found = False

count = 0
while count <= len(data):
    if data[count] == value:
        found = True
        break
    count = count + 1

if found:   
    print(f"{value} is in the list")
else:
    print(f"{value} is not in the list")