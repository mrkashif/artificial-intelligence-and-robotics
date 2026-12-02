import numpy as np

picture = np.array([[0, 0, 9, 9, 9]] * 5)
edge_filter = np.array([[-1, 0, 1]] * 3)
result = np.zeros((3, 3), dtype=int)
for row in range(3):
    for col in range(3):
        patch = picture[row:row + 3, col:col + 3]
        result[row, col] = (patch * edge_filter).sum()
print(result)
