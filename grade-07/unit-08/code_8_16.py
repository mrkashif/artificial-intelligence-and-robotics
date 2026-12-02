found = "no"
for attempt in range(1, 4):
    if found == "no":
        guess = input("Password? ")
        if guess == "kite7":
            found = "yes"
            print("Welcome!")
        else:
            print("Wrong password.")
if found == "no":
    print("Locked. Please ask your teacher.")
