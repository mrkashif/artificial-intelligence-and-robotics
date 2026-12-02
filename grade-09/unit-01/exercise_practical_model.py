temps = [24, 27, 31, 33, 29, 26, 24, 28]
stop_switch = False
fan = False

for hour in range(1, 9):
    # SENSE
    temp = temps[hour - 1]
    # THINK
    if stop_switch:
        fan = False
    elif temp >= 30:
        fan = True
    elif temp <= 25:
        fan = False
    # ACT
    if fan:
        print(hour, temp, "fan ON")
    else:
        print(hour, temp, "fan OFF")
