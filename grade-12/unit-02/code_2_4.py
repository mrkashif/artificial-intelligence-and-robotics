import numpy as np
import cv2

img = cv2.imread("frame0.png")
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
k = np.array([[-1, -1, -1],
              [ 0,  0,  0],
              [ 1,  1,  1]])
out = cv2.filter2D(grey, cv2.CV_32F, k)
print(out[4, 3])
print(out[3:9, 3:9].astype(int))
