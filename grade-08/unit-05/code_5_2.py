distance = int(input("Distance to the nearest person in cm? "))
if distance < 50:
    print("STOP and wait.")
elif distance < 150:
    print("Move slowly.")
else:
    print("Move at normal speed.")
