import numpy as np

harvest = [5350, 7920, 5690, 5760, 6360]
arr = np.array(harvest)
print(arr.dtype, arr.shape, arr.size)
print(arr[0], arr[-1], arr[1:3])
print(arr / 40)
print(harvest / 40)
