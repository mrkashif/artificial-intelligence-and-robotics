import csv
import statistics

with open("weather_clean.csv", newline="") as f:
    rows = list(csv.DictReader(f))

groups = {}
for row in rows:
    city = row["city"]
    if city not in groups:
        groups[city] = []
    groups[city].append(float(row["max_temp_c"]))

for city in groups:
    mean = round(statistics.mean(groups[city]), 1)
    print(city, groups[city], "mean:", mean)
