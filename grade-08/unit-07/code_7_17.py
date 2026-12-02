marks = {"Alizeh": 88, "Umar": 72, "Ashar": 91, "Marvi": 85}
for name, score in marks.items():
    print(name, "scored", score)
print(marks.get("Bilal"))
print(marks.get("Bilal", 0))
print("Highest:", max(marks.values()))
