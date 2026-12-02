import csv

line = '2026-06-17,quetta,41,0,"windy, dusty"'
print(len(line.split(",")), "pieces with split()")

with open("weather_raw.csv", newline="") as f:
    rows = list(csv.reader(f))

print(len(rows), "rows, with the heading row")
print(rows[3])
print(len(rows[3]), "pieces with csv.reader")
