import csv

with open("weather_raw.csv", newline="") as f:
    rows = list(csv.DictReader(f))

print(len(rows), "records")
print(rows[0])
for row in rows[:4]:
    print("[" + row["city"] + "]", "[" + row["max_temp_c"] + "]")
