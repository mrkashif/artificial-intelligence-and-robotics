import csv

with open("apricot_log.csv", newline="") as f:
    rows = list(csv.DictReader(f))

seen = []
good = []
for row in rows:
    batch = row["batch_id"]
    text = row["moisture_pct"]
    if batch in seen:
        print(batch, "duplicate row")
    elif text == "":
        print(batch, "missing value")
    elif float(text) > 100:
        print(batch, "impossible value", text)
    elif row["grade"] == "":
        print(batch, "no label")
    else:
        good.append(float(text))
    seen.append(batch)

print("Rows read:", len(rows))
print("Rows passed:", len(good))
print("Mean moisture:", round(sum(good) / len(good), 1))
