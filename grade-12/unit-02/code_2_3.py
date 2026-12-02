import numpy as np
import cv2

img = cv2.imread("frame0.png")
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
k = np.array([[-1, -1, -1],
              [ 0,  0,  0],
              [ 1,  1,  1]])
patch = grey[3:6, 2:5].astype(int)
print(patch)
print(patch * k)
print((patch * k).sum())
