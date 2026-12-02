correct = {"Urdu": 18, "Sindhi": 11, "Pashto": 13}
tested = 20
scores = []

for group, right in correct.items():
    accuracy = right * 100 / tested
    scores.append(accuracy)
    print(group, accuracy, "percent")

gap = max(scores) - min(scores)
print("Gap:", gap, "points")
if gap > 10:
    print("Warning: possible bias")
else:
    print("No large gap")
