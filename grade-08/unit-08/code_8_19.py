password = "indus123"
tries = 0
while True:
    guess = input("Password: ")
    tries = tries + 1
    if guess == password:
        print("Welcome.")
        break
    if tries == 3:
        print("Locked. Ask your teacher.")
        break
    print("Wrong password. Try again.")
