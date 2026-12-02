def save_log(log, filename):
    with open(filename, "w") as f:
        for row in log:
            f.write(row["date"] + "," + str(row["litres"]) + "\n")

def load_log(filename):
    log = []
    with open(filename) as f:
        for line in f:
            parts = line.strip().split(",")
            log.append({"date": parts[0], "litres": int(parts[1])})
    return log

log = [{"date": "2026-06-15", "litres": 480},
       {"date": "2026-06-16", "litres": 390}]
save_log(log, "readings.txt")
again = load_log("readings.txt")
print(again[0])
print(again[0]["litres"] + again[1]["litres"])
