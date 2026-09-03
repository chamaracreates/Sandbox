num = 25
attempts = 0

guess = int(input("\nGuess the number: "))

while guess != num:
    attempts = attempts + 1
    if guess > num:
        print("Too high...")
    else:
        print("Too low...")

    guess = int(input("\nGuess the number: "))

attempts = attempts + 1

print("\nCorrect guess...")
print("Total attempts: ",attempts)
print("\n")