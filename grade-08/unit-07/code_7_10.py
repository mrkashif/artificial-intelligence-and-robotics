distances = [120, 85, 40, 22, 60, 15]
safe = []
for d in distances:
    if d < 30:
        print(d, "cm: STOP, obstacle ahead")
    else:
        safe.append(d)
print("Safe readings:", safe)
