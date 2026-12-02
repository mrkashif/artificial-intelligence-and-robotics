import csv

days = []
with open("kalam_yearbook_typed.csv") as f:
    for row in csv.DictReader(f):
        days.append(int(row["bloom_day"]))
print("Rows in the file:", len(days))
print("Average first blossom day:", round(sum(days) / len(days), 1))
