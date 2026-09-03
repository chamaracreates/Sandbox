#Finding the largest value stored in a list
data = [12,48,7,25,36,9,63,31]
max = data[0]

count = 1
while count <= 7:
    if data[count] > max:
        max = data[count]
    count = count + 1

print("\nMaximum:",max)