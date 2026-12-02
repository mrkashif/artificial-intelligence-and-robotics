def decide(tilt, signal, reading_ok):
    if not reading_ok:
        return "stop"
    if not signal:
        return "back up"
    if tilt > 20:
        return "stop"
    return "drive"

log = [[4, True, True], [9, True, True], [14, True, True], [12, False, True],
       [12, True, True], [18, True, True], [23, True, True], [6, True, False]]
counts = {"drive": 0, "back up": 0, "stop": 0}
number = 0
for tilt, signal, reading_ok in log:
    number = number + 1
    action = decide(tilt, signal, reading_ok)
    counts[action] = counts[action] + 1
    print("Reading", number, "->", action)
print(counts)
