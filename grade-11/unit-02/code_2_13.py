racks = ["A", "B", "C"]
count = 0
for rack in racks:
    line = rack + ":"
    for tray in range(1, 5):
        line = line + " " + rack + str(tray)
        count = count + 1
    print(line)
print("Trays labelled:", count)
