from sklearn.datasets import load_digits
import numpy as np
import matplotlib.pyplot as plt

picture = load_digits().images[0]
edge_filter = np.array([[-1, 0, 1]] * 3)
result = np.zeros((6, 6), dtype=int)
for row in range(6):
    for col in range(6):
        patch = picture[row:row + 3, col:col + 3]
        result[row, col] = (patch * edge_filter).sum()
print(result)
plt.imshow(result, cmap="gray_r")
plt.savefig("edges.png")
plt.show()
