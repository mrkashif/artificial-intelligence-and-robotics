import numpy as np

marks = np.array([[12, 16, 14],
                  [15, 13, 17],
                  [9, 11, 10],
                  [18, 19, 17]])
print(marks.shape)
print(marks[1, 2])
print(marks[:, 0])
print(marks.sum(axis=1))
print(marks.mean(axis=0).round(1))
