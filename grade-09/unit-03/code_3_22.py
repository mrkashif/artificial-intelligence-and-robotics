import tank

def menu():
    print("1 Add a reading   2 Show the report   3 Quit")
    return input("Choose: ")

log = tank.load()
while True:
    choice = menu()
    if choice == "1":
        date_text = input("Date, as 2026-06-18: ")
        litres = tank.to_litres(input("Litres in the tank: "))
        if litres is None:
            print("That is not a reading. Nothing was added.")
        else:
            tank.add_reading(log, date_text, litres)
            tank.save(log)
            print("Added and saved.")
    elif choice == "2":
        print(tank.report(log))
    elif choice == "3":
        print("Goodbye.")
        break
    else:
        print("Type 1, 2 or 3.")
