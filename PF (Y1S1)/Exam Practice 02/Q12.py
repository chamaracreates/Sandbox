names = []

i = 1
print("\n")
while i <= 5:
    name = str(input(f"Enter the name of the Student {i}: "))
    names.append(name)
    i = i + 1

print("\n")
i = 0
while i < len(names):
    print(names[i])
    i = i + 1

print("\n")
for position, name in enumerate(names, 1):
    print(position, name)

print("\n")
i = 0
count = 0
while i < len(names):
    if len(names[i]) >= 5:
        count = count + 1
print(count)