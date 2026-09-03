num = 40
attemps = 0

while True:
    guess = int(input("\nGuess the lucky number: "))

    if guess > num:
        print("Your guess is too high")
    else:
        print("Your guess is too low")
    if guess == num:
        print("You found the lucky number")
        break

    attemps = attemps + 1

print("Attempts: ", attemps)