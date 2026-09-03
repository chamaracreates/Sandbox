i = 0
count = 0
text = str(input("Enter your text: "))

while i < len(text):
    if text[i] in "aieou":
        count = count + 1
    i = i + 1
print(count)