temps = {"Quetta": 38, "Sibi": 51, "Gwadar": 36}
hot_towns = []
for town in temps:
    if temps[town] >= 40:
        hot_towns.append(town.upper())
print("Hot towns:", hot_towns)
print("Number of towns:", len(temps))
