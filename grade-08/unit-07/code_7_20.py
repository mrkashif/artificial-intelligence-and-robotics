examples = [
    [4.5, 12, "date"], [4.2, 11, "date"], [3.9, 10, "date"],
    [2.5, 20, "fig"], [2.8, 22, "fig"], [2.3, 18, "fig"]
]
new_length = 4.0
new_weight = 13
best_label = ""
best_distance = 1000
for ex in examples:
    distance = abs(ex[0] - new_length) + abs(ex[1] - new_weight)
    if distance < best_distance:
        best_distance = distance
        best_label = ex[2]
print("Prediction:", best_label)
