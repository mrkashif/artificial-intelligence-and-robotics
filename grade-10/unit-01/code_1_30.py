import numpy as np

motif = np.array([[0, 0, 0, 1, 0, 0, 0],
                  [0, 0, 1, 2, 1, 0, 0],
                  [0, 1, 2, 1, 2, 1, 0],
                  [1, 2, 1, 2, 1, 2, 1],
                  [0, 1, 2, 1, 2, 1, 0],
                  [0, 0, 1, 2, 1, 0, 0],
                  [0, 0, 0, 1, 0, 0, 0]])
print(motif.shape)
print((motif == 1).sum(), (motif == 2).sum(), (motif == 0).sum())
mirror = np.fliplr(motif)
print((motif == mirror).all())
