use = int(input("Battery used each hour? "))
battery = 100
hours = 0
while battery > 20:
    battery = battery - use
    hours = hours + 1
    print("After hour", hours, "the battery is at", battery, "percent")
print("Charge the phone now.")
