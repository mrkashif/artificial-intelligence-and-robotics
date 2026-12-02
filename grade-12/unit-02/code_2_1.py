import numpy as np
import cv2

data = np.load("margalla_grids.npz")
cv2.imwrite("frame0.png", data["X"][0])
img = cv2.imread("frame0.png")
print(img.shape)
print(img[5, 2])
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print(grey.shape)
print(grey[5, 2:10])
