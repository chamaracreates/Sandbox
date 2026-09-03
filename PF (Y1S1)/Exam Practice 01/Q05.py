text = str(input("Enter the text: ")).lower()

count = 0
i = 0

while i < len(text):
    if text[i] in "aeiou":
        count = count + 1
    i = i + 1

print(count)