hold = 3.0     # hold force in newtons
limit = 5.0    # never squeeze harder than this

readings = [0.0, 0.0, 0.4, 1.2, 2.1, 3.0, 3.0, 2.4, 3.3, 3.3]
step = 1
for force in readings:
    if force >= limit:
        action = "Too hard. Open the fingers."
    elif force == 0.0:
        action = "Not touching. Keep closing."
    elif force < hold:
        action = "Below the hold force. Close a little."
    else:
        action = "Holding. Keep this grip."
    print(step, force, action)
    step = step + 1
