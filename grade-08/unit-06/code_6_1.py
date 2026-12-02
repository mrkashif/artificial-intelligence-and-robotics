print("== CARRIER DECISION ==")
stop = input("Stop pressed? yes/no: ")
person = int(input("Person in metres? "))
obstacle = int(input("Obstacle in cm? "))
battery = int(input("Battery percent? "))
task = input("Task set? yes/no: ")
if stop == "yes":
    print("Row 1: Stop at once.")
elif person < 2:
    print("Row 2: Stop and wait.")
elif obstacle < 100:
    print("Row 3: Plan a way round.")
elif battery < 15:
    print("Row 4: Go to the charger.")
elif task == "yes":
    print("Row 5: Move to next point.")
else:
    print("Row 6: Wait.")
