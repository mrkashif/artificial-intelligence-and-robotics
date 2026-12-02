import cv2

img = cv2.imread("frame0.png")
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(grey, 100, 200)
print(cv2.countNonZero(edges))
print((edges[4:10] > 0).astype(int))
cv2.imwrite("edges0.png", edges)
