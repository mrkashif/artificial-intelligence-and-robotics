import numpy as np

data = np.load("margalla_grids.npz")
X = data["X"]
y = data["y"]
bright = (X > 100).sum(axis=(1, 2))
for label in ["leopard", "boar", "empty"]:
    counts = bright[y == label]
    print(label, len(counts), counts.min(), counts.max())

def label_by_count(n):
    if n >= 35:
        return "leopard"
    elif n >= 10:
        return "boar"
    return "empty"

right = 0
for n, label in zip(bright, y):
    if label_by_count(n) == label:
        right = right + 1
print(right, "of", len(y))
