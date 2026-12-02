import csv
import cleaning

with open("weather_raw.csv", newline="") as f:
    raw = list(csv.DictReader(f))

usable = []
log = []
for row in raw:
    row["city"] = cleaning.fix_city(row["city"])
    row["date"] = cleaning.fix_date(row["date"])
    text = row["max_temp_c"]
    temp = cleaning.to_temp(text)
    if temp is None:
        log.append(row["date"] + ": removed, temperature [" + text + "]")
    else:
        if float(text) != temp:
            log.append(row["date"] + ": changed " + text + " to " + str(temp))
        row["max_temp_c"] = temp
        usable.append(row)

clean = cleaning.drop_duplicates(usable)
log.append(str(len(usable) - len(clean)) + " duplicate row removed")
log.append("Hyderabad rain_mm: not changed, units to be checked")

with open("weather_clean.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "city", "max_temp_c", "rain_mm", "note"])
    for row in clean:
        writer.writerow([row["date"], row["city"], row["max_temp_c"],
                         row["rain_mm"], row["note"]])

print("Rows before:", len(raw))
print("Rows after:", len(clean))
with open("cleaning_log.txt", "w") as f:
    for line in log:
        f.write(line + "\n")
        print(line)
