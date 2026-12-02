# Each example: [tank level as a fraction of full, correct answer]
# answer 1 = pump ON, 0 = pump OFF
examples = [[0.20, 1], [0.15, 1], [0.30, 1], [0.25, 1],
            [0.80, 0], [0.95, 0], [0.60, 0], [0.70, 0]]

weight = 0.0
bias = 0.0

def think(level):
    total = weight * level + bias
    if total > 0:
        return 1
    else:
        return 0

for rnd in range(50):
    for level, answer in examples:
        error = answer - think(level)
        weight = weight + 0.1 * error * level
        bias = bias + 0.1 * error

print("Learned weight:", round(weight, 2), " bias:", round(bias, 2))

for level in [0.10, 0.40, 0.50, 0.90]:
    if think(level) == 1:
        print("Tank", int(level * 100), "% full -> pump ON")
    else:
        print("Tank", int(level * 100), "% full -> pump OFF")
