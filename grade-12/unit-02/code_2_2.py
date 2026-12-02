import cv2

img = cv2.imread("frame0.png")
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
limit, mask = cv2.threshold(grey, 100, 255, cv2.THRESH_BINARY)
print(mask[6, 2:10])
print(cv2.countNonZero(mask))
cv2.imwrite("mask0.png", mask)
