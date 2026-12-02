level = 40
pump = False

for minute in range(1, 18):
    # SENSE
    reading = level
    # THINK
    if reading >= 100:
        pump = False
    if reading <= 25:
        pump = True
    # ACT
    if pump:
        level = level + 10
    level = level - 3
    print(minute, reading, pump, level)
