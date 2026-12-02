from sklearn.datasets import load_digits
import matplotlib.pyplot as plt

digits = load_digits()
print("Pictures:", len(digits.images))
picture = digits.images[0]
print("Label:", digits.target[0])
print(picture.astype(int))
plt.imshow(picture, cmap="gray_r")
plt.title("Picture 0, label " + str(digits.target[0]))
plt.savefig("digit_0.png")
plt.show()
