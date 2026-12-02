import csv
from dried import DriedBatch

with open("apricot_batches.csv") as f:
    rows = list(csv.DictReader(f))
differ = 0
for row in rows:
    batch = DriedBatch(row["batch_id"], float(row["weight_kg"]), 1)
    batch.record_moisture(float(row["moisture_pct"]))
    if batch.grade() != row["grade"]:
        differ = differ + 1
        print(row["batch_id"], row["moisture_pct"],
              "program:", batch.grade(), "book:", row["grade"])
print(differ, "of", len(rows), "batches differ")
