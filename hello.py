number = int(input("Enter a number between 1 and 100: "))

if number < 1:
    print("Negative number")
elif number > 100:
    print("Very high number")
else:
    print("That is fine")