plan = ["RFRFF", "FSNNR", "FSFSR", "FFRFF"]
cost = {"F": 1, "N": 1, "R": 3}

def route_cost(route):
    total, no_signal = 0, 0
    for square in route[1:]:
        col = "ABCDE".index(square[0])
        row = int(square[1]) - 1
        kind = plan[row][col]
        if kind == "S":
            return "Blocked at " + square
        total = total + cost[kind]
        if kind == "N":
            no_signal = no_signal + 1
    return "Cost " + str(total) + ", no-signal squares " + str(no_signal)

print(route_cost(["A4", "B4", "C4", "C3", "C2", "D2", "D1", "E1"]))
print(route_cost(["A4", "A3", "A2", "A1", "B1", "C1", "D1", "E1"]))
print(route_cost(["A4", "B4", "B3", "B2", "B1", "C1", "D1", "E1"]))
