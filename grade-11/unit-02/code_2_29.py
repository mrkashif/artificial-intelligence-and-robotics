import csv
from dried import DriedBatch
from rack import Rack
from coop import Cooperative

coop = Cooperative("Hunza Yard")
for name in ["A", "B", "C"]:
    coop.add_rack(Rack(name, 32))
with open("apricot_batches.csv") as f:
    rows = list(csv.DictReader(f))
for i in range(len(rows)):
    row = rows[i]
    batch = DriedBatch(row["batch_id"], float(row["weight_kg"]), 1)
    coop.racks["ABC"[i // 30]].add(batch)
    coop.record(row["batch_id"], float(row["moisture_pct"]))
print(coop.racks["A"].status())
print(coop.record("B999", 12.0))
print(coop.week_report())
