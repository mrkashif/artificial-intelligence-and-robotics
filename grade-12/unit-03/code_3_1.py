def total_pressure(depth):
    return 101325 + 1000 * 9.81 * depth

for depth in [0, 5, 10, 15, 20, 40]:
    total = total_pressure(depth)
    print(depth, "m:", round(total), "pascals,", round(total / 101325, 1), "times")
