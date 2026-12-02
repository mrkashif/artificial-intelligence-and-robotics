limit = 30
d = int(input("Distance in cm (0 to stop)? "))
while d != 0:
    if d < limit:
        print("Stop and turn right 90 degrees.")
    else:
        print("Move forward.")
    d = int(input("Distance in cm (0 to stop)? "))
print("Stop button pressed. The robot stops.")
