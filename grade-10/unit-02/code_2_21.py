stations = {"Ayubia": [2, 20], "Murree": [3, 22], "Shogran": [1, 19],
            "Bannu": [11, 33], "Karak": [12, 31], "Swabi": [10, 32]}
centroids = [[2, 20], [3, 22]]
for round_number in [1, 2, 3]:
    groups = [[], []]
    for name, pt in stations.items():
        d0 = (pt[0] - centroids[0][0]) ** 2 + (pt[1] - centroids[0][1]) ** 2
        d1 = (pt[0] - centroids[1][0]) ** 2 + (pt[1] - centroids[1][1]) ** 2
        if d0 <= d1:
            groups[0].append(name)
        else:
            groups[1].append(name)
    for g in [0, 1]:
        jan = 0
        jul = 0
        for name in groups[g]:
            jan = jan + stations[name][0]
            jul = jul + stations[name][1]
        size = len(groups[g])
        centroids[g] = [round(jan / size, 1), round(jul / size, 1)]
    print("Round", round_number, groups)
    print("Centroids:", centroids)
