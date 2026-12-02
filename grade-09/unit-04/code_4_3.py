import csv

rows = [["date", "city", "note"],
        ["2026-06-17", "Quetta", "windy, dusty"],
        ["2026-06-18", "Quetta", "clear"]]

with open("notes.csv", "w", newline="") as f:
    writer = csv.writer(f)
    for row in rows:
        writer.writerow(row)

with open("notes.csv") as f:
    print(f.read())
