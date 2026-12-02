kanal = {"Rahim": 4, "Sakina": 2, "Ghulam": 6}
total_kanal = 0
for name in kanal:
    total_kanal = total_kanal + kanal[name]
hours_per_kanal = 168 / total_kanal
start = 0
for name in kanal:
    hours = kanal[name] * hours_per_kanal
    print(name, "starts at hour", start, "for", hours, "hours")
    start = start + hours
print("Week ends at hour", start)
