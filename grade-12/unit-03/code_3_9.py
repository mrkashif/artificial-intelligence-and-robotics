plan = ["RFRFF", "FSNNR", "FSFSR", "FFRFF"]
path = ["A4", "B4", "C4", "D4", "E4", "E3", "E2", "E1", "D1",
        "C1", "B1", "A1", "A2", "A3"]
missed = []
for row in range(4):
    for col in range(5):
        square = "ABCDE"[col] + str(row + 1)
        if plan[row][col] != "S" and square not in path:
            missed.append(square)
print("Squares visited:", len(path))
print("Squares missed:", missed)
