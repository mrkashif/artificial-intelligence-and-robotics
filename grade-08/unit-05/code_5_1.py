goal = 300
height = 260
for turn in range(1, 9):
    error = goal - height
    if error > 0:
        command = "faster"
        height = height + 10
    elif error < 0:
        command = "slower"
        height = height - 10
    else:
        command = "no change"
    print("Turn", turn, "error", error, "command:", command, "new height", height)
    if turn == 5:
        height = height - 20
        print("A gust of wind pushes the drone down to", height)
