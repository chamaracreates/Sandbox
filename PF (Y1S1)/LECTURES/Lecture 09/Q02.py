#Nested Loop
i = 1
print("\n")
while i <= 5:
    j = 1
    while j <= i:
        print("*", end="")
        j = j + 1
    print("\n")
    i = i + 1